# Melvor Idle 2 技能专精公会（Mastery Guild）与专精任务总览

> 离线提取自 `MelvorBase.json`：覆盖全部 **25 项技能**、**3,405 个专精任务**、**175 个专精段位**与 **150 项永久段位加成**。
> **核心规划价值**：
> - 难度与点数：`Novice` (1pt) · `Easy` (2pt) · `Adept` (3pt) · `Intermediate` (5pt) · `Hard` (8pt) · `Expert` (12pt)
> - 段位阈值：Rank 1 (0%) → **Rank 2 (5%：几乎所有技能永久 +10% XP!)** → **Rank 3 (10%：核心效率质变，如采矿+5%双倍/烹饪+30熟练度/伐木+10%双倍伤害)** → **Rank 4 (20%：关键解锁)** → **Rank 5 (40%：额外工具带槽位 + 10% XP)** → Rank 6 (65%) → Rank 7 (100%)
> - **黄金法则**：在安排某技能长期挂机冲级前，先花 5–15 分钟顺手清掉该技能的 `Novice` / `Easy` 低门槛专精任务，即可白嫖 **Rank 2 (+10% XP)** 甚至 **Rank 3 效率加成**！

## 25 技能段位加成速查表

| 技能 | 任务数 | 总点数 | Rank 2 (5%) | Rank 3 (10%) | Rank 4 (20%) | Rank 5 (40%) |
|---|---|---|---|---|---|---|
| **Agility** | 72 | 280 | (14pt) Agility.PercentXPGained +10.0% | (28pt) Agility.SkipObstacleChance +5.0% | (56pt) Coming Soon | (112pt) Agility.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Astrology** | 135 | 569 | (28pt) Astrology.PercentXPGained +10.0% | (57pt) Astrology.PercentEventChance +25.0%, Astrology.PercentEventChance +25.0% | (114pt) You gain the ability to observe rare Aurora events while training Combat or Non-Combat Skills, excluding Farming and Ranching. | (228pt) Astrology.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Attack** | 160 | 551 | (28pt) Attack.PercentXPGained +10.0% | (55pt) Combat.PercentCombatStatValue(StabAttackBonus) +8.0%, Combat.PercentCombatStatValue(SlashAttackBonus) +8.0%, Combat.PercentCombatStatValue(CrushAttackBonus) +8.0%, Combat.PercentCombatStatValue(BlockAttackBonus) +8.0% | (110pt) Combat.PercentEvasionRating -10.0%, Combat.PercentEvasionRating -10.0% | (220pt) Attack.PercentXPGained +10.0%, Combat.MinHitBasedOnMaxHit(Melee) +0.05 |
| **Beastcrafting** | 111 | 347 | (17pt) Beastcrafting.PercentXPGained +10.0% | (35pt) Beastcrafting.DoublingChance +5.0%, Beastcrafting.PreservationChance +3.0% | (69pt) Coming Soon | (139pt) Beastcrafting.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Cooking** | 144 | 440 | (22pt) Cooking.PercentXPGained +10.0% | (44pt) Cooking.FlatProficiency +30 | (88pt) Recipe Bases can now be purchased from the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop. | (176pt) Cooking.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Crafting** | 133 | 375 | (19pt) Crafting.PercentXPGained +10.0% | (38pt) Crafting.FlatProductQuantity(LeatherTanning) +1 | (75pt) Unlocks Cedric's Crafting Counter in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Crafting) | (150pt) Crafting.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill Unlocks Tan's Tanning Emporium in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Crafting) |
| **Defence** | 204 | 696 | (35pt) Defence.PercentXPGained +10.0% | (70pt) Combat.PercentEvasionRating +15.0%, Combat.PercentProtectionRating +5.0% | (139pt) Combat.PercentAccuracyRating -10.0%, Combat.PercentAccuracyRating -10.0% | (278pt) Defence.PercentXPGained +10.0%; Another bonus coming soon |
| **Farming** | 122 | 411 | (21pt) Farming.PercentXPGained +10.0% | (41pt) Farming.PercentProductQuantity(CompostBins) +50.0% | (82pt) Coming Soon | (164pt) Farming.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Firemaking** | 63 | 215 | (11pt) Firemaking.PercentXPGained +10.0% | (22pt) Firemaking.DoublingChance +5.0%, Firemaking.PreservationChance +5.0% | (43pt) Coming Soon | (86pt) Firemaking.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Fishing** | 116 | 361 | (18pt) Fishing.PercentXPGained +10.0% | (36pt) Fishing.DoublingChance +10.0%, Fishing.IncreasedSpecialProductChance +25.0% | (72pt) Unlocks the Priority Fishing mechanic. Coming Soon - Unlocks the Secret Cove Fishing Location | (144pt) Fishing.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Fletching** | 120 | 326 | (16pt) Fletching.PercentXPGained +10.0% | (33pt) Fletching.DoublingChance +5.0%, Fletching.PreservationChance +5.0% | (65pt) Fletching.FlatProductQuantity(Arrows) +1, Fletching.FlatProductQuantity(Javelins) +1; Unlocks Finn's Fletching Factorium in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Fletching) | (130pt) Fletching.PercentXPGained +10.0%, Fletching.FlatProductQuantity(Bolts) +1, Fletching.FlatProductQuantity(Boomerangs) +1; Unlocks an extra Toolbelt Slot for this Skill |
| **Herblore** | 209 | 576 | (29pt) Herblore.PercentXPGained +10.0% | (58pt) Herblore.DoublingChance +5.0%, Herblore.PreservationChance +3.0% | (115pt) Coming Soon - Unlocks Potion Decanter | (230pt) Herblore.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill Coming Soon - Unlocks Potion Purifier |
| **Hitpoints** | 112 | 352 | (18pt) Hitpoints.PercentXPGained +10.0% | (35pt) FoodPreservationChance +8.0% | (70pt) Coming Soon | (141pt) Hitpoints.PercentXPGained +10.0%; Another bonus coming soon |
| **Hunting** | 129 | 477 | (24pt) Hunting.PercentXPGained +10.0% | (48pt) Hunting.FlatTrappingSuccessChance +5.0% | (95pt) Hunting.PercentSurveyInterval -50.0%; Unlocks Higrad's Hunting Hall in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Hunting) | (191pt) Hunting.PercentXPGained +10.0%, Hunting.PreservationChance +10.0%, Hunting.DoublingChance +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Magic** | 184 | 693 | (35pt) Magic.PercentXPGained +10.0% | (69pt) Combat.PercentCombatStatValue(OffensiveAttackBonus) +8.0%, Combat.PercentCombatStatValue(DefensiveAttackBonus) +8.0%, Combat.FlatCombatStatValue(MagicDamageBonus) +0.08 | (139pt) Combat.RunePreservationChance +8.0% | (277pt) Magic.PercentXPGained +10.0%; Another bonus coming soon |
| **Mining** | 98 | 341 | (17pt) Mining.PercentXPGained +10.0% | (34pt) Mining.DoublingChance +5.0% | (68pt) Coming Soon | (136pt) Mining.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Prayer** | 133 | 408 | (20pt) Prayer.PercentXPGained +10.0% | (41pt) Combat.CostPreservationChance +8.0% | (82pt) Bank.PercentReward +25.0% | (163pt) Prayer.PercentXPGained +10.0%; Coming Soon |
| **Ranching** | 136 | 512 | (26pt) Ranching.PercentXPGained +10.0% | (51pt) Ranching.DoublingChance +10.0% | (102pt) Ranching.PercentMaintenanceInterval +1, Ranching.PercentFoodConsumptionInterval +1 | (205pt) Ranching.PercentXPGained +10.0%, Ranching.PercentLifespanInterval +50.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Ranged** | 187 | 708 | (35pt) Ranged.PercentXPGained +10.0% | (71pt) Combat.PercentCombatStatValue(AccurateAttackBonus) +8.0%, Combat.PercentCombatStatValue(PowerfulAttackBonus) +8.0%, Combat.PercentCombatStatValue(LongRangeAttackBonus) +8.0% | (142pt) Combat.AmmoPreservationChance +8.0% | (283pt) Ranged.PercentXPGained +10.0%; Another bonus coming soon |
| **Runecrafting** | 77 | 293 | (15pt) Runecrafting.PercentXPGained +10.0% | (29pt) Runecrafting.FlatProductQuantity(RunecraftingElementalRunes) +2 | (59pt) You can now create Rune Packs | (117pt) Runecrafting.PercentXPGained +10.0%, Runecrafting.FlatProductQuantity(RunecraftingElementalRunes) +1, Runecrafting.FlatProductQuantity(RunecraftingSecondaryRunes) +1; Unlocks an extra Toolbelt Slot for this Skill |
| **Slayer** | 103 | 348 | (17pt) Slayer.PercentXPGained +10.0% | (35pt) Combat.PercentMaxHit +8.0% | (70pt) (COMING SOON) You gain access to Superior Slayer Enemies which grant much larger Slayer rewards. | (139pt) Slayer.PercentXPGained +10.0%; All Slayer Masters gain an extra Task Blocking slot. Another bonus coming soon. |
| **Smithing** | 86 | 294 | (15pt) Smithing.PercentXPGained +10.0% | (29pt) Smithing.DoublingChance +5.0%, Smithing.PreservationChance +5.0% | (59pt) Coming Soon | (118pt) Smithing.PercentXPGained +10.0%, Smithing.PercentInterval(Smelting) -20.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Strength** | 135 | 393 | (20pt) Strength.PercentXPGained +10.0% | (39pt) Combat.PercentCombatStatValue(MeleeStrengthBonus) +6.0%, Combat.PercentCombatStatValue(RangedStrengthBonus) +6.0% | (79pt) Combat.PercentCombatStatValue(Armour) -10.0%, Combat.PercentCombatStatValue(Armour) -10.0% | (157pt) Strength.PercentXPGained +10.0%, Combat.PercentPowerRating(Melee) +15.0%, Combat.PercentPowerRating(Ranged) +15.0% |
| **Thieving** | 171 | 529 | (26pt) Thieving.PercentXPGained +10.0% | (53pt) Thieving.FlatStealth +60 | (106pt) Thieving.FlatFortune +40, Thieving.PercentRareLootChance +50.0% | (212pt) Thieving.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **Woodcutting** | 113 | 413 | (21pt) Woodcutting.PercentXPGained +10.0% | (41pt) Woodcutting.DoubleDamageChance +10.0% | (83pt) Woodcutting.FlatOnHitItemQuantity(BirdNest) +1, Woodcutting.FlatOnHitItemQuantity(EagleNest) +1 | (165pt) Woodcutting.PercentXPGained +10.0%, Woodcutting.PercentMaxHealth -20.0%; Unlocks an extra Toolbelt Slot for this Skill |

## 各技能速刷专精任务示例（Novice / Easy，完整 3,405 项请调用 `get_mastery_tasks`）

### Agility（共 72 任务 / 280 点，Rank 2 需 14 点，Rank 3 需 28 点）

- `[Novice +1pt]` 条件:Agility Lv.10 (`AgilityTask1`)
- `[Novice +1pt]` 条件:敏捷技巧 Jumping Lv.5 (`AgilityTask12`)
- `[Novice +1pt]` 条件:敏捷技巧 Evading Lv.5 (`AgilityTask17`)
- `[Novice +1pt]` 条件:敏捷技巧 Balancing Lv.5 (`AgilityTask22`)
- `[Novice +1pt]` 条件:敏捷技巧 Rappelling Lv.5 (`AgilityTask27`)
- `[Novice +1pt]` 条件:AgilityItemGained: 150× Agility Mark (`AgilityTask42`)
- `[Novice +1pt]` 条件:AgilityItemGained: 2,500× Arena Reward Token (`AgilityTask48`)
- `[Novice +1pt]` 条件:完成敏捷赛道 Arena1 30 次 (`AgilityTask53`)
- `[Novice +1pt]` 条件:完成敏捷赛道 Arena2 30 次 (`AgilityTask55`)
- `[Novice +1pt]` 条件:完成敏捷赛道 Arena3 20 次 (`AgilityTask58`)

### Astrology（共 135 任务 / 569 点，Rank 2 需 28 点，Rank 3 需 57 点）

- `[Novice +1pt]` 条件:Astrology Lv.10 (`AstrologyTask1`)
- `[Novice +1pt]` 条件:占星 Tellus 解锁次节点 ≥ 2 (`AstrologyTask103`)
- `[Novice +1pt]` 条件:占星 Qimican 解锁次节点 ≥ 2 (`AstrologyTask111`)
- `[Novice +1pt]` 条件:占星观测 Starfall 1 次 (`AstrologyTask119`)
- `[Novice +1pt]` 条件:占星观测 MeteorShower 1 次 (`AstrologyTask129`)
- `[Novice +1pt]` 条件:AstrologyTotalMinorNodesUnlocked ≥ 8 (`AstrologyTask13`)
- `[Novice +1pt]` 条件:占星 Deedree 解锁次节点 ≥ 2 (`AstrologyTask23`)
- `[Novice +1pt]` 条件:占星 Terra 解锁次节点 ≥ 2 (`AstrologyTask31`)
- `[Novice +1pt]` 条件:占星 Ameria 解锁次节点 ≥ 2 (`AstrologyTask39`)
- `[Novice +1pt]` 条件:占星 Ceedyr 解锁次节点 ≥ 2 (`AstrologyTask47`)

### Attack（共 160 任务 / 551 点，Rank 2 需 28 点，Rank 3 需 55 点）

- `[Novice +1pt]` 装备物品 Amulet of Melee (`AmuletOfMelee`) (`AttackTask144`)
- `[Novice +1pt]` 条件:Attack Lv.10 (`AttackTask3`)
- `[Novice +1pt]` 击杀 1× Kythiss, the Venom Queen [Melee] (`AttackTask117`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 Melee） [Melee] (`AttackTask76`)
- `[Novice +1pt]` 击杀 30× 战斗等级 80–89 的敌人（敌人使用 Magic） [Melee] (`AttackTask103`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 Magic） [Melee] (`AttackTask107`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 Magic） [Melee] (`AttackTask112`)
- `[Novice +1pt]` 击杀 30× 战斗等级 70–79 的敌人（敌人使用 Magic） [Melee] (`AttackTask99`)
- `[Novice +1pt]` 击杀 40× 战斗等级 90–94 的敌人（敌人使用 Ranged） [Melee] (`AttackTask35`)
- `[Novice +1pt]` 击杀 40× 战斗等级 94–99 的敌人（敌人使用 Ranged） [Melee] (`AttackTask40`)

### Beastcrafting（共 111 任务 / 347 点，Rank 2 需 17 点，Rank 3 需 35 点）

- `[Novice +1pt]` 条件:Beastcrafting Lv.10 (`BeastcraftingTask7`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask103`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask107`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask70`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask73`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask76`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask79`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask82`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask85`)
- `[Novice +1pt]` Beastcrafting 完成步骤 100 次 (`BeastcraftingTask88`)

### Cooking（共 144 任务 / 440 点，Rank 2 需 22 点，Rank 3 需 44 点）

- `[Novice +1pt]` 条件:Cooking Lv.10 (`CookingTask1`)
- `[Novice +1pt]` 烹饪 50× TunaSharkSushi (`CookingTask112`)
- `[Novice +1pt]` 烹饪 50× GlowingSoup (`CookingTask127`)
- `[Novice +1pt]` 烹饪 60× PumpkinPie (`CookingTask81`)
- `[Novice +1pt]` 烹饪 70× VegetableSushi (`CookingTask115`)
- `[Novice +1pt]` 烹饪 80× GlowingSushi (`CookingTask110`)
- `[Novice +1pt]` 烹饪 85× TunaSandwich (`CookingTask38`)
- `[Novice +1pt]` 烹饪 90× LobsterSandwich (`CookingTask36`)
- `[Novice +1pt]` 烹饪 90× VegetableSoup (`CookingTask97`)
- `[Novice +1pt]` 烹饪 100× SalmonSushi (`CookingTask106`)

### Crafting（共 133 任务 / 375 点，Rank 2 需 19 点，Rank 3 需 38 点）

- `[Novice +1pt]` 条件:CraftingItemGained: 400× Topaz (`CraftingTask1`)
- `[Novice +1pt]` 条件:CraftingItemGained: 250× Emerald (`CraftingTask10`)
- `[Novice +1pt]` 条件:CraftingItemGained: 300× Basic Net (`CraftingTask101`)
- `[Novice +1pt]` 条件:CraftingItemGained: 250× Reinforced Net (`CraftingTask102`)
- `[Novice +1pt]` 条件:CraftingItemGained: 125× Fortified Net (`CraftingTask104`)
- `[Novice +1pt]` 条件:CraftingItemGained: 150× Basic Large Bird Net (`CraftingTask108`)
- `[Novice +1pt]` 条件:CraftingItemGained: 120× Reinforced Large Bird Net (`CraftingTask109`)
- `[Novice +1pt]` 条件:CraftingItemGained: 75× Fortified Large Bird Net (`CraftingTask111`)
- `[Novice +1pt]` 条件:CraftingItemGained: 100× Basic Pitfall Trap (`CraftingTask115`)
- `[Novice +1pt]` 条件:CraftingItemGained: 75× Reinforced Pitfall Trap (`CraftingTask116`)

### Defence（共 204 任务 / 696 点，Rank 2 需 35 点，Rank 3 需 70 点）

- `[Novice +1pt]` 条件:Defence Lv.10 (`DefenceTask3`)
- `[Novice +1pt]` 击杀 10× 战斗等级 90–94 的敌人 [Defensive] (`DefenceTask102`)
- `[Novice +1pt]` 击杀 10× 战斗等级 95–99 的敌人 [Defensive] (`DefenceTask106`)
- `[Novice +1pt]` 击杀 10× 战斗等级 90–94 的敌人 [Block] (`DefenceTask34`)
- `[Novice +1pt]` 击杀 10× 战斗等级 95–99 的敌人 [Block] (`DefenceTask38`)
- `[Novice +1pt]` 击杀 10× 战斗等级 90–94 的敌人 [LongRange] (`DefenceTask68`)
- `[Novice +1pt]` 击杀 10× 战斗等级 95–99 的敌人 [LongRange] (`DefenceTask72`)
- `[Novice +1pt]` 击杀 20× 战斗等级 40–49 的敌人 [Block] (`DefenceTask19`)
- `[Novice +1pt]` 击杀 20× 战斗等级 50–59 的敌人 [Block] (`DefenceTask22`)
- `[Novice +1pt]` 击杀 20× 战斗等级 60–69 的敌人 [Block] (`DefenceTask25`)

### Farming（共 122 任务 / 411 点，Rank 2 需 21 点，Rank 3 需 41 点）

- `[Novice +1pt]` 条件:Farming Lv.10 (`FarmingTask1`)
- `[Novice +1pt]` 条件:FarmingItemGained: 1,000× Onion (`FarmingTask10`)
- `[Novice +1pt]` 条件:FarmingItemGained: 900× Lettuce (`FarmingTask13`)
- `[Novice +1pt]` 条件:FarmingItemGained: 800× Strawberry (`FarmingTask16`)
- `[Novice +1pt]` 条件:FarmingItemGained: 700× Garlic (`FarmingTask19`)
- `[Novice +1pt]` 条件:FarmingItemGained: 400× Corn (`FarmingTask22`)
- `[Novice +1pt]` 条件:FarmingItemGained: 200× Watermelon (`FarmingTask25`)
- `[Novice +1pt]` 条件:FarmingItemGained: 250× Snape Grass (`FarmingTask29`)
- `[Novice +1pt]` 条件:FarmingItemGained: 400× Carrot (`FarmingTask33`)
- `[Novice +1pt]` 条件:FarmingItemGained: 100× Pumpkin (`FarmingTask38`)

### Firemaking（共 63 任务 / 215 点，Rank 2 需 11 点，Rank 3 需 22 点）

- `[Novice +1pt]` 条件:Firemaking Lv.10 (`FiremakingTask1`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 250× Charcoal (`FiremakingTask43`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 500× Ash (`FiremakingTask48`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 100× Soot (`FiremakingTask53`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 1× Cinder (`FiremakingTask58`)
- `[Novice +1pt]` 生火燃烧 50× RedwoodLog (`FiremakingTask38`)
- `[Novice +1pt]` 生火燃烧 100× MahoganyLog (`FiremakingTask22`)
- `[Novice +1pt]` 生火燃烧 100× YewLog (`FiremakingTask25`)
- `[Novice +1pt]` 生火燃烧 100× MagicLog (`FiremakingTask29`)
- `[Novice +1pt]` 生火燃烧 100× HardOakLog (`FiremakingTask33`)

### Fishing（共 116 任务 / 361 点，Rank 2 需 18 点，Rank 3 需 36 点）

- `[Novice +1pt]` 条件:Fishing Lv.10 (`FishingTask1`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× Pearl Clam (`FishingTask76`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× Rusty Ancient Dagger (`FishingTask82`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× Lemon Chest (`FishingTask88`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× Seaweed Clump (`FishingTask92`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× Steadfast Net (`FishingTask96`)
- `[Novice +1pt]` 钓鱼 50× SharkCove (`FishingTask56`)
- `[Novice +1pt]` 钓鱼 50× BountifulCorals (`FishingTask60`)
- `[Novice +1pt]` 钓鱼 50× TunaRun (`FishingTask64`)
- `[Novice +1pt]` 钓鱼 50× SunlitStretch (`FishingTask68`)

### Fletching（共 120 任务 / 326 点，Rank 2 需 16 点，Rank 3 需 33 点）

- `[Novice +1pt]` 条件:FletchingItemGained: 100× Normal Bow (`FletchingTask1`)
- `[Novice +1pt]` 条件:FletchingItemGained: 60× Magic Bow (`FletchingTask10`)
- `[Novice +1pt]` 条件:FletchingItemGained: 900× Emerald Bolts (`FletchingTask102`)
- `[Novice +1pt]` 条件:FletchingItemGained: 850× Diamond Bolts (`FletchingTask105`)
- `[Novice +1pt]` 条件:FletchingItemGained: 800× Jadestone Bolts (`FletchingTask110`)
- `[Novice +1pt]` 条件:Fletching Lv.10 (`FletchingTask122`)
- `[Novice +1pt]` 条件:FletchingItemGained: 55× Redwood Bow (`FletchingTask13`)
- `[Novice +1pt]` 条件:FletchingItemGained: 1,750× Willow Boomerang (`FletchingTask16`)
- `[Novice +1pt]` 条件:FletchingItemGained: 1,750× Maple Boomerang (`FletchingTask19`)
- `[Novice +1pt]` 条件:FletchingItemGained: 1,200× Magic Boomerang (`FletchingTask22`)

### Herblore（共 209 任务 / 576 点，Rank 2 需 29 点，Rank 3 需 58 点）

- `[Novice +1pt]` 条件:Herblore Lv.10 (`HerbloreTask7`)
- `[Novice +1pt]` Herblore 触发保留 25× Barrentoe Herb (`HerbloreTask67`)
- `[Novice +1pt]` Herblore 触发保留 50× Penril Herb (`HerbloreTask44`)
- `[Novice +1pt]` Herblore 触发保留 50× Sourweed Herb (`HerbloreTask46`)
- `[Novice +1pt]` Herblore 触发保留 50× Mantalyme Herb (`HerbloreTask48`)
- `[Novice +1pt]` Herblore 触发保留 50× Nomel Herb (`HerbloreTask51`)
- `[Novice +1pt]` Herblore 触发保留 50× Oxilyme Herb (`HerbloreTask54`)
- `[Novice +1pt]` Herblore 触发保留 50× Sporlyle Herb (`HerbloreTask58`)
- `[Novice +1pt]` Herblore 触发保留 50× Larx Herb (`HerbloreTask62`)
- `[Novice +1pt]` 炼金酿造 250× SuperHuntingPotion [Potency2] (`HerbloreTask140`)

### Hitpoints（共 112 任务 / 352 点，Rank 2 需 18 点，Rank 3 需 35 点）

- `[Novice +1pt]` 装备物品 Hobgolbin Chief Cape (`HobgolbinChiefCape`) (`HitpointsTask107`)
- `[Novice +1pt]` 条件:Hitpoints Lv.10 (`HitpointsTask3`)
- `[Novice +1pt]` 通过状态 Bleed 造成伤害 3,000（战斗等级 25–49 的敌人） (`HitpointsTask75`)
- `[Novice +1pt]` 生命偷取回复 5,000（战斗等级 25–49 的敌人） (`HitpointsTask60`)
- `[Novice +1pt]` 造成总伤害 9,000（战斗等级 1–9 的敌人） (`HitpointsTask9`)
- `[Novice +1pt]` 通过状态 Bleed 造成伤害 10,000（战斗等级 50–74 的敌人） (`HitpointsTask78`)
- `[Novice +1pt]` 造成总伤害 20,000（战斗等级 10–19 的敌人） (`HitpointsTask11`)
- `[Novice +1pt]` 造成总伤害 20,000（战斗等级 20–29 的敌人） (`HitpointsTask14`)
- `[Novice +1pt]` 生命偷取回复 20,000（战斗等级 50–74 的敌人） (`HitpointsTask63`)
- `[Novice +1pt]` 自动进食回复 20,000（战斗等级 1–24 的敌人） (`HitpointsTask90`)

### Hunting（共 129 任务 / 477 点，Rank 2 需 24 点，Rank 3 需 48 点）

- `[Novice +1pt]` 条件:Hunting Lv.10 (`HuntingTask1`)
- `[Novice +1pt]` 条件:狩猎图鉴 1 种动物达到 Lv.5 (`HuntingTask7`)
- `[Novice +1pt]` 狩猎捕获 5× Harpy [零失败] (`HuntingTask101`)
- `[Novice +1pt]` 狩猎捕获 5× BlackFangSpider [零失败] (`HuntingTask105`)
- `[Novice +1pt]` 狩猎捕获 5× ScabjawBeast [零失败] (`HuntingTask109`)
- `[Novice +1pt]` 狩猎捕获 5× Spectre [零失败] (`HuntingTask114`)
- `[Novice +1pt]` 狩猎捕获 5× Griffin [零失败] (`HuntingTask119`)
- `[Novice +1pt]` 狩猎捕获 5× BushlandRabbit [零失败] (`HuntingTask92`)
- `[Novice +1pt]` 狩猎捕获 5× WildBoar [零失败] (`HuntingTask95`)
- `[Novice +1pt]` 狩猎捕获 5× GreenToad [零失败] (`HuntingTask98`)

### Magic（共 184 任务 / 693 点，Rank 2 需 35 点，Rank 3 需 69 点）

- `[Novice +1pt]` 装备物品 Amulet of Magic (`AmuletOfMagic`) (`MagicTask155`)
- `[Novice +1pt]` 条件:Magic Lv.10 (`MagicTask3`)
- `[Novice +1pt]` 击杀 1× Ghelbak, the Hob Chief [Magic] (`MagicTask117`)
- `[Novice +1pt]` 77s 内击杀 1× Magmor, the Molten Behemoth (`MagicTask140`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 Magic） [Magic] (`MagicTask76`)
- `[Novice +1pt]` 击杀 30× 战斗等级 80–89 的敌人（敌人使用 Ranged） [Magic] (`MagicTask103`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 Ranged） [Magic] (`MagicTask107`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 Ranged） [Magic] (`MagicTask112`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 Melee） [Magic] (`MagicTask40`)
- `[Novice +1pt]` 击杀 30× 战斗等级 70–79 的敌人（敌人使用 Magic） [Magic] (`MagicTask63`)

### Mining（共 98 任务 / 341 点，Rank 2 需 17 点，Rank 3 需 34 点）

- `[Novice +1pt]` 条件:Mining Lv.10 (`MiningTask1`)
- `[Novice +1pt]` 条件:MiningItemGained: 1× Geode (`MiningTask92`)
- `[Novice +1pt]` 采矿 150× Topaz (`MiningTask55`)
- `[Novice +1pt]` 采矿 150× Sapphire (`MiningTask58`)
- `[Novice +1pt]` 采矿 150× Emerald (`MiningTask64`)
- `[Novice +1pt]` 采矿 150× Diamond (`MiningTask68`)
- `[Novice +1pt]` 采矿 150× Ruby (`MiningTask78`)
- `[Novice +1pt]` 采矿 250× Clay (`MiningTask10`)
- `[Novice +1pt]` 采矿 250× CopperOre (`MiningTask13`)
- `[Novice +1pt]` 采矿 250× RuneEssence (`MiningTask16`)

### Prayer（共 133 任务 / 408 点，Rank 2 需 20 点，Rank 3 需 41 点）

- `[Novice +1pt]` 条件:CombatItemGained: 250× Bone (`PrayerTask101`)
- `[Novice +1pt]` 条件:CombatItemGained: 125× Big Bone (`PrayerTask104`)
- `[Novice +1pt]` 条件:CombatItemGained: 63× Large Bone (`PrayerTask107`)
- `[Novice +1pt]` 条件:CombatItemGained: 150× Blessed Log (`PrayerTask111`)
- `[Novice +1pt]` 条件:CombatItemGained: 125× Blessed Oak Log (`PrayerTask114`)
- `[Novice +1pt]` 条件:CombatItemGained: 100× Blessed Willow Log (`PrayerTask117`)
- `[Novice +1pt]` 条件:CombatItemGained: 125× Small Dragon Bone (`PrayerTask121`)
- `[Novice +1pt]` 条件:CombatItemGained: 38× Large Dragon Bone (`PrayerTask125`)
- `[Novice +1pt]` 条件:CombatItemGained: 60× Blood Ashes (`PrayerTask130`)
- `[Novice +1pt]` 条件:Prayer Lv.10 (`PrayerTask3`)

### Ranching（共 136 任务 / 512 点，Rank 2 需 26 点，Rank 3 需 51 点）

- `[Novice +1pt]` 条件:Ranching Lv.10 (`RanchingTask1`)
- `[Novice +1pt]` 条件:RanchingItemGained: 750× Mealworm (`RanchingTask100`)
- `[Novice +1pt]` 条件:RanchingItemGained: 800× Honey (`RanchingTask105`)
- `[Novice +1pt]` 条件:RanchingItemGained: 900× Silk (`RanchingTask110`)
- `[Novice +1pt]` 条件:RanchingItemGained: 150× Elk Antler (`RanchingTask125`)
- `[Novice +1pt]` 条件:牧场 Chicken RanchingAnimalTimeSpentAliveStatistic ≥ 100 (`RanchingTask142`)
- `[Novice +1pt]` 条件:牧场 Cow RanchingAnimalTimeSpentAliveStatistic ≥ 85 (`RanchingTask147`)
- `[Novice +1pt]` 条件:牧场 Sheep RanchingAnimalTimeSpentAliveStatistic ≥ 85 (`RanchingTask152`)
- `[Novice +1pt]` 条件:牧场 Pig RanchingAnimalTimeSpentAliveStatistic ≥ 90 (`RanchingTask157`)
- `[Novice +1pt]` 条件:牧场 Bee RanchingAnimalTimeSpentAliveStatistic ≥ 375 (`RanchingTask162`)

### Ranged（共 187 任务 / 708 点，Rank 2 需 35 点，Rank 3 需 71 点）

- `[Novice +1pt]` 装备物品 Amulet of Ranged (`AmuletOfRanged`) (`RangedTask157`)
- `[Novice +1pt]` 条件:Ranged Lv.10 (`RangedTask3`)
- `[Novice +1pt]` 击杀 1× Morgis, the Grave Corruptor [Ranged] (`RangedTask117`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 Melee） [Ranged] (`RangedTask112`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 Ranged） [Ranged] (`RangedTask76`)
- `[Novice +1pt]` 击杀 30× 战斗等级 80–89 的敌人（敌人使用 Melee） [Ranged] (`RangedTask103`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 Melee） [Ranged] (`RangedTask107`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 Magic） [Ranged] (`RangedTask35`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 Magic） [Ranged] (`RangedTask40`)
- `[Novice +1pt]` 击杀 30× 战斗等级 70–79 的敌人（敌人使用 Ranged） [Ranged] (`RangedTask63`)

### Runecrafting（共 77 任务 / 293 点，Rank 2 需 15 点，Rank 3 需 29 点）

- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× Air Rune (`RunecraftingTask1`)
- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× Earth Rune (`RunecraftingTask11`)
- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× Fire Rune (`RunecraftingTask16`)
- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× Water Rune (`RunecraftingTask6`)
- `[Novice +1pt]` 条件:Runecrafting Lv.10 (`RunecraftingTask72`)
- `[Novice +1pt]` Runecrafting 制作 45× [RunecraftingBattlestaves] (`RunecraftingTask43`)
- `[Novice +1pt]` Runecrafting 制作 50× [RunecraftingFuryStaves] (`RunecraftingTask56`)
- `[Novice +1pt]` Runecrafting 制作 60× [RunecraftingBattlewands] (`RunecraftingTask40`)
- `[Novice +1pt]` Runecrafting 制作 60× [RunecraftingFuryWands] (`RunecraftingTask52`)
- `[Novice +1pt]` Runecrafting 制作 75× [RunecraftingMysticWands] (`RunecraftingTask46`)

### Slayer（共 103 任务 / 348 点，Rank 2 需 17 点，Rank 3 需 35 点）

- `[Novice +1pt]` 条件:屠魔大师 Allevia 完成任务 ≥ 1 (`SlayerTask11`)
- `[Novice +1pt]` 条件:屠魔大师 Satsgar 完成任务 ≥ 1 (`SlayerTask13`)
- `[Novice +1pt]` 条件:屠魔大师 Fells 完成任务 ≥ 1 (`SlayerTask16`)
- `[Novice +1pt]` 条件:屠魔大师 Galan 完成任务 ≥ 1 (`SlayerTask19`)
- `[Novice +1pt]` 条件:屠魔大师 Hans 完成任务 ≥ 1 (`SlayerTask22`)
- `[Novice +1pt]` 条件:屠魔大师 Feriken 完成任务 ≥ 1 (`SlayerTask26`)
- `[Novice +1pt]` 条件:Slayer Lv.10 (`SlayerTask3`)
- `[Novice +1pt]` 条件:屠魔大师 Telbran 完成任务 ≥ 1 (`SlayerTask30`)
- `[Novice +1pt]` 条件:屠魔大师 Mariabelle 完成任务 ≥ 1 (`SlayerTask34`)
- `[Novice +1pt]` 条件:屠魔大师 Zaos 完成任务 ≥ 1 (`SlayerTask39`)

### Smithing（共 86 任务 / 294 点，Rank 2 需 15 点，Rank 3 需 29 点）

- `[Novice +1pt]` 条件:Smithing Lv.10 (`SmithingTask94`)
- `[Novice +1pt]` Smithing 触发保留 50× Dragonite Bar (`SmithingTask77`)
- `[Novice +1pt]` Smithing 触发保留 60× Dawnsteel Bar (`SmithingTask62`)
- `[Novice +1pt]` Smithing 触发保留 70× Runite Bar (`SmithingTask48`)
- `[Novice +1pt]` Smithing 触发保留 80× Adamantite Bar (`SmithingTask37`)
- `[Novice +1pt]` Smithing 跳过步骤 250 次 (`SmithingTask82`)
- `[Novice +1pt]` Smithing 产出总价值 ≥ 250,000 GP (`SmithingTask88`)
- `[Easy +2pt]` 条件:Smithing Lv.30 (`SmithingTask95`)
- `[Easy +2pt]` Smithing 触发保留 300× Dragonite Bar (`SmithingTask78`)
- `[Easy +2pt]` Smithing 触发保留 400× Runite Bar (`SmithingTask49`)

### Strength（共 135 任务 / 393 点，Rank 2 需 20 点，Rank 3 需 39 点）

- `[Novice +1pt]` 条件:Strength Lv.10 (`StrengthTask3`)
- `[Novice +1pt]` 击杀 40× 任意敌人（敌人护甲 ≥ 100） [Powerful] (`StrengthTask130`)
- `[Novice +1pt]` 单次命中伤害 ≥ 670 共 50 次（战斗等级 ≥ 75 的敌人，架势 Powerful） (`StrengthTask100`)
- `[Novice +1pt]` 单次命中伤害 ≥ 900 共 50 次（战斗等级 ≥ 91 的敌人，架势 Powerful） (`StrengthTask104`)
- `[Novice +1pt]` 单次命中伤害 ≥ 70 共 50 次（战斗等级 ≥ 1 的敌人，架势 Crush） (`StrengthTask75`)
- `[Novice +1pt]` 单次命中伤害 ≥ 210 共 50 次（战斗等级 ≥ 25 的敌人，架势 Crush） (`StrengthTask77`)
- `[Novice +1pt]` 单次命中伤害 ≥ 350 共 50 次（战斗等级 ≥ 50 的敌人，架势 Crush） (`StrengthTask80`)
- `[Novice +1pt]` 单次命中伤害 ≥ 470 共 50 次（战斗等级 ≥ 75 的敌人，架势 Crush） (`StrengthTask83`)
- `[Novice +1pt]` 单次命中伤害 ≥ 630 共 50 次（战斗等级 ≥ 91 的敌人，架势 Crush） (`StrengthTask87`)
- `[Novice +1pt]` 单次命中伤害 ≥ 140 共 50 次（战斗等级 ≥ 1 的敌人，架势 Powerful） (`StrengthTask92`)

### Thieving（共 171 任务 / 529 点，Rank 2 需 26 点，Rank 3 需 53 点）

- `[Novice +1pt]` 条件:ThievingItemGained: 1× Experimenter Book (`ThievingTask103`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× Forbidden Grimoire (`ThievingTask108`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× Gold Quiver (`ThievingTask119`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× Jewelled Necklace (`ThievingTask125`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× Commoner Shoes (`ThievingTask127`)
- `[Novice +1pt]` 条件:ThievingItemGained: 200× Ancient Stone Splint (`ThievingTask134`)
- `[Novice +1pt]` 条件:ThievingItemGained: 10× Gemstone Fragment (`ThievingTask137`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× Beastcrafter's Knife (`ThievingTask147`)
- `[Novice +1pt]` 条件:Thieving Lv.10 (`ThievingTask7`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× Thug Armband (`ThievingTask90`)

### Woodcutting（共 113 任务 / 413 点，Rank 2 需 21 点，Rank 3 需 41 点）

- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× Bird Nest (`WoodcuttingTask43`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× Eagle Nest (`WoodcuttingTask46`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× Drake Nest (`WoodcuttingTask49`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× Oak Tree Seed (`WoodcuttingTask52`)
- `[Novice +1pt]` 条件:Woodcutting Lv.10 (`WoodcuttingTask76`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 500× Stick (`WoodcuttingTask82`)
- `[Novice +1pt]` 伐木 100× RedwoodTree (`WoodcuttingTask28`)
- `[Novice +1pt]` 伐木 150× HardOakTree (`WoodcuttingTask25`)
- `[Novice +1pt]` 伐木 200× NormalTree (`WoodcuttingTask1`)
- `[Novice +1pt]` 伐木 200× TeakTree (`WoodcuttingTask10`)
