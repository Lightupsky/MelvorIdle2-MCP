# Hunting（狩猎）

> 实体 ID：`MelvorBase:Hunting` | 组件：`Action` | 猎物：44 | 狩猎地：12 | 陷阱：29 | 物种变体：71
> 操控提示：选择/切换陷阱请用 `hunting_select_trap`（或在 `start_action` 中传 `trap` / `trapless` / `use_bait` / `auto_swap`）；查询可用陷阱与当前选择请用 `list_available_actions('Hunting')`。

## 狩猎区域（Hunting Locations）

| ID | 名称 | 勘察间隔(s) | 勘察经验 | 洞察率 | 需求 |
|---|---|---|---|---|---|
| `MelvorBase:QuestSaltInTheWind` | Quest - Sand in the Wind | 10.0 | 0 | 0% |  |
| `MelvorBase:Quests` | Quests | 4.0 | 0 | 0% |  |
| `MelvorBase:Bushlands` | Bushlands | 4.0 | 2 | 0.5% |  |
| `MelvorBase:Woodlands` | Woodlands | 4.0 | 1 | 0.5% |  |
| `MelvorBase:Swamps` | Swamps | 4.0 | 2 | 0.5% |  |
| `MelvorBase:Thicket` | Thicket | 4.0 | 3 | 0.5% |  |
| `MelvorBase:Steppes` | Steppes | 4.0 | 4 | 0.5% |  |
| `MelvorBase:Plains` | Plains | 4.0 | 5 | 0.5% |  |
| `MelvorBase:Mire` | Mire | 4.0 | 6 | 0.5% |  |
| `MelvorBase:Highlands` | Highlands | 4.0 | 7 | 0.5% |  |
| `MelvorBase:ToragGrounds` | Torag Grounds | 4.0 | 9 | 0.5% | 完成敏捷赛道 ToragGroundsTrail 50 次 |
| `MelvorBase:MoonlitHills` | Moonlit Hills | 4.0 | 8 | 0.5% | Hunting Lv.83, 占星观测 CeedyrObservation6 1 次 |

## 猎物（Hunting Animals）

| ID | 名称 | 区域 | 等级 | 经验 | 工具 / 陷阱 / 诱饵 | 追踪/捕陷阱率 | 无陷阱 | 产物 |
|---|---|---|---|---|---|---|---|---|
| `MelvorBase:WildChicken` | Wild Chicken | Bushlands | 1 | 80 | TrackingStick / Snare / Seed Bait | 50% / 40% | ✓ | 9× Raw Chicken, 15× Feathers, Bone |
| `MelvorBase:WildCow` | Wild Cow | Bushlands | 5 | 108 | TrackingStick / Snare / Seed Bait | 50% / 40% | ✓ | 6× Cowhide, 13× Raw Beef, Bone |
| `MelvorBase:GreentailBird` | Greentail Bird | Bushlands | 10 | 118 | Binoculars / SmallBirdCatcher / Seed Bait | 50% / 40% |  | 16× Feathers, Penril Herb Seed (20%), Sourweed Herb Seed (20%) |
| `MelvorBase:BushlandRabbit` | Bushland Rabbit | Bushlands | 15 | 194 | TrackingStick / Snare / Veggie Bait | 50% / 40% | ✓ | 5× Rabbit Fur, 2× Rabbit Meat, 2× Rabbit Foot (25%), Bone |
| `MelvorBase:GreenButterfly` | Green Butterfly | Woodlands | 20 | 175 | / ButterflyKit / Honey Bark Bait | 50% / 40% | ✓ | Green Butterfly in a Jar |
| `MelvorBase:ThornbackLizard` | Thornback Lizard | Woodlands | 23 | 231 | TrackingStick / Net / Veggie Bait | 50% / 40% | ✓ | 10× Thornback Lizard Spike, 2× Bone |
| `MelvorBase:BluetailBird` | Bluetail Bird | Woodlands | 25 | 211 | Binoculars / SmallBirdCatcher / Seed Bait | 50% / 40% |  | 23× Feathers, Mantalyme Herb Seed (20%) |
| `MelvorBase:ScampToad` | Scamp Toad | Swamps | 27 | 162 | TrackingStick / Net / Basic Bait | 50% / 40% | ✓ | 3× Scamp Toadskin |
| `MelvorBase:WildBoar` | Wild Boar | Woodlands | 33 | 395 | AnimalWhistle / Snare / Veggie Bait | 50% / 40% | ✓ | 5× Raw Meat, 2× Bone |
| `MelvorBase:PrisonerWagon` | Prisoner Wagon | QuestSaltInTheWind | 35 | 500 | Binoculars / Snare / | 50% / 40% | ✓ | Normal Log |
| `MelvorBase:SwampSnake` | Swamp Snake | Swamps | 36 | 333 | TrackingStick / Net / Basic Bait | 50% / 40% | ✓ | 5× Swamp Snakeskin, 12× Snake Fang (50%) |
| `MelvorBase:YellowtailBird` | Yellowtail Bird | Swamps | 40 | 445 | Binoculars / SmallBirdCatcher / Seed Bait | 50% / 40% |  | 45× Feathers, Nomel Herb Seed (20%) |
| `MelvorBase:SteppesRabbit` | Steppes Rabbit | Steppes | 42 | 453 | TrackingStick / Snare / Veggie Bait | 50% / 40% | ✓ | 4× Rabbit Fur, 2× Rabbit Meat, 2× Rabbit Foot (50%), Bone |
| `MelvorBase:StonehopperWhelp` | Stonehopper Whelp | Quests | 42 | 500 | TrackingStick / WeightedRockNet / | 50% / 40% |  | Normal Log |
| `MelvorBase:GreenToad` | Green Toad | Swamps | 45 | 605 | TrackingStick / Net / Basic Bait | 50% / 40% | ✓ | 10× Green Toadskin |
| `MelvorBase:ToxicButterfly` | Toxic Butterfly | Quests | 45 | 500 | / ButterflyKit / | 50% / 40% |  | Toxic Butterfly in a Jar |
| `MelvorBase:GiantSpider` | Giant Spider | Thicket | 46 | 295 | TrackingStick / PitfallTrap / Meat Bait | 50% / 40% |  | 6× Spider Silk, 19× Broodling Egg (30%) |
| `MelvorBase:WildElk` | Wild Elk | Steppes | 47 | 438 | AnimalWhistle / Snare / Veggie Bait | 50% / 40% | ✓ | 9× Elk Antler, 4× Elk Hide, 2× Bone |
| `MelvorBase:WildWolf` | Wild Wolf | Steppes | 51 | 610 | AnimalWhistle / Snare / Meat Bait | 50% / 40% | ✓ | 18× Wolf Fang (50%), 13× Wolf Fur, 3× Bone |
| `MelvorBase:Harpy` | Harpy | Steppes | 53 | 798 | Binoculars / LargeBirdNet / Meat Bait | 50% / 40% |  | 58× Harpy Feather, Big Bone, Sporlyle Herb Seed (20%) |
| `MelvorBase:SkullButterfly` | Skull Butterfly | Thicket | 55 | 661 | / ButterflyKit / Honey Bark Bait | 50% / 40% | ✓ | Skull Butterfly in a Jar |
| `MelvorBase:BlacktailBird` | Blacktail Bird | Thicket | 57 | 694 | Binoculars / SmallBirdCatcher / Seed Bait | 50% / 40% |  | 50× Feathers, Oxilyme Herb Seed (20%) |
| `MelvorBase:BlackFangSpider` | Black Fang Spider | Thicket | 59 | 866 | TrackingStick / PitfallTrap / Meat Bait | 50% / 40% |  | 19× Spider Silk, 21× Black Fang (50%) |
| `MelvorBase:Vulture` | Vulture | Plains | 62 | 681 | Binoculars / LargeBirdNet / Meat Bait | 50% / 40% |  | 38× Vulture Feather, 2× Bone |
| `MelvorBase:StripedHyena` | Striped Hyena | Plains | 65 | 821 | AnimalWhistle / PitfallTrap / Meat Bait | 50% / 40% |  | 8× Striped Hyena Hide, 3× Bone |
| `MelvorBase:GhostlyButterfly` | Ghostly Butterfly | Mire | 67 | 1076 | / ButterflyKit / Honey Bark Bait | 50% / 40% | ✓ | Ghostly Butterfly in a Jar |
| `MelvorBase:Wildebeast` | Wildebeast | Plains | 71 | 938 | TrackingStick / PitfallTrap / Meat Bait | 50% / 40% |  | 15× Wildebeast Horn, Big Bone |
| `MelvorBase:Phantom` | Phantom | Mire | 73 | 805 | SpiritLantern / SpiritBox / Bonemeal Bait | 50% / 40% |  | 9× Phantom Veil, 2× Magic Dust |
| `MelvorBase:Raptor` | Raptor | Highlands | 75 | 615 | Binoculars / LargeBirdNet / Meat Bait | 50% / 40% |  | 19× Raptor Talon (75%), Larx Herb Seed (20%), 2× Bone |
| `MelvorBase:BloodHawk` | Blood Hawk | Highlands | 78 | 843 | Binoculars / LargeBirdNet / Meat Bait | 50% / 40% |  | 19× Blood Hawk Talon (75%), 27× Blood Hawk Spike (75%), Larx Herb Seed (20%), 2× Bone |
| `MelvorBase:Spirit` | Spirit | Mire | 80 | 975 | SpiritLantern / SpiritBox / Bonemeal Bait | 50% / 40% |  | 9× Spirit Strand, 2× Magic Dust |
| `MelvorBase:WildCaribou` | Wild Caribou | Plains | 80 | 1168 | TrackingStick / Snare / Veggie Bait | 50% / 40% | ✓ | 9× Caribou Hide, 2× Big Bone, 8× Caribou Antler |
| `MelvorBase:GiantEagle` | Giant Eagle | Highlands | 81 | 1244 | Binoculars / LargeBirdNet / Meat Bait | 50% / 40% |  | 60× Giant Eagle Feather, Large Bone |
| `MelvorBase:CrescentButterfly` | Crescent Butterfly | MoonlitHills | 83 | 1175 | / ButterflyKit / Honey Bark Bait | 50% / 40% | ✓ | Crescent Butterfly in a Jar |
| `MelvorBase:ScabjawBeast` | Scabjaw Beast | Plains | 83 | 1502 | TrackingStick / PitfallTrap / Meat Bait | 50% / 40% |  | 15× Scabjaw Beast Horn, Large Bone |
| `MelvorBase:Spectre` | Spectre | Mire | 85 | 1359 | SpiritLantern / SpiritBox / Bonemeal Bait | 50% / 40% |  | 8× Spectre Ectoplasm, 2× Magic Dust |
| `MelvorBase:NightRaven` | Night Raven | MoonlitHills | 86 | 1013 | Binoculars / SmallBirdCatcher / Seed Bait | 50% / 40% |  | 2× Nightreed Seed (50%), Barrentoe Herb Seed (50%) |
| `MelvorBase:Griffin` | Griffin | Highlands | 87 | 1749 | Binoculars / LargeBirdNet / Meat Bait | 50% / 40% |  | 65× Griffin Feather, 33× Griffin Talon (75%), 2× Raw Griffin Steak, 2× Large Bone |
| `MelvorBase:BelraTorag` | Belra Torag | ToragGrounds | 90 | 990 | TrackingStick / ToragTrap / Sparkling Bait | 50% / 40% |  | 8× Torag Hide, Belra Crystal (0.3%), 2× Large Bone, Barrentoe Herb Seed (20%) |
| `MelvorBase:GarTorag` | Gar Torag | ToragGrounds | 92 | 1262 | TrackingStick / ToragTrap / Sparkling Bait | 50% / 40% |  | 10× Torag Hide, Gar Torag Core (0.1%), 2× Large Bone, Barrentoe Herb Seed (20%) |
| `MelvorBase:MoonscaleGecko` | Moonscale Gecko | MoonlitHills | 92 | 958 | TrackingStick / Net / Veggie Bait | 50% / 40% |  | 10× Moonscale |
| `MelvorBase:FinTorag` | Fin Torag | ToragGrounds | 94 | 1272 | TrackingStick / ToragTrap / Sparkling Bait | 50% / 40% |  | 10× Torag Hide, Fin Torag Core (0.1%), 2× Large Bone, Barrentoe Herb Seed (20%) |
| `MelvorBase:ShadowFox` | Shadow Fox | MoonlitHills | 96 | 1456 | AnimalWhistle / Snare / Meat Bait | 50% / 40% |  | 8× Shadow Fox Fur, 2× Bone |
| `MelvorBase:CulTorag` | Cul Torag | ToragGrounds | 97 | 1351 | TrackingStick / ToragTrap / Sparkling Bait | 50% / 40% |  | 10× Torag Hide, Cul Torag Core (0.1%), 2× Large Bone, Barrentoe Herb Seed (20%) |

## 陷阱（Hunting Traps）

| 陷阱物品 ID | 名称 | 陷阱类型 (TrapType) | 成功加成 | 失败保底加成 |
|---|---|---|---|---|
| `MelvorBase:BasicSnare` | Basic Snare | `Snare` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedSnare` | Reinforced Snare | `Snare` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedSnare` | Fortified Snare | `Snare` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicSmallBirdCatcher` | Basic Small Bird Catcher | `SmallBirdCatcher` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedSmallBirdCatcher` | Reinforced Small Bird Catcher | `SmallBirdCatcher` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedSmallBirdCatcher` | Fortified Small Bird Catcher | `SmallBirdCatcher` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicNet` | Basic Net | `Net` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedNet` | Reinforced Net | `Net` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedNet` | Fortified Net | `Net` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicLargeBirdNet` | Basic Large Bird Net | `LargeBirdNet` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedLargeBirdNet` | Reinforced Large Bird Net | `LargeBirdNet` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedLargeBirdNet` | Fortified Large Bird Net | `LargeBirdNet` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicPitfallTrap` | Basic Pitfall Trap | `PitfallTrap` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedPitfallTrap` | Reinforced Pitfall Trap | `PitfallTrap` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedPitfallTrap` | Fortified Pitfall Trap | `PitfallTrap` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicButterflyKit` | Basic Butterfly Kit | `ButterflyKit` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedButterflyKit` | Reinforced Butterfly Kit | `ButterflyKit` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedButterflyKit` | Fortified Butterfly Kit | `ButterflyKit` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicSpiritBox` | Basic Spirit Box | `SpiritBox` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedSpiritBox` | Reinforced Spirit Box | `SpiritBox` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedSpiritBox` | Fortified Spirit Box | `SpiritBox` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:ToragTrap` | Torag Trap | `ToragTrap` |  |  |
| `MelvorBase:BasicToragTrap` | Basic Torag Trap | `ToragTrap` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedToragTrap` | Reinforced Torag Trap | `ToragTrap` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedToragTrap` | Fortified Torag Trap | `ToragTrap` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:IronsteelPitfallTrap` | Ironsteel Pitfall Trap | `PitfallTrap` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +7.0% | Hunting.FlatTrappingSuccessChance +3.0% |
| `MelvorBase:DragonruneSnare` | Dragonrune Snare | `Snare` | Hunting.PreservationChance +42.0%, Hunting.FlatTrappingSuccessChance +13.0% | Hunting.FlatTrappingSuccessChance +8.0% |
| `MelvorBase:BlackSpiritBox` | Black Spirit Box | `SpiritBox` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +8.0%, Hunting.DoublingChance +6.0% | Hunting.FlatTrappingSuccessChance +3.0%, Hunting.DoublingChance -1.0% |
| `MelvorBase:WeightedRockNet` | Weighted Rock Net | `WeightedRockNet` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |

## 稀有/特殊物种与收集品（Hunting Species）

| ID | 名称 | 额外掉落 / 收集品 | 需求 |
|---|---|---|---|
| `MelvorBase:GoldenChicken` | Golden Chicken | Golden Egg (c) (20%) |  |
| `MelvorBase:FrostfeatherChicken` | Frostfeather Chicken |  |  |
| `MelvorBase:AshcrestChicken` | Ashcrest Chicken |  |  |
| `MelvorBase:ChoccyCow` | Choccy Cow | Choccy Milk (c) (20%) |  |
| `MelvorBase:BloodhornCow` | Bloodhorn Cow |  |  |
| `MelvorBase:StormbackCow` | Stormback Cow |  |  |
| `MelvorBase:EmeraldwingGreentail` | Emeraldwing Greentail | Emerald Greentail Feather (c) (20%) |  |
| `MelvorBase:JadeflareGreentail` | Jadeflare Greentail |  |  |
| `MelvorBase:BramblebackRabbit` | Brambleback Rabbit |  |  |
| `MelvorBase:GreatBurrower` | Great Burrower |  |  |
| `MelvorBase:ObsidianThornback` | Obsidian Thornback | Obsidian Lizard Spike (c) (20%) |  |
| `MelvorBase:EmeraldButterfly` | Emerald Butterfly | Emerald Butterfly Wing (c) (20%) |  |
| `MelvorBase:SapphirewingBluetail` | Sapphirewing Bluetail | Sapphire Bluetail Feather (c) (20%) |  |
| `MelvorBase:StormtailBluetail` | Stormtail Bluetail |  |  |
| `MelvorBase:FrosttailBluetail` | Frosttail Bluetail |  |  |
| `MelvorBase:IrontuskBoar` | Irontusk Boar | Iron Boar Tusk (c) (20%) |  |
| `MelvorBase:Blinktoad` | Blinktoad |  |  |
| `MelvorBase:VenomScamp` | Venom Scamp |  |  |
| `MelvorBase:VenomveilSnake` | Venomveil Snake |  |  |
| `MelvorBase:TopazwingYellowtail` | Topazwing Yellowtail | Topaz Yellowtail Feather (c) (20%) |  |
| `MelvorBase:Dreamtail` | Dreamtail | Dreamleaf | QuestStep:Unfortunate Teller#0, QuestStep:Unfortunate Teller#1 |
| `MelvorBase:GlowbellyToad` | Glowbelly Toad |  |  |
| `MelvorBase:GravewingMonarch` | Gravewing Monarch |  |  |
| `MelvorBase:EmberfangSpider` | Emberfang Spider | Emberfang (c) (20%) |  |
| `MelvorBase:BoneweaverSpider` | Boneweaver Spider |  |  |
| `MelvorBase:OnyxBlacktailBird` | Onyx Blacktail Bird | Onyx Blacktail Feather (c) (20%) |  |
| `MelvorBase:VoidtailBird` | Voidtail Bird |  |  |
| `MelvorBase:AbyssalFangSpider` | Abyssal Fang Spider | Abyssal Spider Fang (c) (20%) |  |
| `MelvorBase:BloodFangSpider` | Blood Fang Spider |  |  |
| `MelvorBase:StarhornElk` | Starhorn Elk | Starhorn Antler (c) (20%) |  |
| `MelvorBase:TameElk` | Tame Elk |  |  |
| `MelvorBase:FrostmaneElk` | Frostmane Elk |  |  |
| `MelvorBase:DustcloakRabbit` | Dustcloak Rabbit |  |  |
| `MelvorBase:SteppeAlpha` | Steppe Alpha | Steppe Alpha Trophy (c) (20%) |  |
| `MelvorBase:DireAlphaWolf` | Dire Alpha Wolf | Dire Alpha Wolf Trophy (c) (20%) |  |
| `MelvorBase:NightfangWolf` | Nightfang Wolf |  |  |
| `MelvorBase:AshfurWolf` | Ashfur Wolf |  |  |
| `MelvorBase:CrimsonHarpy` | Crimson Harpy |  |  |
| `MelvorBase:StormtalonHarpy` | Stormtalon Harpy |  |  |
| `MelvorBase:AshfeatherVulture` | Ashfeather Vulture | Ashfeather (c) (20%) |  |
| `MelvorBase:PlaguewingVulture` | Plaguewing Vulture |  |  |
| `MelvorBase:SandstalkerHyena` | Sandstalker Hyena |  |  |
| `MelvorBase:NightstripeAlpha` | Nightstripe Alpha | Nightstripe Alpha Trophy (c) (20%) |  |
| `MelvorBase:IronjawBeast` | Ironjaw Beast | Ironjaw Beast Horn (c) (20%) |  |
| `MelvorBase:StormhornWildebeast` | Stormhorn Wildebeast |  |  |
| `MelvorBase:BloodmaneBeast` | Bloodmane Beast | Crimson Beast Horn (c) (20%) |  |
| `MelvorBase:GraveglowButterfly` | Graveglow Butterfly | Graveglow Wing (c) (20%) |  |
| `MelvorBase:CrimsonPhantom` | Crimson Phantom |  |  |
| `MelvorBase:AirSpirit` | Air Spirit | Air Strand (c) (20%) |  |
| `MelvorBase:WaterSpirit` | Water Spirit | Water Strand (c) (20%) |  |
| `MelvorBase:EarthSpirit` | Earth Spirit | Earth Strand (c) (20%) |  |
| `MelvorBase:FireSpirit` | Fire Spirit | Spirit Strand (c) (20%) |  |
| `MelvorBase:Graveshade` | Graveshade |  |  |
| `MelvorBase:PrimevalRaptor` | Primeval Raptor | Primeval Raptor Trophy (c) (20%) |  |
| `MelvorBase:BloodclawRaptor` | Bloodclaw Raptor |  |  |
| `MelvorBase:AshwingBloodHawk` | Ashwing Blood Hawk | Ashwing Hawk Feather (c) (20%) |  |
| `MelvorBase:NightscarHawk` | Nightscar Hawk |  |  |
| `MelvorBase:SkySovereignEagle` | Sky Sovereign Eagle |  |  |
| `MelvorBase:SunpiercerEagle` | Sunpiercer Eagle |  |  |
| `MelvorBase:AncientGriffin` | Ancient Griffin | Ancient Griffin Trophy (c) (20%) |  |
| `MelvorBase:GoldmaneGriffin` | Goldmane Griffin |  |  |
| `MelvorBase:AlphaGarTorag` | Alpha Gar Torag | Alpha Gar Torag Trophy (c) (20%) |  |
| `MelvorBase:AlphaFinTorag` | Alpha Fin Torag | Alpha Fin Torag Trophy (c) (20%) |  |
| `MelvorBase:AlphaCulTorgag` | Alpha Cul Torag | Alpha Cul Torag Trophy (c) (20%) |  |
| `MelvorBase:AlphaBelraTorag` | Alpha Belra Torag | Alpha Belra Torag Trophy (c) (20%) |  |
| `MelvorBase:FrostcrownCaribou` | Frostcrown Caribou | Frostcrown Antler (c) (20%) |  |
| `MelvorBase:TameCaribou` | Tame Caribou |  |  |
| `MelvorBase:MoonglowCrescentButterfly` | Moonglow Crescent Butterfly | Glowing Crescent Butterfly in a Jar (c) (20%) |  |
| `MelvorBase:WhiteRaven` | White Raven | White Raven Feather (c) (20%) |  |
| `MelvorBase:SilverscaleGecko` | Silverscale Gecko | Silverscale (c) (20%) |  |
| `MelvorBase:TwilightFox` | Twilight Fox | Twilight Fox Tail (c) (20%) |  |
