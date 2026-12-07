# Melvor Idle 2 多维度规划与批处理行动队列指南

> **核心范式**：玩家召唤 Agent → 读取状态/存档 → 综合多维度 ROI 编排 **Action Plan** 并通过 `set_action_plan` 下发给游戏内置调度器 → Agent 退出 → 游戏自动执行数小时 → 玩家稍后验收并规划下一轮。
> - **可视化手账**：游戏运行时访问 `http://127.0.0.1:17817/`（或 `StartDashboard.ps1` → `17818` 离线回退）。
> - **EA 自检**：版本更新后先调 `get_bridge_health()`；若 `degraded`/`incompatible`，查 `logs/melvor2_compat_report.json` 并运行 `extract_offline.py && generate.py`。

---

## 一、标准 4 步规划流程

1. **全景盘点**：`get_plan_status` → `get_game_state` + `get_bank_items` + `get_quests(state_filter="active")` + `get_equipment_and_setup` + `get_mastery_tasks()` + `get_astrology()`。
2. **查表核实**：用 `browse_knowledge` / `search_knowledge` 核实配方 ID、材料链、装备/技能门槛与**在售商店 ID**（`get_live_shop`）。
3. **静态校验**：必调 `validate_plan(plan)`，消除所有 `errors` 与高风险 `warnings`。
4. **下发与保底**：`set_action_plan(plan)`（游戏关闭时自动落盘 `pending_start`）。**最后一步务必放长周期保底步**（如采集/垂钓/观星 1–4h），防止队列跑空发呆。

---

## 二、`until` 停止条件规范与高频避坑（必读）

> 默认 `until_mode: "any"`（满足**任一**条件即切下一步）；设为 `"all"` 才需全部满足。

### 1. 场景 → 正确 `until` 速查表

| 场景 | 推荐 `until` 写法 | 禁止 / 避坑 |
|---|---|---|
| **任务制作/破墙/击杀步**（如 `CanyonSupport`、`FortressWall2`） | `{"quest_step_done": {"quest": "MelvorBase:MQ5", "step": "2"}}` | **严禁用 `action_count`**！多步工匠（`Steps>1`）与伐木墙（`BaseMaxHealth>1`）每次子步/挥斧都计 1 次 `action_count`，会提前 10×–50× 中断；且 **`step` 必须是字符串 `"0"/"1"/"2"`**（不可写数字 `0`） |
| **任务中段单步**（如 MQ6 `FortressWall1`、`ReinforcedWoodcuttersAxe`） | 破墙用 `{"item_gained": {"item": "MelvorBase:WillowLog", "amount": 20}, "until_exhausted": true}`；造单件用 `{"item_qty": {"item": "MelvorBase:ReinforcedWoodcuttersAxe", "gte": 1}}` | 仓库已有旧存货时，任务制造 Goal **只计该 Task 激活后的新增量**，用 `quest_step_done` 或 `item_gained`，勿用 `item_qty` |
| **下游依赖的前置备料/冲级步**（如凑 200 锭买工具、冲 Smithing 50 解占星） | `{"item_qty": {"item": "MelvorBase:AdamantiteBar", "gte": 200}, "until_exhausted": true}` 或 `{"skill_level": {"skill": "MelvorBase:Smithing", "gte": 50}}` | **勿在 `until_mode:"any"` 下混加过短的 `duration_seconds` 或 `action_count`**，否则提前超时会导致下游 `shop_buy` / `astrology_unlock_node` 全部失败 |
| **单步配方定次/清库存**（如烧木、单步熔炼、烹饪） | `{"item_gained": {"item": "...", "amount": 100}, "until_exhausted": true}` 或纯清仓 `{"until_exhausted": true}` | 多步护甲/武器（`Steps: 4–8`）同样用 `item_qty` / `item_gained` / `skill_level` / `duration_seconds`，勿用 `action_count` |
| **纯定时挂机 / 战斗击杀 / 地下城** | `{"duration_seconds": 3600}` / `{"kill_count": 10}` / `{"dungeon_count": 3}` | 战斗/偷窃/灵巧步必须配 `select_food` + `safety` |

### 2. 简易正反示例

```json
// ✅ 正确：多步任务制作（CanyonSupport Steps=10）+ 字符串 step + 任务闭环
{
  "label": "MQ5 制作剩余 CanyonSupport",
  "op": "start_action",
  "params": { "entity": "MelvorBase:Crafting", "recipe": "MelvorBase:CanyonSupport" },
  "until": { "quest_step_done": { "quest": "MelvorBase:MQ5", "step": "2" }, "duration_seconds": 600 }
}
// ❌ 错误：until: { "action_count": 10 } → 10 个子步只做出 1 件即提前切走！
// ❌ 错误：quest_step_done: { "quest": "MelvorBase:MQ5", "step": 2 } → step 必须是字符串 "2"！
```

```json
// ✅ 正确：前置冲级 + 买商店 + 解占星（不加过短 action_count/duration 截断）
[
  {
    "label": "锻造冲破 Smithing Lv.50",
    "op": "start_action",
    "params": { "entity": "MelvorBase:Smithing", "recipe": "MelvorBase:MithrilPlatebody" },
    "until": { "skill_level": { "skill": "MelvorBase:Smithing", "gte": 50 }, "until_exhausted": true }
  },
  { "label": "买锻造仓库 II", "op": "shop_buy", "params": { "purchase": "MelvorBase:BankSpaceSmithing2", "skip_if_purchased": true } },
  { "label": "解占星 IridanA3", "op": "astrology_unlock_node", "params": { "constellation": "MelvorBase:Iridan", "node": "MelvorBase:IridanA3", "skip_if_unlocked": true } }
]
```

### 3. 全量 `until` 字段速查
- `duration_seconds`: 运行满 N 秒
- `item_qty`: `{ "item": "MelvorBase:...", "gte": 200 }`（或 `"lte": 0`）
- `item_gained`: `{ "item": "MelvorBase:...", "amount": 50 }`（本步净增量）
- `skill_level`: `{ "skill": "MelvorBase:Mining", "gte": 65 }`
- `quest_step_done`: `{ "quest": "MelvorBase:MQ6", "step": "1" }`（**`step` 为字符串**）
- `kill_count` / `dungeon_count`: 击杀满 N 只 / 通关满 N 次
- `until_exhausted`: `true`（材料耗尽或游戏自动停步时平滑推进）
- `action_count` / `sub_action_count`: **仅适用于 1 步配方或纯计时外计数**；多步工匠（`Steps>1`）与多血量伐木禁止用来计成品数！

### 4. 其他高频避坑清单
- **占星解锁**：`free_minor_slots > 0` 不等于可解锁——每个节点有独立技能等级门槛！必须只解锁 `get_astrology()` 返回的 `unlockable_minor_nodes` / `unlockable_major_nodes`（或在计划前段先练满等级），并带 `skip_if_unlocked: true`。
- **商店购买**：游戏已下架 38 个旧版一体工具 ID（如 `MithrilPickaxe`、`SteelFishingRod`），只用 `get_live_shop()` 或 `search_knowledge(..., kind="shop")` 中的在售 ID，并带 `skip_if_purchased: true`（可配 `buy_prereqs: true`）。
- **装备穿戴**：穿戴前核实等级门槛（如 Steel 武器需 Attack 30、Steel 防具需 Defence 30、Mithril 需 40）；部分烹饪品需高 Cooking（如 `Tuna` 需 Cooking 82，未达标时可直接 `bank_sell` 生鱼）。
- **任务配方显隐**：带 `DisplayRequirements: QuestStepActive` 的配方（如 `SteelRockAnchor`、`ReinforcedWoodcuttersAxe`）必须等对应任务 Step/Task 变为 `Active` 后才能启动。

---

## 三、六大规划维度与 ROI 决策框架

1. **主线与支线任务（Quests）**：最高单次 GP/材料/区域解锁收益。Act 1 (`MQ1`→`MQ8`) → Act 2 (`MQ9`→`MQ17`) 串行推进，满足门槛优先串联「备料 → 目标 → `quest_confirm` / `quest_submit` → `quest_claim` → `quest_start` 下一主线」。
2. **专精公会任务（Mastery Guild）**（“先扫专精，再长挂机”）：
   - 准备某技能挂机 ≥1h 前，先查 `get_mastery_tasks(skill="...", max_category="Easy")`。
   - **Rank 2（5% 点数）**：几乎全技能永久 **`+10% XP`**（10–15 分钟速刷 Novice/Easy 即可拿）。
   - **Rank 3（10%）**：核心效率质变（如 Mining +5% 双倍、Woodcutting +10% 双倍伤害、Cooking +30 熟练度）。
   - **Rank 5（40%）**：额外解锁 **+1 工具带槽位 + 10% XP**。
3. **工具带、套装与商店**：优先顺序 `Auto-Eat` → `Bank Capacity`（防爆仓）→ 工具配件升级（`*Head`/`*Handle`/`*Pole`/`*Reel` + `equip_tool`）→ 技能套装（3 件套触发，见 `skills:upgrades`）。
4. **全局永久加成**：
   - **占星**：次节点按累计知识给槽（不扣知识），每解 4 个次节点赠 1 个主节点名额；点出高 ROI 节点。
   - **生火篝火 & 祈祷核心**：挂生火前 `firemaking_bonfire_add` 续篝火；Lv.72/82 可烧 `BlessedCore` / `BlessedIronCore`。
   - **狩猎 / 偷窃 / 敏捷**：狩猎支持 `start_action` 直传 `trap` / `use_bait` / `auto_swap`；偷窃注意眩晕扣血；敏捷注意 Max Hit 死亡风险。
5. **被动零占位技能（Farming & Ranching）**：完全不占主动作槽！队列开头及每 2–3 小时穿插：`farming_harvest_all` → `farming_plant_all` → `farming_water_all` → `ranching_maintain`（可扩建围栏/升阶/买动物）。
6. **战斗 / 灵巧 / 偷窃安全守卫（Proactive Auto-Eat）**：
   - 游戏内置 Auto-Eat 默认仅在 **25% Max HP**（2 档 30% / 3 档 35%）触发。**灵巧障碍 Max Hit 常高于内置血线，单靠内置会暴毙并销毁工具带装备！**
   - 优先选 `Max Hit < 内置血线` 的赛道；若 `内置血线 ≤ Max Hit < Max HP`，必须先 `select_food` 并开启主动进食：
     ```json
     "safety": { "proactive_eat": true, "min_food_qty": 100, "eat_buffer": 20, "stop_on_low_food": true }
     ```
     调度器会在启动前预检 Max Hit 并预补血，且在扣血当帧即时 `ManualEat()`，缺粮立即安全暂停。

---

## 四、Plan JSON 顶层结构示例

```json
{
  "name": "多维续跑计划",
  "pause_on_manual_override": true,
  "safety": { "min_food_qty": 80, "stop_on_low_food": true },
  "failure_policy": {
    "max_consecutive_failures": 5,
    "max_total_failures": 10,
    "pause_on_threshold": true,
    "auto_triage": true
  },
  "steps": [
    { "label": "农田收割", "op": "farming_harvest_all" },
    { "label": "牧场维护", "op": "ranching_maintain" },
    {
      "label": "长周期保底：远洋钓场 TunaRun 2h",
      "op": "start_action",
      "params": { "entity": "MelvorBase:Fishing", "recipe": "MelvorBase:TunaRun" },
      "until": { "duration_seconds": 7200 }
    }
  ]
}
```
