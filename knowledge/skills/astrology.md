# Astrology（占星，含完整节点 ID、知识花费与加成）

> 实体 ID：`MelvorBase:Astrology` | 星座：12 | 节点：280 | 物品观测事件：3 | 稀有天象：3
> **节点解锁机制（经反编译源码验证）**：
> - 每个星座共有 **16 个次节点（Minor Nodes）** 与 **4 个主节点（Major Nodes）**。
> - 次节点解锁**不消耗知识值**，而是按星座累计知识（`Knowledge`）达到 `MinorNodeUnlockKnowledge[k]` 阈值获得解锁槽位（每解 1 个次节点还额外叠加 `PerMinorNodeBonuses` 如 +2% 知识获取）。
> - 每解锁 **`MinorNodesPerMajorNode`（默认 4）个次节点**，自动获得 **1 个主节点（Major Node）** 解锁名额（免费解锁任意满足等级要求的主节点）。
> - 调度器解锁操作：`op: "astrology_unlock_node"`, `params: { "constellation": "MelvorBase:Deedree", "node": "MelvorBase:DeedreeA1", "skip_if_unlocked": true }`（自动识别主/次节点）。
> - **解锁避坑**：`free_minor_slots > 0` **不等于**可解锁——每个主/次节点均有独立技能等级 `UnlockRequirements`！编排计划前务必通过 `get_astrology()` 核实 `unlockable_minor_nodes` / `unlockable_major_nodes`。

## 星座总览（Constellations）

| ID | 名称 | 占星等级 | 关联技能要求 | 经验 | 间隔(s) | 基础知识 | 次节点知识阈值（第1/2/3/4/8/12/16个） | 每解次节点加成 |
|---|---|---|---|---|---|---|---|---|
| `MelvorBase:Deedree` | Deedree | 1 | Woodcutting Lv.8, Farming Lv.6 | 4 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Deedree) +2.0% |
| `MelvorBase:Terra` | Terra | 10 | Mining Lv.8, Strength Lv.8 | 7 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Terra) +2.0% |
| `MelvorBase:Ameria` | Ameria | 25 | Fishing Lv.8, Firemaking Lv.8 | 10 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Ameria) +2.0% |
| `MelvorBase:Ceedyr` | Ceedyr | 35 | Hunting Lv.8, Beastcrafting Lv.8 | 12 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Ceedyr) +2.0% |
| `MelvorBase:Iridan` | Iridan | 45 | Smithing Lv.8, Attack Lv.8 | 15 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Iridan) +2.0% |
| `MelvorBase:Syllia` | Syllia | 55 | Fletching Lv.8, Ranged Lv.8 | 21 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Syllia) +2.0% |
| `MelvorBase:Arachi` | Arachi | 70 | Runecrafting Lv.8, Magic Lv.8 | 31 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Arachi) +2.0% |
| `MelvorBase:Hyden` | Hyden | 80 | Crafting Lv.8, Prayer Lv.8 | 35 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Hyden) +2.0% |
| `MelvorBase:Vale` | Vale | 85 | Cooking Lv.8, Hitpoints Lv.14 | 39 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Vale) +2.0% |
| `MelvorBase:Ko` | Ko | 90 | Agility Lv.8, Thieving Lv.8 | 42 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Ko) +2.0% |
| `MelvorBase:Tellus` | Tellus | 92 | Defence Lv.8, Slayer Lv.8 | 45 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Tellus) +2.0% |
| `MelvorBase:Qimican` | Qimican | 95 | Herblore Lv.8, Ranching Lv.6 | 47 | 3.0 | 1 | 12 / 66 / 178 / 290 / 3,554 / 19,776 / 65,896 | Astrology.PercentKnowledge(Qimican) +2.0% |

## 占星特殊事件与稀有天象（Astrology Events）

| ID | 名称 | 类型 | 基础概率 | 奖励 / 加成 | 需求 |
|---|---|---|---|---|---|
| `MelvorBase:MeteorShower` | Meteor Shower | ItemEvent | 0.005% | 30 (+20/lv)× Meteorite Sightings Log |  |
| `MelvorBase:Starfall` | Starfall | ItemEvent | 0.2% | 250 (+15/lv)× Starfall Sightings Log |  |
| `MelvorBase:GoldenStarfall` | Golden Starfall | ItemEvent | 0.002% | 250 (+15/lv)× Golden Starfall Sightings Log |  |
| `MelvorBase:BlueMoon` | Blue Moon | RareEvent | 100% | Combat.PercentDarkness -25.0%, PercentXPGained +5.0% |  |
| `MelvorBase:BloodMoon` | Blood Moon | RareEvent | 100% | Combat.PercentSpawnInterval -50.0% |  |
| `MelvorBase:Aurora` | Aurora | RareEvent | 100% | Global.GlobalPercentActionInterval -3.0% |  |

## 各星座节点明细（全部 12 星座 × 20 节点）

### `MelvorBase:Deedree` — Deedree（Lv.1，关联：Woodcutting, Farming）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:DeedreeA1` | **Minor** | A1 |  | Woodcutting.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeA2` | **Minor** | A2 | Woodcutting Lv.20 | Woodcutting.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeA3` | **Minor** | A3 | Woodcutting Lv.50 | Woodcutting.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeA4` | **Minor** | A4 | Woodcutting Lv.80 | Woodcutting.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeB1` | **Minor** | B1 |  | Woodcutting.DoublingChance +1.0% |  |
| `MelvorBase:DeedreeB2` | **Minor** | B2 | Woodcutting Lv.20 | Woodcutting.DoublingChance +1.0% |  |
| `MelvorBase:DeedreeB3` | **Minor** | B3 | Woodcutting Lv.50 | Woodcutting.DoublingChance +1.0% |  |
| `MelvorBase:DeedreeB4` | **Minor** | B4 | Woodcutting Lv.80 | Woodcutting.DoublingChance +1.0% |  |
| `MelvorBase:DeedreeC1` | **Minor** | C1 |  | Farming.FlatDiseaseProtection +2, Farming.FlatPestProtection +2 |  |
| `MelvorBase:DeedreeC2` | **Minor** | C2 | Farming Lv.15 | Farming.FlatDiseaseProtection +2, Farming.FlatPestProtection +2 |  |
| `MelvorBase:DeedreeC3` | **Minor** | C3 | Farming Lv.40 | Farming.FlatDiseaseProtection +2, Farming.FlatPestProtection +2 |  |
| `MelvorBase:DeedreeC4` | **Minor** | C4 | Farming Lv.70 | Farming.FlatDiseaseProtection +2, Farming.FlatPestProtection +2 |  |
| `MelvorBase:DeedreeD1` | **Minor** | D1 |  | Farming.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeD2` | **Minor** | D2 | Farming Lv.15 | Farming.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeD3` | **Minor** | D3 | Farming Lv.40 | Farming.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeD4` | **Minor** | D4 | Farming Lv.70 | Farming.PercentXPGained +2.0% |  |
| `MelvorBase:DeedreeMajor1` | **Major** | Major 1 |  | Woodcutting.ApplicationChance(Trees,BushOvergrowth) +8.0% | Overgrowth grants +1 On Hit & Full Cut quantity. One stack is consumed per Full Cut. |
| `MelvorBase:DeedreeMajor2` | **Major** | Major 2 |  | Woodcutting.WeakSpotChance(Trees) +4.0% | Hitting a weakspot deals (0.1 * Max Tree HP + 3) damage |
| `MelvorBase:DeedreeMajor3` | **Major** | Major 3 |  | Farming.PercentBonusesWhileGrowing(Flowers) +50.0% |  |
| `MelvorBase:DeedreeMajor4` | **Major** | Major 4 |  | Farming.PercentInterval -8.0% |  |

### `MelvorBase:Terra` — Terra（Lv.10，关联：Mining, Strength）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:TerraA1` | **Minor** | A1 |  | Mining.PercentIncreaseRockBreakChance(Essence) +10.0% |  |
| `MelvorBase:TerraA2` | **Minor** | A2 | Mining Lv.20 | Mining.PercentIncreaseRockBreakChance(Essence) +10.0% |  |
| `MelvorBase:TerraA3` | **Minor** | A3 | Mining Lv.50 | Mining.PercentIncreaseRockBreakChance(Essence) +10.0% |  |
| `MelvorBase:TerraA4` | **Minor** | A4 | Mining Lv.80 | Mining.PercentIncreaseRockBreakChance(Essence) +10.0% |  |
| `MelvorBase:TerraB1` | **Minor** | B1 |  | Mining.PercentIncreaseRockBreakChance(Gem) +5.0% |  |
| `MelvorBase:TerraB2` | **Minor** | B2 | Mining Lv.20 | Mining.PercentIncreaseRockBreakChance(Gem) +5.0% |  |
| `MelvorBase:TerraB3` | **Minor** | B3 | Mining Lv.50 | Mining.PercentIncreaseRockBreakChance(Gem) +5.0% |  |
| `MelvorBase:TerraB4` | **Minor** | B4 | Mining Lv.80 | Mining.PercentIncreaseRockBreakChance(Gem) +5.0% |  |
| `MelvorBase:TerraC1` | **Minor** | C1 |  | Combat.FlatCombatStatValue(MeleeStrengthBonus) +2 |  |
| `MelvorBase:TerraC2` | **Minor** | C2 | Strength Lv.20 | Combat.FlatCombatStatValue(MeleeStrengthBonus) +2 |  |
| `MelvorBase:TerraC3` | **Minor** | C3 | Strength Lv.50 | Combat.FlatCombatStatValue(MeleeStrengthBonus) +2 |  |
| `MelvorBase:TerraC4` | **Minor** | C4 | Strength Lv.80 | Combat.FlatCombatStatValue(MeleeStrengthBonus) +2 |  |
| `MelvorBase:TerraD1` | **Minor** | D1 |  | Mining.PercentXPGained +2.0% |  |
| `MelvorBase:TerraD2` | **Minor** | D2 | Mining Lv.20 | Mining.PercentXPGained +2.0% |  |
| `MelvorBase:TerraD3` | **Minor** | D3 | Mining Lv.50 | Mining.PercentXPGained +2.0% |  |
| `MelvorBase:TerraD4` | **Minor** | D4 | Mining Lv.80 | Mining.PercentXPGained +2.0% |  |
| `MelvorBase:TerraMajor1` | **Major** | Major 1 |  | Mining.ShatterChance +3.0% | Shatter grants +200% Bonus Product Quantity and +100% Bonus Skill XP |
| `MelvorBase:TerraMajor2` | **Major** | Major 2 |  | Mining.PercentIncreaseRockBreakChance +0.4% |  |
| `MelvorBase:TerraMajor3` | **Major** | Major 3 |  | Effect:10% ArmourDent@OnAttack, Effect:10% ArmourDent@OnAttack, Effect:10% ArmourDent@OnAttack |  |
| `MelvorBase:TerraMajor4` | **Major** | Major 4 |  | Combat.FlatCombatLevel +4 |  |

### `MelvorBase:Ameria` — Ameria（Lv.25，关联：Fishing, Firemaking）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:AmeriaA1` | **Minor** | A1 |  | Fishing.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaA2` | **Minor** | A2 | Fishing Lv.20 | Fishing.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaA3` | **Minor** | A3 | Fishing Lv.50 | Fishing.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaA4` | **Minor** | A4 | Fishing Lv.80 | Fishing.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaB1` | **Minor** | B1 |  | Fishing.PreservationChance +4.0% |  |
| `MelvorBase:AmeriaB2` | **Minor** | B2 | Fishing Lv.20 | Fishing.PreservationChance +4.0% |  |
| `MelvorBase:AmeriaB3` | **Minor** | B3 | Fishing Lv.50 | Fishing.PreservationChance +4.0% |  |
| `MelvorBase:AmeriaB4` | **Minor** | B4 | Fishing Lv.80 | Fishing.PreservationChance +4.0% |  |
| `MelvorBase:AmeriaC1` | **Minor** | C1 |  | Firemaking.PreservationChance +1.0% |  |
| `MelvorBase:AmeriaC2` | **Minor** | C2 | Firemaking Lv.20 | Firemaking.PreservationChance +1.0% |  |
| `MelvorBase:AmeriaC3` | **Minor** | C3 | Firemaking Lv.50 | Firemaking.PreservationChance +1.0% |  |
| `MelvorBase:AmeriaC4` | **Minor** | C4 | Firemaking Lv.80 | Firemaking.PreservationChance +1.0% |  |
| `MelvorBase:AmeriaD1` | **Minor** | D1 |  | Firemaking.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaD2` | **Minor** | D2 | Firemaking Lv.20 | Firemaking.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaD3` | **Minor** | D3 | Firemaking Lv.50 | Firemaking.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaD4` | **Minor** | D4 | Firemaking Lv.80 | Firemaking.PercentXPGained +2.0% |  |
| `MelvorBase:AmeriaMajor1` | **Major** | Major 1 |  | Fishing.SecondSpecialItemChance +20.0% |  |
| `MelvorBase:AmeriaMajor2` | **Major** | Major 2 |  | Fishing.JunkRerollChance +20.0% |  |
| `MelvorBase:AmeriaMajor3` | **Major** | Major 3 |  |  | Unlocks the ability to observe Meteor Shower and Starfall events in Firemaking |
| `MelvorBase:AmeriaMajor4` | **Major** | Major 4 |  |  | Unlocks the ability to obtain Fireflies while burning Logs in Firemaking |

### `MelvorBase:Ceedyr` — Ceedyr（Lv.35，关联：Hunting, Beastcrafting）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:CeedyrA1` | **Minor** | A1 |  | Hunting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrA2` | **Minor** | A2 | Hunting Lv.20 | Hunting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrA3` | **Minor** | A3 | Hunting Lv.50 | Hunting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrA4` | **Minor** | A4 | Hunting Lv.80 | Hunting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrB1` | **Minor** | B1 |  | Hunting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrB2` | **Minor** | B2 | Hunting Lv.20 | Hunting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrB3` | **Minor** | B3 | Hunting Lv.50 | Hunting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrB4` | **Minor** | B4 | Hunting Lv.80 | Hunting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrC1` | **Minor** | C1 |  | Beastcrafting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrC2` | **Minor** | C2 | Beastcrafting Lv.20 | Beastcrafting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrC3` | **Minor** | C3 | Beastcrafting Lv.50 | Beastcrafting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrC4` | **Minor** | C4 | Beastcrafting Lv.80 | Beastcrafting.PercentXPGained +2.0% |  |
| `MelvorBase:CeedyrD1` | **Minor** | D1 |  | Beastcrafting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrD2` | **Minor** | D2 | Beastcrafting Lv.20 | Beastcrafting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrD3` | **Minor** | D3 | Beastcrafting Lv.50 | Beastcrafting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrD4` | **Minor** | D4 | Beastcrafting Lv.80 | Beastcrafting.DoublingChance +1.0% |  |
| `MelvorBase:CeedyrMajor1` | **Major** | Major 1 |  | Hunting.TrappingReattemptChance +6.0% |  |
| `MelvorBase:CeedyrMajor2` | **Major** | Major 2 |  | Hunting.PercentMaxTrackingInterval -10.0%, Hunting.PercentMaxTrackingInterval -10.0%, Hunting.PercentMaxTrackingInterval -10.0% |  |
| `MelvorBase:CeedyrMajor3` | **Major** | Major 3 |  | Beastcrafting.SkipStepChance(BeastArmour) +8.0%, Beastcrafting.SkipStepChance(BeastWeapons) +8.0% |  |
| `MelvorBase:CeedyrMajor4` | **Major** | Major 4 |  |  | Unlocks Astral Offerings toggle in Beastcrafting for Beast Weapons and Beast Armour, allowing you to offer your crafted Item in return for a potential gift. |

### `MelvorBase:Iridan` — Iridan（Lv.45，关联：Smithing, Attack）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:IridanA1` | **Minor** | A1 |  | Smithing.DoublingChance +1.0% |  |
| `MelvorBase:IridanA2` | **Minor** | A2 | Smithing Lv.20 | Smithing.DoublingChance +1.0% |  |
| `MelvorBase:IridanA3` | **Minor** | A3 | Smithing Lv.50 | Smithing.DoublingChance +1.0% |  |
| `MelvorBase:IridanA4` | **Minor** | A4 | Smithing Lv.80 | Smithing.DoublingChance +1.0% |  |
| `MelvorBase:IridanB1` | **Minor** | B1 |  | Smithing.PercentXPGained +2.0% |  |
| `MelvorBase:IridanB2` | **Minor** | B2 | Smithing Lv.20 | Smithing.PercentXPGained +2.0% |  |
| `MelvorBase:IridanB3` | **Minor** | B3 | Smithing Lv.50 | Smithing.PercentXPGained +2.0% |  |
| `MelvorBase:IridanB4` | **Minor** | B4 | Smithing Lv.80 | Smithing.PercentXPGained +2.0% |  |
| `MelvorBase:IridanC1` | **Minor** | C1 |  | Combat.FlatCombatStatValue(StabAttackBonus) +4, Combat.FlatCombatStatValue(SlashAttackBonus) +4 |  |
| `MelvorBase:IridanC2` | **Minor** | C2 | Attack Lv.20 | Combat.FlatCombatStatValue(StabAttackBonus) +4, Combat.FlatCombatStatValue(SlashAttackBonus) +4 |  |
| `MelvorBase:IridanC3` | **Minor** | C3 | Attack Lv.50 | Combat.FlatCombatStatValue(StabAttackBonus) +4, Combat.FlatCombatStatValue(SlashAttackBonus) +4 |  |
| `MelvorBase:IridanC4` | **Minor** | C4 | Attack Lv.80 | Combat.FlatCombatStatValue(StabAttackBonus) +4, Combat.FlatCombatStatValue(SlashAttackBonus) +4 |  |
| `MelvorBase:IridanD1` | **Minor** | D1 |  | Attack.PercentXPGained +2.0% |  |
| `MelvorBase:IridanD2` | **Minor** | D2 | Attack Lv.20 | Attack.PercentXPGained +2.0% |  |
| `MelvorBase:IridanD3` | **Minor** | D3 | Attack Lv.50 | Attack.PercentXPGained +2.0% |  |
| `MelvorBase:IridanD4` | **Minor** | D4 | Attack Lv.80 | Attack.PercentXPGained +2.0% |  |
| `MelvorBase:IridanMajor1` | **Major** | Major 1 |  |  | Unlocks the Sacrificial Anvil in Smithing, allowing you to sacrifice your smithed item in return for extra Skill XP, GP or a rare Collectable |
| `MelvorBase:IridanMajor2` | **Major** | Major 2 |  |  | Unlocks the Smelting -> Star Forge in Smithing, allowing to you create Alloy Bars such as Ironsteel or Dragonrune |
| `MelvorBase:IridanMajor3` | **Major** | Major 3 |  | Combat.PercentAccuracyRating(Melee) +15.0% |  |
| `MelvorBase:IridanMajor4` | **Major** | Major 4 |  | Effect:MeleeChaining@OnAttack |  |

### `MelvorBase:Syllia` — Syllia（Lv.55，关联：Fletching, Ranged）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:SylliaA1` | **Minor** | A1 |  | Combat.FlatCombatStatValue(AccurateAttackBonus) +5 |  |
| `MelvorBase:SylliaA2` | **Minor** | A2 | Ranged Lv.20 | Combat.FlatCombatStatValue(AccurateAttackBonus) +5 |  |
| `MelvorBase:SylliaA3` | **Minor** | A3 | Ranged Lv.50 | Combat.FlatCombatStatValue(AccurateAttackBonus) +5 |  |
| `MelvorBase:SylliaA4` | **Minor** | A4 | Ranged Lv.80 | Combat.FlatCombatStatValue(AccurateAttackBonus) +5 |  |
| `MelvorBase:SylliaB1` | **Minor** | B1 |  | Combat.AmmoPreservationChance +2.0% |  |
| `MelvorBase:SylliaB2` | **Minor** | B2 | Ranged Lv.20 | Combat.AmmoPreservationChance +2.0% |  |
| `MelvorBase:SylliaB3` | **Minor** | B3 | Ranged Lv.50 | Combat.AmmoPreservationChance +2.0% |  |
| `MelvorBase:SylliaB4` | **Minor** | B4 | Ranged Lv.80 | Combat.AmmoPreservationChance +2.0% |  |
| `MelvorBase:SylliaC1` | **Minor** | C1 |  | Fletching.DoublingChance +1.0% |  |
| `MelvorBase:SylliaC2` | **Minor** | C2 | Fletching Lv.20 | Fletching.DoublingChance +1.0% |  |
| `MelvorBase:SylliaC3` | **Minor** | C3 | Fletching Lv.50 | Fletching.DoublingChance +1.0% |  |
| `MelvorBase:SylliaC4` | **Minor** | C4 | Fletching Lv.80 | Fletching.DoublingChance +1.0% |  |
| `MelvorBase:SylliaD1` | **Minor** | D1 |  | Fletching.PercentXPGained +2.0% |  |
| `MelvorBase:SylliaD2` | **Minor** | D2 | Fletching Lv.20 | Fletching.PercentXPGained +2.0% |  |
| `MelvorBase:SylliaD3` | **Minor** | D3 | Fletching Lv.50 | Fletching.PercentXPGained +2.0% |  |
| `MelvorBase:SylliaD4` | **Minor** | D4 | Fletching Lv.80 | Fletching.PercentXPGained +2.0% |  |
| `MelvorBase:SylliaMajor1` | **Major** | Major 1 |  | Fletching.FlatProductQuantity(Arrows) +1, Fletching.FlatProductQuantity(Bolts) +1 |  |
| `MelvorBase:SylliaMajor2` | **Major** | Major 2 |  | Fletching.FlatProductQuantity(Boomerangs) +1, Fletching.FlatProductQuantity(Javelins) +1 |  |
| `MelvorBase:SylliaMajor3` | **Major** | Major 3 |  | Effect:RangedChaining@OnAttack |  |
| `MelvorBase:SylliaMajor4` | **Major** | Major 4 |  | Effect:30% Ensnared@OnAttack |  |

### `MelvorBase:Arachi` — Arachi（Lv.70，关联：Runecrafting, Magic）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:ArachiA1` | **Minor** | A1 |  | Runecrafting.PercentXPGained +2.0% |  |
| `MelvorBase:ArachiA2` | **Minor** | A2 | Runecrafting Lv.20 | Runecrafting.PercentXPGained +2.0% |  |
| `MelvorBase:ArachiA3` | **Minor** | A3 | Runecrafting Lv.50 | Runecrafting.PercentXPGained +2.0% |  |
| `MelvorBase:ArachiA4` | **Minor** | A4 | Runecrafting Lv.80 | Runecrafting.PercentXPGained +2.0% |  |
| `MelvorBase:ArachiB1` | **Minor** | B1 |  | Runecrafting.DoublingChance +1.0% |  |
| `MelvorBase:ArachiB2` | **Minor** | B2 | Runecrafting Lv.20 | Runecrafting.DoublingChance +1.0% |  |
| `MelvorBase:ArachiB3` | **Minor** | B3 | Runecrafting Lv.50 | Runecrafting.DoublingChance +1.0% |  |
| `MelvorBase:ArachiB4` | **Minor** | B4 | Runecrafting Lv.80 | Runecrafting.DoublingChance +1.0% |  |
| `MelvorBase:ArachiC1` | **Minor** | C1 |  | Combat.FlatCombatStatValue(OffensiveAttackBonus) +5 |  |
| `MelvorBase:ArachiC2` | **Minor** | C2 | Magic Lv.20 | Combat.FlatCombatStatValue(OffensiveAttackBonus) +5 |  |
| `MelvorBase:ArachiC3` | **Minor** | C3 | Magic Lv.50 | Combat.FlatCombatStatValue(OffensiveAttackBonus) +5 |  |
| `MelvorBase:ArachiC4` | **Minor** | C4 | Magic Lv.80 | Combat.FlatCombatStatValue(OffensiveAttackBonus) +5 |  |
| `MelvorBase:ArachiD1` | **Minor** | D1 |  | Combat.RunePreservationChance +2.0% |  |
| `MelvorBase:ArachiD2` | **Minor** | D2 | Magic Lv.20 | Combat.RunePreservationChance +2.0% |  |
| `MelvorBase:ArachiD3` | **Minor** | D3 | Magic Lv.50 | Combat.RunePreservationChance +2.0% |  |
| `MelvorBase:ArachiD4` | **Minor** | D4 | Magic Lv.80 | Combat.RunePreservationChance +2.0% |  |
| `MelvorBase:ArachiMajor1` | **Major** | Major 1 |  | Runecrafting.PercentIngredientCost(StavesWands) -20.0%, Runecrafting.PercentIngredientCost(BasicMagicGear) -20.0%, Runecrafting.PercentIngredientCost(IntermediateWizardGear) -20.0%, Runecrafting.PercentIngredientCost(AdvancedWizardGear) -20.0% |  |
| `MelvorBase:ArachiMajor2` | **Major** | Major 2 |  | Runecrafting.FlatProductQuantity(RunecraftingElementalRunes) +2, Runecrafting.FlatProductQuantity(RunecraftingSecondaryRunes) +1 |  |
| `MelvorBase:ArachiMajor3` | **Major** | Major 3 |  | Combat.FlatCombatLevel +4 |  |
| `MelvorBase:ArachiMajor4` | **Major** | Major 4 |  | Effect:MagicChaining@OnAttack |  |

### `MelvorBase:Hyden` — Hyden（Lv.80，关联：Crafting, Prayer）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:HydenA1` | **Minor** | A1 |  | Prayer.PercentXPGained +2.0% |  |
| `MelvorBase:HydenA2` | **Minor** | A2 | Prayer Lv.20 | Prayer.PercentXPGained +2.0% |  |
| `MelvorBase:HydenA3` | **Minor** | A3 | Prayer Lv.50 | Prayer.PercentXPGained +2.0% |  |
| `MelvorBase:HydenA4` | **Minor** | A4 | Prayer Lv.80 | Prayer.PercentXPGained +2.0% |  |
| `MelvorBase:HydenB1` | **Minor** | B1 |  | Combat.CostPreservationChance +2.0% |  |
| `MelvorBase:HydenB2` | **Minor** | B2 | Prayer Lv.20 | Combat.CostPreservationChance +2.0% |  |
| `MelvorBase:HydenB3` | **Minor** | B3 | Prayer Lv.50 | Combat.CostPreservationChance +2.0% |  |
| `MelvorBase:HydenB4` | **Minor** | B4 | Prayer Lv.80 | Combat.CostPreservationChance +2.0% |  |
| `MelvorBase:HydenC1` | **Minor** | C1 |  | Crafting.PercentXPGained +2.0% |  |
| `MelvorBase:HydenC2` | **Minor** | C2 | Crafting Lv.20 | Crafting.PercentXPGained +2.0% |  |
| `MelvorBase:HydenC3` | **Minor** | C3 | Crafting Lv.50 | Crafting.PercentXPGained +2.0% |  |
| `MelvorBase:HydenC4` | **Minor** | C4 | Crafting Lv.80 | Crafting.PercentXPGained +2.0% |  |
| `MelvorBase:HydenD1` | **Minor** | D1 |  | Crafting.DoublingChance +1.0% |  |
| `MelvorBase:HydenD2` | **Minor** | D2 | Crafting Lv.20 | Crafting.DoublingChance +1.0% |  |
| `MelvorBase:HydenD3` | **Minor** | D3 | Crafting Lv.50 | Crafting.DoublingChance +1.0% |  |
| `MelvorBase:HydenD4` | **Minor** | D4 | Crafting Lv.80 | Crafting.DoublingChance +1.0% |  |
| `MelvorBase:HydenMajor1` | **Major** | Major 1 |  | Crafting.FlatProductQuantity(CraftingGems) +1 |  |
| `MelvorBase:HydenMajor2` | **Major** | Major 2 |  |  | Unlocks Astral Jewellery in Crafting |
| `MelvorBase:HydenMajor3` | **Major** | Major 3 |  | Combat.BuriableDoublingChance +8.0% |  |
| `MelvorBase:HydenMajor4` | **Major** | Major 4 |  | FlatPrayerCost -1 |  |

### `MelvorBase:Vale` — Vale（Lv.85，关联：Cooking, Hitpoints）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:ValeA1` | **Minor** | A1 |  | PercentHealing +2.0% |  |
| `MelvorBase:ValeA2` | **Minor** | A2 | Hitpoints Lv.20 | PercentHealing +2.0% |  |
| `MelvorBase:ValeA3` | **Minor** | A3 | Hitpoints Lv.50 | PercentHealing +2.0% |  |
| `MelvorBase:ValeA4` | **Minor** | A4 | Hitpoints Lv.80 | PercentHealing +2.0% |  |
| `MelvorBase:ValeB1` | **Minor** | B1 |  | FoodPreservationChance +1.0% |  |
| `MelvorBase:ValeB2` | **Minor** | B2 | Hitpoints Lv.20 | FoodPreservationChance +1.0% |  |
| `MelvorBase:ValeB3` | **Minor** | B3 | Hitpoints Lv.50 | FoodPreservationChance +1.0% |  |
| `MelvorBase:ValeB4` | **Minor** | B4 | Hitpoints Lv.80 | FoodPreservationChance +1.0% |  |
| `MelvorBase:ValeC1` | **Minor** | C1 |  | Cooking.PercentXPGained +2.0% |  |
| `MelvorBase:ValeC2` | **Minor** | C2 | Cooking Lv.20 | Cooking.PercentXPGained +2.0% |  |
| `MelvorBase:ValeC3` | **Minor** | C3 | Cooking Lv.50 | Cooking.PercentXPGained +2.0% |  |
| `MelvorBase:ValeC4` | **Minor** | C4 | Cooking Lv.80 | Cooking.PercentXPGained +2.0% |  |
| `MelvorBase:ValeD1` | **Minor** | D1 |  | Cooking.FlatProficiency +10 |  |
| `MelvorBase:ValeD2` | **Minor** | D2 | Cooking Lv.20 | Cooking.FlatProficiency +10 |  |
| `MelvorBase:ValeD3` | **Minor** | D3 | Cooking Lv.50 | Cooking.FlatProficiency +10 |  |
| `MelvorBase:ValeD4` | **Minor** | D4 | Cooking Lv.80 | Cooking.FlatProficiency +10 |  |
| `MelvorBase:ValeMajor1` | **Major** | Major 1 |  | Cooking.PercentProductQuantity(Bait) +50.0% |  |
| `MelvorBase:ValeMajor2` | **Major** | Major 2 |  | Cooking.PreservationChanceOnFail +50.0% |  |
| `MelvorBase:ValeMajor3` | **Major** | Major 3 |  | Effect:50% Safety@FoodEaten |  |
| `MelvorBase:ValeMajor4` | **Major** | Major 4 |  | Global.GlobalFlatAutoEatThreshold +5.0% |  |

### `MelvorBase:Ko` — Ko（Lv.90，关联：Agility, Thieving）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:KoA1` | **Minor** | A1 |  | Thieving.PercentXPGained +2.0% |  |
| `MelvorBase:KoA2` | **Minor** | A2 | Thieving Lv.20 | Thieving.PercentXPGained +2.0% |  |
| `MelvorBase:KoA3` | **Minor** | A3 | Thieving Lv.50 | Thieving.PercentXPGained +2.0% |  |
| `MelvorBase:KoA4` | **Minor** | A4 | Thieving Lv.80 | Thieving.PercentXPGained +2.0% |  |
| `MelvorBase:KoB1` | **Minor** | B1 |  | Thieving.FlatStealth +10 |  |
| `MelvorBase:KoB2` | **Minor** | B2 | Thieving Lv.20 | Thieving.FlatStealth +10 |  |
| `MelvorBase:KoB3` | **Minor** | B3 | Thieving Lv.50 | Thieving.FlatStealth +10 |  |
| `MelvorBase:KoB4` | **Minor** | B4 | Thieving Lv.80 | Thieving.FlatStealth +10 |  |
| `MelvorBase:KoC1` | **Minor** | C1 |  | Agility.PercentXPGained +2.0% |  |
| `MelvorBase:KoC2` | **Minor** | C2 | Agility Lv.20 | Agility.PercentXPGained +2.0% |  |
| `MelvorBase:KoC3` | **Minor** | C3 | Agility Lv.50 | Agility.PercentXPGained +2.0% |  |
| `MelvorBase:KoC4` | **Minor** | C4 | Agility Lv.80 | Agility.PercentXPGained +2.0% |  |
| `MelvorBase:KoD1` | **Minor** | D1 |  | Agility.PercentDamageTaken -1.0% |  |
| `MelvorBase:KoD2` | **Minor** | D2 | Agility Lv.20 | Agility.PercentDamageTaken -1.0% |  |
| `MelvorBase:KoD3` | **Minor** | D3 | Agility Lv.50 | Agility.PercentDamageTaken -1.0% |  |
| `MelvorBase:KoD4` | **Minor** | D4 | Agility Lv.80 | Agility.PercentDamageTaken -1.0% |  |
| `MelvorBase:KoMajor1` | **Major** | Major 1 |  | Thieving.FlatFortuneUnderSuccess +20 |  |
| `MelvorBase:KoMajor2` | **Major** | Major 2 |  | Thieving.SameAreaPickpocketChance +10.0% |  |
| `MelvorBase:KoMajor3` | **Major** | Major 3 |  | Agility.KeepObstacleRewardOnFail +1 |  |
| `MelvorBase:KoMajor4` | **Major** | Major 4 |  |  | Unlocks Night Sprints in Agility. |

### `MelvorBase:Tellus` — Tellus（Lv.92，关联：Defence, Slayer）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:TellusA1` | **Minor** | A1 |  | Combat.FlatCombatStatValue(BlockAttackBonus) +4, Combat.FlatCombatStatValue(LongRangeAttackBonus) +4, Combat.FlatCombatStatValue(DefensiveAttackBonus) +4 |  |
| `MelvorBase:TellusA2` | **Minor** | A2 | Defence Lv.20 | Combat.FlatCombatStatValue(BlockAttackBonus) +4, Combat.FlatCombatStatValue(LongRangeAttackBonus) +4, Combat.FlatCombatStatValue(DefensiveAttackBonus) +4 |  |
| `MelvorBase:TellusA3` | **Minor** | A3 | Defence Lv.50 | Combat.FlatCombatStatValue(BlockAttackBonus) +4, Combat.FlatCombatStatValue(LongRangeAttackBonus) +4, Combat.FlatCombatStatValue(DefensiveAttackBonus) +4 |  |
| `MelvorBase:TellusA4` | **Minor** | A4 | Defence Lv.80 | Combat.FlatCombatStatValue(BlockAttackBonus) +4, Combat.FlatCombatStatValue(LongRangeAttackBonus) +4, Combat.FlatCombatStatValue(DefensiveAttackBonus) +4 |  |
| `MelvorBase:TellusB1` | **Minor** | B1 |  | Combat.FlatProtectionRating +20 |  |
| `MelvorBase:TellusB2` | **Minor** | B2 | Defence Lv.20 | Combat.FlatProtectionRating +20 |  |
| `MelvorBase:TellusB3` | **Minor** | B3 | Defence Lv.50 | Combat.FlatProtectionRating +20 |  |
| `MelvorBase:TellusB4` | **Minor** | B4 | Defence Lv.80 | Combat.FlatProtectionRating +20 |  |
| `MelvorBase:TellusC1` | **Minor** | C1 |  | Slayer.PercentRewardCurrency +4.0% |  |
| `MelvorBase:TellusC2` | **Minor** | C2 | Slayer Lv.20 | Slayer.PercentRewardCurrency +4.0% |  |
| `MelvorBase:TellusC3` | **Minor** | C3 | Slayer Lv.50 | Slayer.PercentRewardCurrency +4.0% |  |
| `MelvorBase:TellusC4` | **Minor** | C4 | Slayer Lv.80 | Slayer.PercentRewardCurrency +4.0% |  |
| `MelvorBase:TellusD1` | **Minor** | D1 |  | Defence.PercentXPGained +2.0% |  |
| `MelvorBase:TellusD2` | **Minor** | D2 | Defence Lv.20 | Defence.PercentXPGained +2.0% |  |
| `MelvorBase:TellusD3` | **Minor** | D3 | Defence Lv.50 | Defence.PercentXPGained +2.0% |  |
| `MelvorBase:TellusD4` | **Minor** | D4 | Defence Lv.80 | Defence.PercentXPGained +2.0% |  |
| `MelvorBase:TellusMajor1` | **Major** | Major 1 |  | Slayer.PercentRerollCost -20.0%, Slayer.PercentExtensionCost -20.0% |  |
| `MelvorBase:TellusMajor2` | **Major** | Major 2 |  | Combat.FlatSpawnInterval -250 |  |
| `MelvorBase:TellusMajor3` | **Major** | Major 3 |  | Effect:5% Protected@WhenAttacked |  |
| `MelvorBase:TellusMajor4` | **Major** | Major 4 |  | Combat.AttackDamageNegationChance +4.0% |  |

### `MelvorBase:Qimican` — Qimican（Lv.95，关联：Herblore, Ranching）

- **次节点累计知识阈值（1–16）**：`#1:12, #2:66, #3:178, #4:290, #5:582, #6:1,194, #7:2,374, #8:3,554, #9:5,744, #10:9,076, #11:14,426, #12:19,776, #13:27,842, #14:38,640, #15:52,268, #16:65,896`
- **主节点解锁规则**：每解锁 **4** 个次节点可免费解锁 1 个主节点（共 4 个主节点）。

| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |
|---|---|---|---|---|---|
| `MelvorBase:QimicanA1` | **Minor** | A1 |  | Herblore.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanA2` | **Minor** | A2 | Herblore Lv.20 | Herblore.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanA3` | **Minor** | A3 | Herblore Lv.50 | Herblore.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanA4` | **Minor** | A4 | Herblore Lv.80 | Herblore.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanB1` | **Minor** | B1 |  | Herblore.DoublingChance +1.0% |  |
| `MelvorBase:QimicanB2` | **Minor** | B2 | Herblore Lv.20 | Herblore.DoublingChance +1.0% |  |
| `MelvorBase:QimicanB3` | **Minor** | B3 | Herblore Lv.50 | Herblore.DoublingChance +1.0% |  |
| `MelvorBase:QimicanB4` | **Minor** | B4 | Herblore Lv.80 | Herblore.DoublingChance +1.0% |  |
| `MelvorBase:QimicanC1` | **Minor** | C1 |  | Ranching.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanC2` | **Minor** | C2 | Ranching Lv.20 | Ranching.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanC3` | **Minor** | C3 | Ranching Lv.50 | Ranching.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanC4` | **Minor** | C4 | Ranching Lv.70 | Ranching.PercentXPGained +2.0% |  |
| `MelvorBase:QimicanD1` | **Minor** | D1 |  | Ranching.FoodPreservationChance +2.0% |  |
| `MelvorBase:QimicanD2` | **Minor** | D2 | Ranching Lv.20 | Ranching.FoodPreservationChance +2.0% |  |
| `MelvorBase:QimicanD3` | **Minor** | D3 | Ranching Lv.50 | Ranching.FoodPreservationChance +2.0% |  |
| `MelvorBase:QimicanD4` | **Minor** | D4 | Ranching Lv.70 | Ranching.FoodPreservationChance +2.0% |  |
| `MelvorBase:QimicanMajor1` | **Major** | Major 1 |  |  | Unlocks the Catalyst Toolbelt Slot in Herblore |
| `MelvorBase:QimicanMajor2` | **Major** | Major 2 |  | PreservationChance +8.0% |  |
| `MelvorBase:QimicanMajor3` | **Major** | Major 3 |  | Ranching.PercentMaintenanceInterval +50.0% |  |
| `MelvorBase:QimicanMajor4` | **Major** | Major 4 |  | Ranching.FlatHappiness +0.05 |  |
