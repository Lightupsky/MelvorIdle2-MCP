# Changelog — Melvor2-MCP

## V0.0.6-0119a (2026-12-18)

> **MCP 插件版本**：`V0.0.6`（共 31 个 MCP 工具）  
> **适配游戏版本**：`Melvor Idle 2 v0.11.9-alpha`（`0119a`，Godot 4.8.0 + .NET 10.0.16 / `SaveVersion 34`，实测 `0.11.9-alpha.6`）  
> **内置桥接版本**：`Melvor2BridgeHook v2.6.0`

### 核心更新内容
- **同步 `v0.11.9-alpha` 游戏更新（Godot 4.8.0 / `SaveVersion 34`）**：
  - 离线知识库全量同步至 `v0.11.9-alpha.6`（Godot 4.8.0 PCK）：在售商店增至 **462** 件（新增偷窃 `Bank Box` 兑换 `+50 Bank Slots` 的 `MelvorBase:BankSpaceThieving4`，另剔除 38 件已下架旧商品）；跨系统物品联动增至 **545** 条；同步 `MQ6`（Dungeon Breakout）新增 `Hunting Lv.23` 推荐要求、灵巧 `Evade2AdvancedPath`/`Climb5AdvancedPath` 技巧由 Balancing 调整为 Jumping、`Lobster Sandwich` 售价由 160 GP 调整为 225 GP 等数据及多处英文撇号文本修正。
  - **离线存档解析升级（`save_parser.py` / `server.py`）**：新增 `SaveVersion 34`（`Alpha0_11_9`）`ActivePet.ObtainedInfo` 宠物解锁统计解析（`xp`、`training_time_ms`、`character_age_ms`），并在 `get_equipment_and_setup` 中透出 `pets_obtained_info`；顺带修复 `_decode_bonfire` 原先将 `FillableTimer`（`int32 max_ticks` + `int32 ticks_left` + `bool paused`）误按 `double` 解码导致剩余时间异常的问题。
- **桥接升级至 `v2.6.0`（Godot 4.8 主线程安全 + 调度器防误停）**：
  - **Godot 4.8 主线程安全修复（`StartupHook.cs`）**：修复 `GetGame()` 在后台线程直接调用 `FindGame()` 并反射遍历 `Godot.Node` 引擎属性触发 `Multiplayer can only be manipulated from the main thread` 报错的问题；改为经由 `RunOnMain` 在主线程执行查找，并跳过 `Godot.*` 命名空间声明的引擎属性/字段。
  - **同步调度器防误停改进与单元测试（`PlanScheduler.cs` / `bridge/tests/PlanSchedulerTests`）**：在 `DecideRunningStep` 中优先评估 `until` 停止条件再处理 `!isRunning`，并引入 `DefaultStoppedConfirmTicks` 二次确认 tick，避免最后一次动作同时达成目标并耗尽材料时误报 `action_stopped_unexpectedly`；附带 10 项 C# 单元测试（`PlanSchedulerTests`）。
- **安装脚本 `.NET` 升级兼容修复（`bridge/InstallBridge.ps1`）**：
  - 修复 Steam 更新游戏内置 `.NET` 运行时（如 `10.0.15` → `10.0.16`）覆盖 `hostfxr.dll` 后，因旧版 `hostfxr_clr.dll` 已存在而未刷新备份的问题；现自动识别微软签名 `hostfxr.dll` 并更新 `hostfxr_clr.dll`。
  - `-Rebuild` 在缺少 `gcc` 时保留预编译 `hostfxr_wrapper.dll` 并给出警告，不再强制中断 C# 桥接重编译。

---

## V0.0.5-0118a (2026-12-08)

> **MCP 插件版本**：`V0.0.5`（共 31 个 MCP 工具）  
> **适配游戏版本**：`Melvor Idle 2 v0.11.8-alpha`（`0118a`，Godot 4.7.2 / `SaveVersion 33`）  
> **内置桥接版本**：`Melvor2BridgeHook v2.5.0`

### 核心更新内容
- **商店购买（`shop_buy` / `/shop`）全面可靠化**：
  - 修复 `StateQueries` 误读不存在的 `CostTracker.CanAfford` 导致 `can_afford` 恒为 `false` 的问题，改为精准读取 `BaseCostTracker.MaxAffordable >= 1` 并输出真实 `missing_requirements` / `missing_costs`。
  - `generate.py` 新增 `knowledge/data/shop_index.json`，过滤 38 件已下架/废弃旧版 `ShopPurchase`（保留 461 件在售商品）；`OpShopBuy` 拦截废弃 ID、支持 `skip_if_purchased` 幂等跳过、`buy_prereqs` 前置链自动补买与 `max` 购买；`get_live_shop` 支持离线存档回退。
- **占星解锁与配方切换稳定性修复**：
  - 修复 `OpStartAction` 配方切换失败时仍返回 `ok=true` 导致遗留动作持续消耗材料并触发伪 `manual_override` 暂停的问题；`PlanScheduler.AdvanceStep` 在有限步结束时自动停止残留动作。
  - 修复 `OpAstrologyUnlockNode` 自动识别主/次节点与 `skip_if_unlocked` 幂等；`/astrology` 与离线占星新增 `blocked_minor_nodes` / `blocked_major_nodes` 区分「空槽」与「满足技能等级要求」。
  - 修复 `OpQuestStart` / `OpQuestClaim` 幂等性并在 `ExecuteOp` / `DispatchStep` 增加异常隔离，防止单步游戏逻辑异常（如重复启动进行中任务）误触发 `CompatibilityGuard` 熔断器。
- **新增失败累积监控与 Agent 自动排查/修订机制（MCP 工具增至 31 个）**：
  - 新增 `melvor2_mcp/triage.py` 后台守护与 `PlanScheduler.FailurePolicy`（连续/累计失败阈值、冷却、最大自动修订次数、跨进程锁与 `melvor2_failure_report.json`），支持自动拉起 Agent 排查并修订计划。
  - 新增 3 个 MCP 工具：`get_failure_recovery_status`、`configure_failure_recovery`、`trigger_agent_triage`。
- **静态校验与面向智能体文档重构**：
  - `plan_validator.py` 接入实时/离线玩家上下文，拦截废弃商店 ID、顺序错乱前置链、未达标占星节点、`DisplayRequirements` 与 `until_mode="any"` 截断风险。
  - 重构精简 `knowledge/planning.md`（压缩 34%，首屏置顶 `until` 停止条件速查表与正反示例），并在 `AGENTS.md`、`mechanics.md`、`quests.md`、`astrology.md` 及 `set_action_plan` docstring 明确多步工匠（`Steps > 1`）/ 多血量伐木禁止用 `action_count`、`quest_step_done.step` 必须为字符串等编排铁律。

---

## V0.0.4-0118a (2026-12-02)

> **MCP 插件版本**：`V0.0.4`（共 28 个 MCP 工具）  
> **适配游戏版本**：`Melvor Idle 2 v0.11.8-alpha`（`0118a`，Godot 4.7.2 / `SaveVersion 33`）  
> **内置桥接版本**：`Melvor2BridgeHook v2.4.0`

### 核心更新内容
- **同步 `0.11.8alpha` 游戏更新与 `SaveVersion 33`**：
  - 离线知识库全量同步至 `v0.11.8-alpha`：支持生火燃烧 `BlessedCore` / `BlessedIronCore`（需 Firemaking + Smithing Lv.72/82，产出 Molten Glass + Prayer Points）、`generate.py` 新增工匠/生火 `CurrencyReward` 展示、新增 `skills/hunting.md` 29 种狩猎陷阱完整对照表、同步更新的专精任务（`AttackTask162`、`ThievingTask171`、Beastcrafting/Cooking 任务调整）、早期战斗掉落率与升级消耗调整。
  - 核验 `AstrologyActionComponent` `SaveVersion 33` 新增 `_showConstellationMiniMap` 位于序列化流尾部，保持离线占星存档解码完全兼容。
- **增强 Ranching 牧场围栏与牧地支持**：
  - 新增 `ranching_buy_land`、`ranching_buy_enclosure`（同系列高阶围栏自动调用 `UpgradeTo` 无损升级；支持 `auto_buy_land` / `replace` 防误删保护）、`ranching_upgrade_enclosure`（省略 `enclosure` 自动升至 `NextEnclosure`）、`ranching_remove_enclosure`、`ranching_buy_enclosure_upgrade`（购买 `AshenEnclosureSupport` 等围栏升级）、`ranching_sell_animal`、`ranching_toggle_autobuy`，并增强 `ranching_buy_animal`（支持 `quantity` 与详尽报错）。
  - 修复 `StateQueries.BuildPassive` 原先误读 `FirstEnclosure` 而非 `CurrentEnclosure` 的问题，补全 `can_purchase`、动物状态、围栏升级与维护度输出。
- **增强 Hunting 狩猎陷阱与诱饵支持**：
  - 新增 `hunting_select_trap`（选择陷阱、`trapless`、`auto_swap`；若原启用了 Trapless 自动先 `DisableTrapless()` 再设陷）、`hunting_toggle_bait`、`hunting_toggle_trapless`。
  - `start_action` 启动狩猎支持直接传入 `trap` / `trapless` / `use_bait` / `auto_swap`，修复重复启动同猎物误 toggle 问题并提供缺陷阱诊断；`list_available_actions('Hunting')` 输出每个猎物的 `compatible_traps`（含仓库数量）与当前陷阱/诱饵状态。
- **环境与兼容自检增强**：
  - `CompatibilityGuard` 新增 Ranching 购地/围栏/升级与 Hunting 设陷/诱饵/无陷阱的反射自检；`save_io.py` 与 `InstallBridge.ps1` 自动探测 `%USERPROFILE%\.dotnet` 作为 `DOTNET_ROOT` / `dotnet` CLI。

---

## V0.0.3-0117a (2026-11-29)

> **MCP 插件版本**：`V0.0.3`（共 28 个 MCP 工具）  
> **适配游戏版本**：`Melvor Idle 2 v0.11.7-alpha`（`0117a`，Godot 4.7.2 / `SaveVersion 32`）  
> **内置桥接版本**：`Melvor2BridgeHook v2.3.0`

### 核心更新内容
- **灵巧死亡风险保护与主动智能自动进食（Proactive Auto-Eat）**：
  - **离线静态校验**：`plan_validator.py` 新增灵巧（Agility）赛道 Max Hit 死亡风险校验，结合玩家当前最大生命值与自带 Auto-Eat 阈值拦截致命赛道配置。
  - **游戏内实时护卫（`PlanScheduler v2.3.0`）**：启动赛道前自动执行实时 Max Hit 安全拦截与预补血；订阅 `Combat.Player.GlobalHealth.SelfCurrentChanged` 在每次扣血当帧即时调用 `ManualEat()` 维持血线高于 Max Hit，缺粮或补血失败时立刻安全停步并暂停计划。
- **修复专精任务解析（Issue #1）**：
  - `knowledge/generate.py`、`plan_validator.py` 与 `server.py` 完整解析全部 **35 类**专精任务目标、**7 类 `Conditions`**（战斗等级区间、敌我流派/架势、屠魔任务、激活祷告消耗、护甲/护盾）及 `ConditionGoal`/`TriggerGoal`，消除 `target` 为空与描述断层，实时/离线 `get_mastery_tasks` 均输出结构化条件字段。
- **补齐占星与全量知识库模块 + SaveVersion 32 离线存档修复**：
  - 新增 `get_astrology` MCP 工具（总计 28 个工具）与桥接 `GET /astrology` 接口；新增 `knowledge/data/astrology_index.json`（12 星座 240 节点 ID 与知识阈值）与 `knowledge/data/agility_index.json`（370 障碍 Max Hit 与捷径）。
  - 离线存档解析器（`save_parser.py`）新增 `Astrology`、`Statistics`、`Combat.Player` 解码，并修复 `SaveVersion 32` 银行标签图标导致的离线仓库解析失败问题。
  - 全面补全知识库文档：`skills/astrology.md`、`skills/agility.md`、战斗附魔/被动/三角与元素克制、农耕地块、牧场土地/围栏/升级、狩猎区域与稀有物种、偷窃掉落表与干扰装置、铁砧/星界供奉模式，以及按技能分组的 175 个 `ToolbeltSlot` ID；顺带修复 `GameOperations.AutoDetectToolbeltSlot`（`FitsInSlot`/`FitsType`）。

---

## V0.0.2-0117a (2026-11-25)

> **MCP 插件版本**：`V0.0.2`  
> **适配游戏版本**：`Melvor Idle 2 v0.11.7-alpha`（`0117a`，Godot 4.7.2 / SaveVersion `Alpha0_11_5_5`）  
> **内置桥接版本**：`Melvor2BridgeHook v2.2.0`

### 核心更新内容
- **同步 `0.11.7alpha` 游戏版本数据**：
  - 离线知识库全量同步至 `0.11.7alpha`（涵盖深渊锭/深渊钥匙 XP 调整、27 种农耕自动化消耗下调、烹饪 Rank3 +30 熟练度实装、8 种基础狩猎陷阱保底加成、敏捷奖章商店 11 子类细分与献祭砧规则更新等）。
- **新增技能专精公会（Mastery Guild）全链路支持**：
  - **知识库**：新增 `knowledge/mastery.md` 与 `knowledge/data/mastery_index.json`（覆盖全 25 技能共 **3,251 个专精任务**与 **150 项段位加成**，以及 42 套装备套装与图鉴/劫案信息）。
  - **离线解析与 MCP 工具**：`save_parser.py` 新增专精公会进度、宠物（Pets）、篝火（Bonfire）与敏捷技巧（Techniques）离线解析；MCP 扩展至 **27 个工具**，新增 `get_mastery_tasks` 查询各技能专精任务进度与推荐任务。
  - **游戏内桥接（`v2.2.0`）**：新增 `GET /mastery` 接口、`/state` 专精摘要字段，并将 `MasteryGuild` 纳入 `CompatibilityGuard` 7 大子系统反射自检。
- **六大维度规划框架升级**：
  - `knowledge/planning.md` 升级为六大维度规划规范（主/支线任务、技能专精公会、工具带/装备套装、永久加成、被动技能、战斗生态）。
- **可视化面板全面改版（`dashboard/index.html`）**：
  - 全新设计「羊皮手账 / 暗墨黄铜」双主题编辑排版界面，集成专精段位视图与 EA 兼容诊断矩阵（同步内嵌于 `Melvor2BridgeHook.dll` 及独立面板 `dashboard.py`）。

---

## V0.0.1-0116a1 (2026-11-24)

> **MCP 插件版本**：`V0.0.1`  
> **适配游戏版本**：`Melvor Idle 2 v0.11.6-alpha.1`（`0116a1`，Godot 4.7.2 / SaveVersion `Alpha0_11_5_5`）  
> **内置桥接版本**：`Melvor2BridgeHook v2.1.0`

### 首个公开测试版本核心内容
- **全离线知识库提取引擎（`knowledge/extract_offline.py` + `generate.py`）**：直接从 `Melvor2.exe` 内嵌 Godot 4 PCK 提取 `MelvorBase.json` 与中英文语言包，自动生成 1,811 物品、37 任务、499 商店、192 敌人掉落、25 技能配方与 519 条跨系统流转文档。
- **离线二进制存档全量解析（`save_parser.py` + `SaveDecompress.exe`）**：支持离线解析技能/XP、银行仓库、货币、主/支线任务进度、商店购买、装备、工具带、食物、战斗配置与屠魔任务。
- **游戏内自主计划队列调度器（`PlanScheduler`）**：支持 8 种条件切换、离线提交与断点续跑、手动操作礼让与低食物自动停战守卫。
- **全覆盖实时操控桥接（`Melvor2BridgeHook.dll` + `hostfxr_wrapper.dll`）**：纯反射零编译依赖，覆盖 30+ 项操作与 `CompatibilityGuard` 异常熔断保护。
- **双模式可视化面板与一键便携部署脚本**：提供 `Setup.ps1`、`InstallBridge.ps1`、`UninstallBridge.ps1` 与 `StartDashboard.ps1`。
