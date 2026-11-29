# Agility（敏捷 / 灵巧，含障碍 Max Hit 与捷径）

> 实体 ID：`MelvorBase:Agility` | 赛道：38 | 路线：61 | 障碍：370 | 技巧：5
> **死亡风险警示**：敏捷障碍失败会受到 `1 ~ Damage` 点随机伤害（`Damage` 即该障碍的 **Max Hit**）。若敏捷中 HP 归零死亡，会**随机销毁一件已装备的敏捷工具带物品**（或 10% 堆叠道具）！
> 游戏自带 Auto-Eat 默认仅在 **25% Max HP**（Auto Eat 2 = 30%，Auto Eat 3 = 35%）触发。当赛道 **Max Hit ≥ Auto-Eat 阈值血量** 时，自带 Auto-Eat **无法保证存活**，规划时必须选择更安全赛道或启用调度器 `safety.proactive_eat: true`！

## 技巧（Techniques）

| ID | 名称 | 上限 | 难度达标加成（DifficultyMetBonuses） |
|---|---|---|---|
| `MelvorBase:Climbing` | Climbing | Lv.40 | Agility.RepeatFailedObstacleChance +20.0% |
| `MelvorBase:Jumping` | Jumping | Lv.40 | Agility.FlatObstacleRewardQuantity +1 |
| `MelvorBase:Evading` | Evading | Lv.40 | Agility.PercentInterval -8.0% |
| `MelvorBase:Balancing` | Balancing | Lv.40 | Agility.FlatTrapSuccessChance +15.0% |
| `MelvorBase:Rappelling` | Rappelling | Lv.40 | Agility.SkipObstacleChance +10.0% |

## 赛道与路线总览（含障碍 Max Hit）

| 赛道 ID | 名称 | 路线 ID | 地点 | 等级 | 经验/技巧XP | 障碍数(陷阱) | **Max Hit** | 路线总伤害 | 难度范围 | 涉及技巧 | 入场费 / 需求 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `MelvorBase:Climb1` | Climb 1 | `Climb1SimplePath` | ClimbTraining | 1 | 3/5 | 2 | **25** | 50 | 2-3 | Climbing |  |
| `MelvorBase:Climb2` | Climb 2 | `Climb2SimplePath` | ClimbTraining | 5 | 3/7 | 3 | **32** | 96 | 4-5 | Climbing |  |
| `MelvorBase:Climb3` | Climb 3 | `Climb3SimplePath` | ClimbTraining | 10 | 13/19 | 3 | **42** | 126 | 6-8 | Climbing |  |
| `MelvorBase:Climb3` | Climb 3 | `Climb3AdvancedPath` | ClimbTraining | 10 | 10/19 | 3 | **42** | 126 | 7-8 | Climbing, Jumping |  |
| `MelvorBase:Jump1` | Jump 1 | `Jump1SimplePath` | JumpTraining | 10 | 8/10 | 2 | **42** | 84 | 3-4 | Jumping |  |
| `MelvorBase:Arena1` | Arena 1 | `Arena1AdvancedPath` | Arenas | 20 | 96/0 | 6 (1陷阱) | **62** | 372 | 10-13 | Climbing, Jumping | 5× Arena Entry Ticket |
| `MelvorBase:Evade1` | Evade 1 | `Evade1SimplePath` | EvadeTraining | 25 | 17/13 | 2 | **72** | 144 | 3-4 | Evading |  |
| `MelvorBase:Jump2` | Jump 2 | `Jump2SimplePath` | JumpTraining | 25 | 34/31 | 3 | **72** | 216 | 13-14 | Jumping |  |
| `MelvorBase:Jump2` | Jump 2 | `Jump2AdvancedPath` | JumpTraining | 25 | 24/31 | 3 | **72** | 216 | 12-15 | Evading, Jumping |  |
| `MelvorBase:Climb4` | Climb 4 | `Climb4SimplePath` | ClimbTraining | 30 | 55/44 | 4 | **82** | 328 | 18-19 | Climbing |  |
| `MelvorBase:Climb4` | Climb 4 | `Climb4AdvancedPath` | ClimbTraining | 30 | 52/44 | 4 | **82** | 328 | 16-20 | Climbing, Evading |  |
| `MelvorBase:Arena2` | Arena 2 | `Arena2AdvancedPath` | Arenas | 40 | 236/0 | 7 (1陷阱) | **102** | 714 | 18-22 | Climbing, Evading, Jumping | 10× Arena Entry Ticket |
| `MelvorBase:Evade2` | Evade 2 | `Evade2SimplePath` | EvadeTraining | 40 | 74/49 | 4 | **102** | 408 | 12-15 | Evading |  |
| `MelvorBase:Evade2` | Evade 2 | `Evade2AdvancedPath` | EvadeTraining | 40 | 102/49 | 4 | **102** | 408 | 12-16 | Balancing, Evading |  |
| `MelvorBase:AbyssalVaultEscape` | Abyssal Vault Escape | `AbyssalVaultEscapeAdvancedPath` | AbyssalVault | 45 | 400/0 | 10 (1陷阱) | **102** | 1020 | 18-22 | Climbing, Evading, Jumping |  |
| `MelvorBase:Jump3` | Jump 3 | `Jump3SimplePath` | JumpTraining | 45 | 91/111 | 4 | **112** | 448 | 16-19 | Jumping |  |
| `MelvorBase:Jump3` | Jump 3 | `Jump3AdvancedPath` | JumpTraining | 45 | 92/111 | 4 | **112** | 448 | 16-20 | Climbing, Jumping |  |
| `MelvorBase:Climb5` | Climb 5 | `Climb5SimplePath` | ClimbTraining | 50 | 185/132 | 6 | **147** | 882 | 22-27 | Climbing |  |
| `MelvorBase:Climb5` | Climb 5 | `Climb5AdvancedPath` | ClimbTraining | 50 | 196/132 | 6 | **147** | 882 | 22-26 | Balancing, Climbing |  |
| `MelvorBase:NightClimb` | Night Climb | `NightClimbAdvancedPath` | NightSprints | 50 | 369/0 | 10 | **147** | 1470 | 24-26 | Climbing, Evading, Jumping |  |
| `MelvorBase:Balance1` | Balance 1 | `Balance1SimplePath` | BalanceTraining | 55 | 74/28 | 2 | **159** | 318 | 4-5 | Balancing |  |
| `MelvorBase:AshenLandsTrail` | Ashen Lands Trail | `AshenLandsTrailAdvancedPath` | UniqueTrails | 60 | 1105/0 | 9 (3陷阱) | **195** | 1755 | 25-30 | Balancing, Climbing, Evading, Jumping | BankItemFound: 1× Map to Ashen Lands |
| `MelvorBase:Evade3` | Evade 3 | `Evade3SimplePath` | EvadeTraining | 60 | 244/255 | 5 | **171** | 855 | 20-24 | Evading |  |
| `MelvorBase:Evade3` | Evade 3 | `Evade3AdvancedPath` | EvadeTraining | 60 | 238/255 | 5 | **171** | 855 | 20-23 | Climbing, Evading |  |
| `MelvorBase:FleshboundPassage` | Fleshbound Passage | `FleshboundPassageAdvancedPath` | TheSunkenTower | 60 | 800/0 | 10 | **171** | 1710 | 25-30 | Balancing, Climbing, Evading, Jumping |  |
| `MelvorBase:SinewChasm` | Sinew Chasm | `SinewChasmAdvancedPath` | TheSunkenTower | 60 | 800/0 | 6 (6陷阱) | **171** | 1026 | 28-33 |  |  |
| `MelvorBase:Jump4` | Jump 4 | `Jump4SimplePath` | JumpTraining | 65 | 360/406 | 6 | **183** | 1098 | 22-28 | Jumping |  |
| `MelvorBase:Jump4` | Jump 4 | `Jump4AdvancedPath` | JumpTraining | 65 | 362/406 | 6 | **183** | 1098 | 23-29 | Balancing, Jumping |  |
| `MelvorBase:Arena3` | Arena 3 | `Arena3AdvancedPath` | Arenas | 70 | 1012/0 | 8 (2陷阱) | **195** | 1560 | 28-34 | Balancing, Climbing, Evading, Jumping | 20× Arena Entry Ticket |
| `MelvorBase:Climb6` | Climb 6 | `Climb6SimplePath` | ClimbTraining | 70 | 449/516 | 7 | **195** | 1365 | 25-31 | Climbing |  |
| `MelvorBase:Climb6` | Climb 6 | `Climb6AdvancedPath` | ClimbTraining | 70 | 478/516 | 7 | **195** | 1365 | 26-29 | Climbing, Rappelling |  |
| `MelvorBase:MoonlightDash` | Moonlight Dash | `MoonlightDashAdvancedPath` | NightSprints | 70 | 870/0 | 12 | **195** | 2340 | 32-34 | Balancing, Climbing, Evading, Jumping |  |
| `MelvorBase:Rappell1` | Rappell 1 | `Rappell1SimplePath` | RappellTraining | 70 | 153/40 | 2 | **195** | 390 | 4-5 | Rappelling |  |
| `MelvorBase:Balance2` | Balance 2 | `Balance2SimplePath` | BalanceTraining | 75 | 411/336 | 5 | **207** | 1035 | 16-18 | Balancing |  |
| `MelvorBase:Balance2` | Balance 2 | `Balance2AdvancedPath` | BalanceTraining | 75 | 424/336 | 5 | **207** | 1035 | 16-19 | Balancing, Rappelling |  |
| `MelvorBase:DenseCaveTrail` | Dense Cave Trail | `DenseCaveTrailAdvancedPath` | UniqueTrails | 80 | 1546/0 | 10 (2陷阱) | **255** | 2550 | 28-33 | Balancing, Climbing, Jumping, Rappelling | BankItemFound: 1× Map to Dense Cave |
| `MelvorBase:Evade4` | Evade 4 | `Evade4SimplePath` | EvadeTraining | 80 | 560/812 | 7 | **255** | 1785 | 25-32 | Evading |  |
| `MelvorBase:Evade4` | Evade 4 | `Evade4AdvancedPath` | EvadeTraining | 80 | 643/812 | 7 | **255** | 1785 | 26-31 | Evading, Rappelling |  |
| `MelvorBase:Rappell2` | Rappell 2 | `Rappell2SimplePath` | RappellTraining | 83 | 477/369 | 5 | **266** | 1330 | 16-20 | Rappelling |  |
| `MelvorBase:Rappell2` | Rappell 2 | `Rappell2AdvancedPath` | RappellTraining | 83 | 479/369 | 5 | **266** | 1330 | 16-21 | Climbing, Rappelling |  |
| `MelvorBase:Jump5` | Jump 5 | `Jump5SimplePath` | JumpTraining | 85 | 624/698 | 7 | **269** | 1883 | 25-30 | Jumping |  |
| `MelvorBase:Jump5` | Jump 5 | `Jump5AdvancedPath` | JumpTraining | 85 | 719/698 | 7 | **269** | 1883 | 26-31 | Jumping, Rappelling |  |
| `MelvorBase:ToragGroundsTrail` | Torag Grounds Trail | `ToragGroundsTrailAdvancedPath` | UniqueTrails | 85 | 1558/0 | 10 (3陷阱) | **269** | 2690 | 31-38 | Balancing, Evading, Jumping, Rappelling | BankItemFound: 1× Map to Torag Grounds |
| `MelvorBase:Balance3` | Balance 3 | `Balance3SimplePath` | BalanceTraining | 87 | 622/696 | 7 | **276** | 1932 | 25-32 | Balancing |  |
| `MelvorBase:Balance3` | Balance 3 | `Balance3AdvancedPath` | BalanceTraining | 87 | 824/696 | 7 | **276** | 1932 | 26-33 | Balancing, Climbing |  |
| `MelvorBase:Arena4` | Arena 4 | `Arena4AdvancedPath` | Arenas | 90 | 2009/0 | 10 (2陷阱) | **283** | 2830 | 36-40 | Balancing, Climbing, Jumping, Rappelling | 25× Arena Entry Ticket |
| `MelvorBase:Climb7` | Climb 7 | `Climb7SimplePath` | ClimbTraining | 90 | 750/1001 | 8 | **283** | 2264 | 33-37 | Climbing |  |
| `MelvorBase:Climb7` | Climb 7 | `Climb7AdvancedPath` | ClimbTraining | 90 | 971/1001 | 8 | **283** | 2264 | 31-38 | Climbing, Evading, Jumping |  |
| `MelvorBase:MidnightEscape` | Midnight Escape | `MidnightEscapeAdvancedPath` | NightSprints | 90 | 1482/0 | 15 | **283** | 4245 | 41-41 | Balancing, Climbing, Evading, Jumping, Rappelling |  |
| `MelvorBase:Jump6` | Jump 6 | `Jump6SimplePath` | JumpTraining | 92 | 783/1094 | 8 | **290** | 2320 | 32-38 | Jumping |  |
| `MelvorBase:Jump6` | Jump 6 | `Jump6AdvancedPath` | JumpTraining | 92 | 829/1094 | 8 | **290** | 2320 | 31-39 | Balancing, Climbing, Jumping |  |
| `MelvorBase:Evade5` | Evade 5 | `Evade5SimplePath` | EvadeTraining | 93 | 932/1033 | 8 | **294** | 2352 | 30-38 | Evading |  |
| `MelvorBase:Evade5` | Evade 5 | `Evade5AdvancedPath` | EvadeTraining | 93 | 1016/1033 | 8 | **294** | 2352 | 31-38 | Evading, Jumping, Rappelling |  |
| `MelvorBase:Balance4` | Balance 4 | `Balance4SimplePath` | BalanceTraining | 94 | 883/934 | 8 | **297** | 2376 | 31-38 | Balancing |  |
| `MelvorBase:Balance4` | Balance 4 | `Balance4AdvancedPath` | BalanceTraining | 94 | 1120/934 | 8 | **297** | 2376 | 31-38 | Balancing, Evading, Jumping |  |
| `MelvorBase:Rappell3` | Rappell 3 | `Rappell3SimplePath` | RappellTraining | 95 | 967/750 | 8 | **297** | 2376 | 30-38 | Rappelling |  |
| `MelvorBase:Rappell3` | Rappell 3 | `Rappell3AdvancedPath` | RappellTraining | 95 | 1106/750 | 8 | **297** | 2376 | 31-39 | Balancing, Evading, Rappelling |  |
