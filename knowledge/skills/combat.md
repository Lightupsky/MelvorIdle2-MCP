# Combat / Magic / Prayer / Slayer（战斗体系）

> 实体 ID：`MelvorBase:Combat` | 区域：64 | 地下城：14 | 敌人：192 | 法术：48 | 附魔：32 | 祷告：41 | 被动：51 | 屠魔大师：10

## 战斗三角与元素克制（Combat Triangle & Elemental Bonuses）

| 关系 | 类型 | 加成 |
|---|---|---|
| Melee vs. Ranged | Triangle | Combat.MaxHitCombatTriangle +0.1, Combat.ResistanceCombatTriangle +0.15 |
| Ranged vs. Melee | Triangle | Combat.MaxHitCombatTriangle -0.1, Combat.ResistanceCombatTriangle -0.15 |
| Ranged vs. Magic | Triangle | Combat.MaxHitCombatTriangle +0.1, Combat.ResistanceCombatTriangle +0.15 |
| Magic vs. Ranged | Triangle | Combat.MaxHitCombatTriangle -0.1, Combat.ResistanceCombatTriangle -0.15 |
| Magic vs. Melee | Triangle | Combat.MaxHitCombatTriangle +0.1, Combat.ResistanceCombatTriangle +0.15 |
| Melee vs. Magic | Triangle | Combat.MaxHitCombatTriangle -0.1, Combat.ResistanceCombatTriangle -0.15 |
| Air vs Earth | Element | Combat.PercentMaxHit +15.0% |
| Air vs Fire | Element | Combat.PercentMaxHit -15.0% |
| Water vs Fire | Element | Combat.PercentMaxHit +15.0% |
| Water vs Earth | Element | Combat.PercentMaxHit -15.0% |
| Earth vs Water | Element | Combat.PercentMaxHit +15.0% |
| Earth vs Air | Element | Combat.PercentMaxHit -15.0% |
| Fire vs Air | Element | Combat.PercentMaxHit +15.0% |
| Fire vs Water | Element | Combat.PercentMaxHit -15.0% |

## 战斗区域（Combat Areas）

| ID | 名称 | 分类 | 难度 | 黑暗度 | 敌人列表 | 解锁要求 |
|---|---|---|---|---|---|---|
| `MelvorBase:GolbinForest` | Golbin Forest | CombatAreas | Easy |  | Golbin (`Golbin`), Golbin Scout (`GolbinScout`), Mind Golbin (`MindGolbin`), Golbin Ambusher (`GolbinAmbusher`), Hobgolbin (`Hobgolbin`) |  |
| `MelvorBase:CorruptedFarmlands` | Corrupted Farmlands | CombatAreas | Easy |  | Evil Plant (`EvilPlant`), Giant Chicken (`GiantChicken`), Magic Cow (`MagicCow`), Scarecrow (`Scarecrow`), Jack O Lantern (`JackOLantern`) |  |
| `MelvorBase:TideclawShores` | Tideclaw Shores | CombatAreas | Easy |  |  |  |
| `MelvorBase:SaltwindBay` | Saltwind Bay | CombatAreas | Easy |  |  |  |
| `MelvorBase:GreenMangroves` | Green Mangroves | CombatAreas | Intermediate |  | Mangrove Strider (`MangroveStrider`), Bug Swarm (`BugSwarm`), Creeper Vines (`CreeperVines`), Mangrove Caterpillar (`MangroveCaterpillar`), Mangrove Mantis (`MangroveMantis`) |  |
| `MelvorBase:MistyWetlands` | Misty Wetlands | CombatAreas | Easy |  |  |  |
| `MelvorBase:MistyThicket` | Misty Thicket | CombatAreas | Intermediate |  | Treant (`Treant`), Will o' Wisp (`WillOWisp`), Oak Treant (`OakTreant`), Spirit Stag (`SpiritStag`), Willow Treant (`WillowTreant`) | Woodcutting Lv.35 |
| `MelvorBase:HauntedGraveyard` | Haunted Graveyard | CombatAreas | Easy |  |  |  |
| `MelvorBase:ForsakenHollow` | Forsaken Hollow (D) | CombatAreas | Easy |  |  |  |
| `MelvorBase:ToweringDivide` | Towering Divide | CombatAreas | Advanced |  | Wolf (`Wolf`), Harpy (`Harpy`), Dire Wolf (`DireWolf`), Stone Elemental (`StoneElemental`), Savage Dire Wolf (`SavageDireWolf`) |  |
| `MelvorBase:ValleyOfWhispers` | Valley of Whispers | CombatAreas | Easy |  |  |  |
| `MelvorBase:AridDrylands` | Arid Drylands | CombatAreas | Easy |  |  |  |
| `MelvorBase:WellspringCavern` | Wellspring Cavern (D) | CombatAreas | Easy |  |  |  |
| `MelvorBase:ToweringCliffs` | Towering Cliffs | CombatAreas | Easy |  |  |  |
| `MelvorBase:RockyCanyon` | Rocky Canyon | CombatAreas | Easy |  |  |  |
| `MelvorBase:DrearyBarrens` | Dreary Barrens | DarkAreas | Elite | 76 | Vampire (`Vampire`), Nightwing (`Nightwing`), Dark Wizard (`DarkWizard`), Dreadspine (`Dreadspine`), Elder Vampire (`ElderVampire`) | Shop:Silver Slayer Permit |
| `MelvorBase:DarkCoast` | Dark Coast (D) | CombatAreas | Easy |  |  |  |
| `MelvorBase:ShipwreckExpanse` | Shipwreck Expanse | CombatAreas | Easy |  |  |  |
| `MelvorBase:ShipwreckIsles` | Shipwreck Isles | CombatAreas | Elite |  | Drowned Crewman (`DrownedCrewman`), Drowned Rifleman (`DrownedRifleman`), Drowned Possessor (`DrownedPossessor`), Drowned Quartermaster (`DrownedQuartermaster`), Drowned Pirate Captain (`DrownedPirateCaptain`) | 通关 5× BloodSanctum |
| `MelvorBase:SwellingTempest` | Swelling Tempest | CombatAreas | Easy |  |  |  |
| `MelvorBase:FrozenLands` | Frozen Lands | CombatAreas | Easy |  |  |  |
| `MelvorBase:SlimeForest` | Slime Forest | SlayerZones | Easy |  | Green Slime (`GreenSlime`), Red Slime (`RedSlime`), Blue Slime (`BlueSlime`), Black Slime (`BlackSlime`), Rainbow Slime (`RainbowSlime`) |  |
| `MelvorBase:LizardVale` | Lizard Vale | SlayerZones | Easy |  |  |  |
| `MelvorBase:KelpGardens` | Kelp Gardens | SlayerZones | Easy |  |  |  |
| `MelvorBase:StingingNest` | Stinging Nest | SlayerZones | Intermediate |  | Bee (`Bee`), Giant Bee (`GiantBee`), Giant Hornet (`GiantHornet`), Angry Wasp (`AngryWasp`), Royal Bee (`RoyalBee`) | Slayer Lv.15 |
| `MelvorBase:ToxicBog` | Toxic Bog | SlayerZones | Intermediate |  | Bog Bloomer (`BogBloomer`), Carrion Crow (`CarrionCrow`), Toxic Razorfish (`ToxicRazorfish`), Toxic Moth (`ToxicMoth`), Plaguewing (`Plaguewing`) | Slayer Lv.25, Shop:Copper Slayer Permit |
| `MelvorBase:GreenMistSwamp` | Green Mist Swamp | SlayerZones | Easy |  |  |  |
| `MelvorBase:Murkwoods` | Murkwoods | DarkAreas | Intermediate | 36 | Murkwood Spider (`MurkwoodSpider`), Murkwood Trapper (`MurkwoodTrapper`), Murkwood Spinner (`MurkwoodSpinner`), Murkwood Broodlings (`MurkwoodBroodlings`), Murkwood Weaver (`MurkwoodWeaver`) | Shop:Copper Slayer Permit |
| `MelvorBase:Mausoleum` | Mausoleum | DarkAreas | Advanced | 54 | Stone Gargoyle (`StoneGargoyle`), Phantasm Orb (`PhantasmOrb`), Phantasm Knight (`PhantasmKnight`), Phantasm Wraith (`PhantasmWraith`), Phantasm Guardian (`PhantasmGuardian`) | Shop:Copper Slayer Permit |
| `MelvorBase:DragonsPass` | Dragon's Pass | SlayerZones | Advanced |  | Drake (`Drake`), Wyvern (`Wyvern`), Green Dragon (`GreenDragon`), Blue Dragon (`BlueDragon`), Red Dragon (`RedDragon`) | Slayer Lv.40, Shop:Copper Slayer Permit |
| `MelvorBase:CavernOfExperiments` | Cavern of Experiments (D) | SlayerZones | Easy |  |  |  |
| `MelvorBase:BlackstoneBasin` | Blackstone Basin | SlayerZones | Advanced |  | Gas Ball (`GasBall`), Blackstone Roller (`BlackstoneRoller`), Spiky Slug (`SpikySlug`), Blackstone Shooter (`BlackstoneShooter`), Blackstone Golem (`BlackstoneGolem`) | Slayer Lv.50, Shop:Copper Slayer Permit |
| `MelvorBase:DesertPlains` | Desert Plains | SlayerZones | Advanced |  | Sand Scorpion (`SandScorpion`), Sand Nomad (`SandNomad`), Sand Nomad Trapper (`SandNomadTrapper`), Sand Nomad Warrior (`SandNomadWarrior`), Sand Nomad Mage (`SandNomadMage`) | Slayer Lv.60, Shop:Silver Slayer Permit |
| `MelvorBase:SeaOfSand` | Sea of Sand | SlayerZones | Advanced |  | Sand Spitter (`SandSpitter`), Sand Mummy (`SandMummy`), Sand Drake (`SandDrake`), Sand Sentinel (`SandSentinel`), Baby Wurm (`BabyWurm`) | Slayer Lv.65, Agility Lv.65, 敏捷技巧 Balancing Lv.25, Shop:Silver Slayer Permit |
| `MelvorBase:GemstonePinnacles` | Gemstone Pinnacles | SlayerZones | Elite |  | Elder Wyvern (`ElderWyvern`), Black Dragon (`BlackDragon`), Sapphire Dragon (`SapphireDragon`), Ruby Dragon (`RubyDragon`), Emerald Dragon (`EmeraldDragon`) | Slayer Lv.85, Agility Lv.85, 敏捷技巧 Rappelling Lv.33, Shop:Silver Slayer Permit |
| `MelvorBase:WindyPlains` | Windy Plains | SlayerZones | Elite |  | Wind Drifter (`WindDrifter`), Wind Elemental (`WindElemental`), Zephyr (`Zephyr`), Tornadic Elemental (`TornadicElemental`), Wind Ripper Drake (`WindRipperDrake`) | Slayer Lv.75, Shop:Silver Slayer Permit |
| `MelvorBase:Bloodlands` | Bloodlands | SlayerZones | Elite |  | Blood Imp (`BloodImp`), Blood Hound (`BloodHound`), Blood Reaper (`BloodReaper`), Blood Fiend (`BloodFiend`), Blood Summoner (`BloodSummoner`) | Slayer Lv.90, Shop:Gold Slayer Permit |
| `MelvorBase:SubmergedCavern` | Submerged Cavern (D) | CombatAreas | Easy |  |  |  |
| `MelvorBase:SunkenShipwreck` | Sunken Shipwreck | SlayerZones | Easy |  |  |  |
| `MelvorBase:GlowingDepths` | Glowing Depths | CombatAreas | Advanced |  | Glowing Jellyfish (`GlowingJellyfish`), Glowing Lurker (`GlowingLurker`), Glowsquid (`Glowsquid`), Glowing Eel (`GlowingEel`), Hypnotic Glowsquid (`HypnoticGlowsquid`) | Agility Lv.70, 敏捷技巧 Evading Lv.25, Fishing Lv.78 |
| `MelvorBase:DrownedAbyss` | Drowned Abyss | SlayerZones | AwHellNah |  | Drowned One (`DrownedOne`), Drowned Vessel (`DrownedVessel`), Drowned Flayer (`DrownedFlayer`), Krakeling (`Krakeling`), Drowned Overmind (`DrownedOvermind`) | Slayer Lv.95, Shop:Gold Slayer Permit |
| `MelvorBase:StormsPassage` | Storms Passage | SlayerZones | Easy |  |  |  |
| `MelvorBase:CrystallineGlades` | Crystalline Glades | SlayerZones | Easy |  |  |  |
| `MelvorBase:GlacialCaves` | Glacial Caves | SlayerZones | Easy |  |  |  |
| `MelvorBase:FrozenRuins` | Frozen Ruins | SlayerZones | Easy |  |  |  |
| `MelvorBase:DracolithCaverns` | Dracolith Caverns | DarkAreas | AwHellNah | 83 | Dracolith (`Dracolith`), Dracolith Wyrm (`DracolithWyrm`), Dracolith Ravager (`DracolithRavager`), Dracolith Spitfire (`DracolithSpitfire`), Dracolith Tyrant (`DracolithTyrant`) | Agility Lv.95, 敏捷技巧 Climbing Lv.40, Shop:Gold Slayer Permit |
| `MelvorBase:StormValley` | Storm Valley | SlayerZones | Elite |  | Storm Lynx (`StormLynx`), Storm Fang (`StormFang`), Storm Elemental (`StormElemental`), Storm Beast (`StormBeast`), Storm Dragon (`StormDragon`) | Slayer Lv.92, Agility Lv.92, 敏捷技巧 Jumping Lv.40, Shop:Gold Slayer Permit |
| `MelvorBase:KelsarinWastes` | Kelsarin Wastes | SlayerZones | Elite |  | Kelsarin Wastelander (`KelsarinWastelander`), Kelsarin Skirmisher (`KelsarinSkirmisher`), Kelsarin Mauler (`KelsarinMauler`), Kelsarin Archer (`KelsarinArcher`), Kelsarin Warmage (`KelsarinWarmage`) | Slayer Lv.94, Agility Lv.94, 敏捷技巧 Balancing Lv.40, Shop:Gold Slayer Permit |
| `MelvorBase:CrescentLake` | Crescent Lake | CombatAreas | Intermediate |  | Spitterfish (`Spitterfish`), Sailfish (`Sailfish`), Nightfang Fish (`NightfangFish`), Culfish (`Culfish`), Blighted Torfish (`BlightedTorfish`) | Astrology Lv.45, 占星观测 IridanObservation1 1 次 |
| `MelvorBase:MoonscarredCrater` | Moonscarred Crater | SlayerZones | Advanced |  | Starblighted Mage (`StarblightedMage`), Starblighted Warrior (`StarblightedWarrior`), Starblighted Marksman (`StarblightMarksman`), Moongazer (`Moongazer`), Scar Golem (`ScarGolem`) | Slayer Lv.80, Shop:Silver Slayer Permit, 占星观测 ValeObservation1 1 次 |
| `MelvorBase:QuestPointyPreparation` | Act 1 - Pointy Preparation | Quests | Easy |  | Archery Target (`ArcheryTarget`) | QuestStep:Pointy Preparation#1 |
| `MelvorBase:QuestTreeTrimming` | Act 1 - Tree Trimming | Quests | Easy |  | Tainted Treant (`TaintedTreant`) |  |
| `MelvorBase:QuestInTheThickofIt` | Act 1 - In the Thick of It | Quests | Easy |  | Ringleader (`Ringleader`) | QuestStep:In the Thick of It#2 |
| `MelvorBase:QuestBoarishBonfire` | Act 1 - Boarish Bonfire | Quests | Easy |  | Enraged Boar (`EnragedBoar`) | QuestStep:Boarish Bonfire#2 |
| `MelvorBase:QuestRockyRumble` | Act 1 - Rocky Rumble | Quests | Easy |  | Grumpy Golem (`GrumpyGolem`) | QuestStep:Rocky Rumble#1 |
| `MelvorBase:QuestPathToMelvor` | Path to Melvor | Quests | Easy |  | Dancing Cactus (`DancingCactus`) | ToolbeltItemEquipped({'Item': 'WarpedCactiWater', 'Quantity': 1}) |
| `MelvorBase:QuestSiltedOasis` | Act 2 - The Path to Melvor | Quests | Intermediate |  | Silkback Scarab (`SilkbackScarab`), Siltspinner (`Siltspinner`) | QuestStep:The Path to Melvor#0, QuestStep:The Path to Melvor#1, QuestStep:The Path to Melvor#4 |
| `MelvorBase:SiltedOasis` | Silted Oasis | CombatAreas | Intermediate |  | Silkback Scarab (`SilkbackScarab`), Siltspinner (`Siltspinner`), Silt Scuttler (`SiltScuttler`), Silt Mosquito (`SiltMosquito`), Silt Mass (`SiltMass`) | Quest:The Path to Melvor(MQ10) |
| `MelvorBase:QuestSeaCliffside` | Act 2 - The Big City | Quests | Intermediate |  | Sea Griffin (`SeaGriffin`) | QuestStep:The Big City#0, QuestStep:The Big City#1 |
| `MelvorBase:SeaCliffside` | Sea Cliffside | CombatAreas | Intermediate |  | Sea Griffin (`SeaGriffin`), Sea Pelican (`SeaPelican`), SeaGullwing (`SeaGullwing`), Sea Pegasus (`SeaPegasus`), Sea Drake (`SeaDrake`) | Quest:The Big City(MQ11) |
| `MelvorBase:MQ13` | Act 2 - Unfortunate Teller | Quests | Easy |  | Soulsmith Novice (`SoulsmithNovice`), Soulsmith Whelp (`SoulsmithWhelp`) | QuestStep:Unfortunate Teller#1 |
| `MelvorBase:MQ14` | Act 2 - Starlit Sky | Quests | Easy |  | Soulsmith Novice (`SoulsmithNovice`), Soulsmith Whelp (`SoulsmithWhelp`) | QuestStep:Starlit Sky#1 |
| `MelvorBase:QuestColdPlunge` | Act 2 - Cold Plunge | Quests | Easy |  | Ice Yeti (`IceYeti`) | QuestStep:Cold Plunge#1 |
| `MelvorBase:MQ17` | Act 2 - The Sunken Tower | Quests | Easy |  | Melee Amalgamation (`MeleeAmalgamation`), Ranged Amalgamation (`RangedAmalgamation`), Magic Amalgamation (`MagicAmalgamation`), Talm (`Talm`) | QuestStep:The Sunken Tower#1, QuestStep:The Sunken Tower#2, QuestStep:The Sunken Tower#3, QuestStep:The Sunken Tower#4 |

## 地下城（Dungeons）

| ID | 名称 | 难度 | 黑暗度 | 解锁要求 | 通关奖励 |
|---|---|---|---|---|---|
| `MelvorBase:HobgolbinCamp` | Hobgolbin Camp | Easy |  | 击杀 15× Hobgolbin | Hobgolbin Chest, 0 Gold Pieces |
| `MelvorBase:HarvestFarm` | Harvest Farm | Intermediate |  | 击杀 20× Jack O Lantern | Harvest Farm Chest, 0 Gold Pieces |
| `MelvorBase:VenomPit` | Venom Pit | Advanced |  | 屠魔大师 Fells 完成任务 ≥ 5 | Venom Chest, 0 Gold Pieces |
| `MelvorBase:MurkwoodLair` | Murkwood Lair | Advanced | 50 | 击杀 40× Murkwood Weaver | Murkwood Chest, 0 Gold Pieces |
| `MelvorBase:BlackstoneGauntlet` | Blackstone Gauntlet | Advanced |  | 击杀 60× Blackstone Golem | Blackstone Chest, 0 Gold Pieces |
| `MelvorBase:BloodSanctum` | Blood Sanctum | Elite |  | 屠魔大师 Mariabelle 完成任务 ≥ 10 | Blood Sanctum Chest, 0 Gold Pieces |
| `MelvorBase:KrakensDomain` | Kraken's Domain | AwHellNah |  | 击杀 200× Drowned Overmind, Fishing Lv.99, 屠魔大师 Zaos 完成任务 ≥ 10 | Kraken Chest, 0 Gold Pieces |
| `MelvorBase:WurmHunt` | Wurm Hunt | Elite |  | Hunting Lv.92, Agility Lv.92, 敏捷技巧 Balancing Lv.36, ToolbeltItemEquipped({'Item': 'WurmLure', 'Quantity': 1}) | 12-20× Sand Wurm Hide, 0 Gold Pieces |
| `MelvorBase:ShiftsandRuins` | Shiftsand Ruins | Elite |  | 击杀 65× Sand Sentinel, Agility Lv.82, 敏捷技巧 Climbing Lv.30 | 0 Gold Pieces |
| `MelvorBase:GlowsquidCaverns` | Glowsquid Caverns | Elite |  | 击杀 80× Hypnotic Glowsquid, Agility Lv.72, 敏捷技巧 Evading Lv.28 | 0 Gold Pieces |
| `MelvorBase:BlackDragonsLair` | Black Dragon's Lair | Elite |  | 击杀 100× Black Dragon, Agility Lv.88, 敏捷技巧 Rappelling Lv.35 | Black Dragon Chest, 0 Gold Pieces |
| `MelvorBase:BlightedScar` | Blighted Scar | Elite |  | 击杀 100× Scar Golem, Astrology Lv.83 | Blighted Scar Chest, 0 Gold Pieces |
| `MelvorBase:StonehopperCave` | Stonehopper Cave | Easy |  | EquipmentItemEquipped({'Item': 'GasMask', 'Quantity': 1}), QuestStep:The Path to Melvor#4 |  |
| `MelvorBase:AbyssalVault` | Abyssal Vault | Easy |  | QuestStep:The Ivory Athenaeum#2 | Sentinel Charm |

## 敌人与掉落表（Enemies，按 HP 等级排序）

| ID | 名称 | 元素/架势 | HP/Atk/Str/Def/Rng/Mag | 攻速(s) | 被动 | 必掉 | 概率掉落表 |
|---|---|---|---|---|---|---|---|
| `MelvorBase:ArcheryTarget` | Archery Target | Neutral / LongRange | 1/1/1/2/1/1 | 6.0 | RangedVulnerable |  |  |
| `MelvorBase:Golbin` | Golbin | Neutral / Stab | 2/2/1/1/1/1 | 2.4 |  | Bone | 100%:[Stone, Shrimp, Stone Helmet, Stone Sword] |
| `MelvorBase:GolbinScout` | Golbin Scout | Neutral / Accurate | 2/1/1/2/3/1 | 2.6 |  | Bone | 50%:[Stone Arrows, Stick, Headless Arrows, Normal Bow] |
| `MelvorBase:MindGolbin` | Mind Golbin | Earth / Offensive | 2/1/1/3/1/4 | 2.8 |  | Bone | 69%:[Air Rune, Mind Rune, Unpowered Orb, Basic Wizard Hat] |
| `MelvorBase:EvilPlant` | Evil Plant | Neutral / LongRange | 4/1/1/5/8/1 | 2.4 |  |  | 100%:[Potato, Potato Seed] |
| `MelvorBase:GolbinAmbusher` | Golbin Ambusher | Neutral / Stab | 4/6/5/5/1/1 | 2.1 |  | Bone | 50%:[Copper Dagger, Iron Dagger, Rope, Silver Topaz Ring] |
| `MelvorBase:GiantChicken` | Giant Chicken | Neutral / Crush | 5/8/9/7/1/1 | 2.9 |  | Big Bone | 100%:[Raw Chicken, Feathers] |
| `MelvorBase:GreenSlime` | Green Slime | Earth / Block | 5/15/14/12/1/1 | 2.2 | Slime | 2-5× Slime | 25%:[Copper Sword, Iron Sword, Iron Boots, Amulet of Melee] |
| `MelvorBase:MagicCow` | Magic Cow | Air / Defensive | 6/1/1/9/1/14 | 2.6 |  | Bone | 100%:[Raw Beef, Cowhide, Magic Cowhide] |
| `MelvorBase:RedSlime` | Red Slime | Fire / LongRange | 6/1/1/14/22/1 | 2.2 | Slime | 2-5× Slime | 25%:[Copper Arrows, Iron Arrows, Oak Bow, Amulet of Ranged] |
| `MelvorBase:BlueSlime` | Blue Slime | Water / Defensive | 7/1/1/16/1/25 | 2.2 | Slime | 2-5× Slime | 25%:[Water Rune, Earth Rune, Water Staff, Amulet of Magic] |
| `MelvorBase:Hobgolbin` | Hobgolbin | Neutral / Crush | 7/12/16/12/1/1 | 3.1 |  | Big Bone | 50%:[Copper Mallet, Beef, Iron Mallet, Iron Boots, Penril Herb Seed] |
| `MelvorBase:Scarecrow` | Scarecrow | Neutral / Slash | 8/18/17/15/1/1 | 2.6 |  |  | 25%:[Potato Seed, Onion Seed, Penril Herb Seed, Sourweed Herb Seed, Farmer's Scythe] |
| `MelvorBase:BlackSlime` | Black Slime | Air / Powerful | 10/1/1/22/35/1 | 2.2 | Slime | 4-8× Slime | 20%:[Topaz Bolts, Iron Crossbow, Steel Crossbow, Hard Leather Cowl] |
| `MelvorBase:MangroveStrider` | Mangrove Strider | Water / Stab | 10/33/29/26/1/1 | 2.0 |  |  | 100%:[Ambervine Leaf, Spikemoss Leaf] |
| `MelvorBase:BugSwarm` | Bug Swarm | Neutral / Accurate | 12/1/1/32/51/1 | 2.2 |  | 5-10× Bug Dust |  |
| `MelvorBase:EnragedBoar` | Enraged Boar | Neutral / Stab | 12/8/6/15/1/1 | 3.0 |  |  |  |
| `MelvorBase:JackOLantern` | Jack O Lantern | Fire / Offensive | 13/1/1/21/1/33 | 2.8 |  |  | 10%:[Lettuce Seed, Mantalyme Herb Seed, Pumpkin Seed, Pumpkin, Pumpkin Head] |
| `MelvorBase:Bee` | Bee | Air / LongRange | 14/1/1/23/36/1 | 1.4 | Stinger |  | 50%:[Honey, Stinger, Flax] |
| `MelvorBase:CreeperVines` | Creeper Vines | Earth / Defensive | 14/1/1/36/1/57 | 2.6 | Ensnare |  | 65%:[Earth Rune, Water Rune, Earth Wizard Boots, Ensnaring Boots] |
| `MelvorBase:RainbowSlime` | Rainbow Slime | Water / Defensive | 14/1/1/28/1/45 | 2.2 | Slime | 6-10× Slime | 25%:[Air Rune, Water Rune, Earth Rune, Fire Rune, Fire Wizard Robe…] |
| `MelvorBase:UndeadFarmer` | Undead Farmer | Neutral / Stab | 15/30/30/16/1/1 | 2.6 |  |  |  |
| `MelvorBase:GhelbaktheHobChief` | Ghelbak, the Hob Chief | Neutral / Crush | 16/18/18/15/1/1 | 3.1 |  |  |  |
| `MelvorBase:BogBloomer` | Bog Bloomer | Air / Defensive | 18/1/1/28/1/45 | 2.8 | Poisonous |  | 100%:[Poisonous Stem, Careful Extractor Gloves] |
| `MelvorBase:GiantBee` | Giant Bee | Air / Accurate | 19/1/1/28/43/1 | 1.6 | Stinger |  | 40%:[Honey, Sunflower Seed, Stinger, Beekeeper Coveralls] |
| `MelvorBase:GasBall` | Gas Ball | Fire / Offensive | 20/1/1/53/1/84 | 2.3 | Explosive |  | 100%:[Adamantite Ore, Blackstone Powder, Burning Embers Gloves] |
| `MelvorBase:GiantHornet` | Giant Hornet | Air / Powerful | 23/1/1/33/51/1 | 1.7 | Stinger |  | 30%:[Stinger, Silver Sapphire Ring, Studded Leather Cowl] |
| `MelvorBase:MangroveCaterpillar` | Mangrove Caterpillar | Air / Block | 23/49/46/40/1/1 | 2.8 |  |  | 25%:[Banana, Apple, Empty Bird Nest, Oak Tree Seed, Willow Tree Seed…] |
| `MelvorBase:CarrionCrow` | Carrion Crow | Neutral / LongRange | 24/1/1/35/56/1 | 2.6 | Poisonous | Bone | 75%:[Feathers, Nomel Herb Seed, Oxilyme Herb Seed] |
| `MelvorBase:AngryStonehopper` | Angry Stonehopper | Neutral / Crush | 25/41/41/35/1/1 | 2.8 | Hopper |  |  |
| `MelvorBase:GrumpyGolem` | Grumpy Golem | Neutral / Crush | 25/26/33/25/1/1 | 3.3 |  |  |  |
| `MelvorBase:MurkwoodSpider` | Murkwood Spider | Air / Stab | 25/43/43/36/1/1 | 2.6 | Spider |  | 50%:[Spider Silk, Adamant Dagger, Oxilyme Herb Seed] |
| `MelvorBase:Spitterfish` | Spitterfish | Water / Accurate | 25/1/1/45/70/1 | 2.3 |  | Bone | 30%:[Nightreed Seed, Nightreed, Raw Trout, Ruby Bolts] |
| `MelvorBase:Treant` | Treant | Earth / Powerful | 25/1/1/36/57/1 | 3.1 | Treant | Blessed Log | 100%:[Normal Log, Stick, Steel Helmet] |
| `MelvorBase:VenomousViper` | Venomous Viper | Neutral / Accurate | 26/1/1/43/65/1 | 2.6 | Poisonous |  |  |
| `MelvorBase:AngryWasp` | Angry Wasp | Air / Stab | 27/44/44/38/1/1 | 1.8 | Stinger |  | 75%:[Stinger, Stinger Arrow, Steel Dagger] |
| `MelvorBase:ToxicSludge` | Toxic Sludge | Water / Defensive | 27/1/1/44/1/65 | 2.8 | Poisonous |  |  |
| `MelvorBase:MangroveMantis` | Mangrove Mantis | Earth / Slash | 28/55/51/44/1/1 | 2.6 | Sharp |  | 20%:[Mithril Scimitar, Adamant Scimitar, Mithril Defender, Adamant Defender, Mantis Defender] |
| `MelvorBase:Sailfish` | Sailfish | Water / Slash | 28/57/56/48/1/1 | 2.3 |  | Bone | 30%:[Nightreed Seed, Nightreed, Feathers, Mithril Scimitar, Raw Salmon] |
| `MelvorBase:SiltMosquito` | Silt Mosquito | Neutral / Accurate | 28/1/1/52/80/1 | 2.2 | SiltBurns |  | 100%:[Bug Dust, Pile of Silt, Resilience Potion P2-A, Adamant Javelin, Silt Javelin] |
| `MelvorBase:MorgistheGraveCorruptor` | Morgis, the Grave Corruptor | Fire / Offensive | 30/1/1/26/1/40 | 2.8 |  |  |  |
| `MelvorBase:PoisonousSerpent` | Poisonous Serpent | Neutral / Accurate | 30/1/1/45/67/1 | 2.6 | Poisonous |  |  |
| `MelvorBase:SilkbackScarab` | Silkback Scarab | Neutral / Block | 30/47/47/40/1/1 | 3.1 | SiltBurns |  | 100%:[Silver Ruby Ring, Silver Ruby Amulet, Uncut Ruby, Pile of Silt, Scarab Charm…] |
| `MelvorBase:ToxicRazorfish` | Toxic Razorfish | Water / Slash | 30/50/48/41/1/1 | 2.4 | Poisonous | Bone | 55%:[Raw Salmon, Raw Trout, Toxic Resin, Toxic Razors Scimitar] |
| `MelvorBase:WillOWisp` | Will o' Wisp | Fire / Defensive | 30/1/1/41/1/65 | 2.6 | BurningBody | Magic Dust | 50%:[Ash, Will o' Wisp Lantern] |
| `MelvorBase:MurkwoodTrapper` | Murkwood Trapper | Air / Stab | 32/50/50/42/1/1 | 2.6 | Spider |  | 65%:[Spider Silk, Steel Boots, Mithril Boots, Spider Silk Boots] |
| `MelvorBase:Siltspinner` | Siltspinner | Neutral / Accurate | 32/1/1/42/66/1 | 2.8 | SiltBurns |  | 100%:[Steel Arrows, Mithril Arrows, Adamant Arrows, Spider Silk, Pile of Silt…] |
| `MelvorBase:NightfangFish` | Nightfang Fish | Water / Stab | 33/61/59/51/1/1 | 2.4 |  | Bone | 30%:[Nightreed Seed, Nightreed, Steel Dagger, Mithril Dagger, Nightfang Dagger] |
| `MelvorBase:RoyalBee` | Royal Bee | Air / Offensive | 33/1/1/43/1/68 | 1.9 | Stinger |  | 100%:[Honey, Marigold Seed, Stinger, Royal Honey, Giant Honeycomb] |
| `MelvorBase:Culfish` | Culfish | Water / Defensive | 35/1/1/54/1/84 | 2.5 |  |  | 30%:[Nightreed Seed, Nightreed, Body Rune, Culfish Shield] |
| `MelvorBase:ToxicMoth` | Toxic Moth | Air / Defensive | 35/1/1/44/1/70 | 2.8 | Poisonous |  | 55%:[Chaos Rune, Death Rune, Toxic Powder Wand] |
| `MelvorBase:OakTreant` | Oak Treant | Earth / Block | 36/54/55/45/1/1 | 3.1 | Treant | Blessed Oak Log | 60%:[Oak Log, Ambervine Leaf, Stick, Treesprout Boots, Oak Tree Seed] |
| `MelvorBase:SeaGriffin` | Sea Griffin | Air / Powerful | 36/1/1/45/70/1 | 2.7 | WindRider | Big Bone | 100%:[Raw Mackerel, Ruby Bolts, Ranged Potion P2-A, Adamant 2H Crossbow, Chainmail Body…] |
| `MelvorBase:Wolf` | Wolf | Neutral / Slash | 36/59/58/49/1/1 | 2.4 | Bleed25 | Bone | 100%:[Wolf Fur, Wolf Fang, Raw Beef, Adamant Scimitar, Bleed Avoidance Ring] |
| `MelvorBase:SpiritStag` | Spirit Stag | Neutral / Stab | 37/59/58/49/1/1 | 2.7 | Spirit | Magic Dust | 40%:[Leather, Adamant Defender, Nomel Herb Seed, Sapphire, Spirit Stag Helmet] |
| `MelvorBase:MurkwoodSpinner` | Murkwood Spinner | Air / LongRange | 38/1/1/47/74/1 | 2.6 | Spider |  | 65%:[Spider Silk, Studded Leather Vambraces, Spider Silk Vambraces] |
| `MelvorBase:SiltScuttler` | Silt Scuttler | Neutral / Block | 38/55/55/47/1/1 | 3.2 | SiltBurns |  | 100%:[Steel Shield, Mithril Shield, Adamant Shield, Pile of Silt, Silt Shell Shield] |
| `MelvorBase:BlightedTorfish` | Blighted Torfish | Water / Block | 39/67/67/56/1/1 | 2.8 | Starblighted | Big Bone | 30%:[Nightreed Seed, Nightreed, Silver Ruby Amulet, Silver Emerald Ring, Torfish Platebody] |
| `MelvorBase:SeaPelican` | Sea Pelican | Neutral / Block | 40/62/62/53/1/1 | 2.9 | WindRider | Big Bone | 100%:[Feathers, Raw Mackerel, Raw Cod, Fishing Potion P2-A, Adamant Sword…] |
| `MelvorBase:Plaguewing` | Plaguewing | Neutral / Accurate | 42/1/1/49/78/1 | 2.4 | Poisonous | Bone | 35%:[Sapphire Bolts, Amulet of Ranged, Infectious 2H Crossbow, Plaguewing Heart, Poison Pod] |
| `MelvorBase:Harpy` | Harpy | Neutral / LongRange | 45/1/1/51/81/1 | 2.2 |  | Big Bone | 50%:[Harpy Feather, Harpy Boots, Adamant Arrows, Chainmail Boots, Elk Leather Chaps…] |
| `MelvorBase:MurkwoodBroodlings` | Murkwood Broodlings | Air / Stab | 46/65/59/52/1/1 | 2.4 | Spider |  | 100%:[Broodling Egg] |
| `MelvorBase:DireWolf` | Dire Wolf | Neutral / Slash | 47/65/64/54/1/1 | 2.4 | Bleed25 | Big Bone | 100%:[Wolf Fur, Wolf Fang, Raw Beef, Adamant 2H Sword, Dire Wolf Cloak] |
| `MelvorBase:SeaGullwing` | SeaGullwing | Neutral / LongRange | 48/1/1/56/87/1 | 2.5 | WindRider | Big Bone | 100%:[Feathers, Maple Bow, Adamant Arrows, Rune Arrows, Raw Cod…] |
| `MelvorBase:WillowTreant` | Willow Treant | Earth / Defensive | 48/1/1/53/1/84 | 3.1 | Treant | Blessed Willow Log | 50%:[Willow Log, Spikemoss Leaf, Stick, Treant Necklace, Map to Ashen Lands…] |
| `MelvorBase:MeleeSentinelMinion` | Sentinel Minion | Neutral / Block | 50/52/52/45/1/1 | 3.0 | Unwavering |  |  |
| `MelvorBase:RangedSentinelMinion` | Sentinel Minion | Neutral / LongRange | 50/1/1/45/70/1 | 3.0 | Unwavering |  |  |
| `MelvorBase:MagicSentinelMinion` | Sentinel Minion | Air / Defensive | 50/1/1/45/1/70 | 3.0 | Unwavering |  |  |
| `MelvorBase:StoneGargoyle` | Stone Gargoyle | Earth / Slash | 50/72/68/60/1/1 | 2.6 | Petrify | Blessed Core | 100%:[Stone, Runite Ore, Silver Bar, Gold Bar, Petrifying Amulet…] |
| `MelvorBase:MurkwoodWeaver` | Murkwood Weaver | Air / Offensive | 51/1/1/55/1/88 | 2.8 | Spider |  | 40%:[Death Rune, Spider Silk, Amulet of Magic, Toxic Weaver Hat, Weaver Gloves] |
| `MelvorBase:BlackstoneRoller` | Blackstone Roller | Neutral / Block | 52/68/68/57/1/1 | 2.5 | BurningBody | Blessed Core | 100%:[Runite Ore, Rune Boots, Uncut Ruby, Blackstone Powder, Blackstone] |
| `MelvorBase:Drake` | Drake | Fire / Powerful | 53/1/1/45/70/1 | 2.5 |  | Small Dragon Bone | 20%:[Topaz Bolts, Sapphire Bolts, Steel Arrows, Mithril Arrows, Adamant Arrows] |
| `MelvorBase:StoneElemental` | Stone Elemental | Earth / Powerful | 55/1/1/59/94/1 | 2.8 |  | Blessed Core | 75%:[Stone, Adamant Javelin, Adamant 2H Throw Hammer, Rune Javelin, Rune 2H Throw Hammer…] |
| `MelvorBase:BabyBlackDragon` | Baby Black Dragon | Fire / Powerful | 57/1/1/60/90/1 | 2.8 | BlackDragon |  |  |
| `MelvorBase:SavageDireWolf` | Savage Dire Wolf | Neutral / Slash | 60/75/75/63/1/1 | 2.4 | Bleed25 | Big Bone | 100%:[Wolf Fur, Wolf Fang, Raw Beef, Rune Scimitar, Lacerating Swipes Claws] |
| `MelvorBase:SeaPegasus` | Sea Pegasus | Air / Offensive | 60/1/1/62/1/97 | 3.0 | WindRider | Magic Dust | 100%:[Air Rune, Decay Rune, Air Fury Staff, Smoke Wizard Robe, Amulet of Magic…] |
| `MelvorBase:PhantasmKnight` | Phantasm Knight | Water / Block | 61/76/68/61/1/1 | 2.7 | Spirit | Magic Dust | 60%:[Rune Sword, Rune Defender, Attuned Essence, Gold Ruby Ring, Gold Ruby Amulet…] |
| `MelvorBase:PhantasmOrb` | Phantasm Orb | Water / Offensive | 61/1/1/61/1/96 | 2.7 | Spirit | Magic Dust | 100%:[Death Rune, Attuned Essence, Gold Sapphire Ring, Gold Sapphire Amulet, Mystic Fire Wand…] |
| `MelvorBase:PhantasmWraith` | Phantasm Wraith | Water / Accurate | 61/1/1/61/96/1 | 3.1 | Spirit | Magic Dust | 100%:[Rune Arrows, Emerald Bolts, Attuned Essence, Gold Emerald Ring, Gold Emerald Amulet…] |
| `MelvorBase:SandScorpion` | Sand Scorpion | Earth / Crush | 61/70/70/59/1/1 | 2.9 | SandCovered |  | 50%:[Adamant Mallet, Rune Mallet, Dawnsteel Mallet, Scorpion Tail, Poisonous Gland] |
| `MelvorBase:SpikySlug` | Spiky Slug | Fire / Defensive | 63/1/1/60/1/96 | 2.7 | BurningBody |  | 100%:[Charcoal, Ash, Burning Avoidance Ring, Blackstone Powder, Blackstone] |
| `MelvorBase:PhantasmGuardian` | Phantasm Guardian | Water / Defensive | 64/1/1/63/1/100 | 2.7 | Spirit | Magic Dust | 100%:[Rune Boots, Rune Helmet, Attuned Essence, Gold Diamond Ring, Gold Diamond Amulet…] |
| `MelvorBase:Wyvern` | Wyvern | Neutral / Crush | 65/60/57/52/1/1 | 2.6 | Wyvern | Small Dragon Bone | 100%:[Adamant 2H Sword, Adamant Platelegs, Adamant Helmet, Staggering Lash Greatsword, Amulet of Melee…] |
| `MelvorBase:SandNomad` | Sand Nomad | Air / Stab | 68/77/71/62/1/1 | 2.4 | SandCovered | Bone | 25%:[Adamant Dagger, Rune Dagger, Dawnsteel Dagger, Sand Nomad Cape, Nomad Cooking Pot] |
| `MelvorBase:BlackstoneShooter` | Blackstone Shooter | Fire / Powerful | 69/1/1/65/103/1 | 2.6 | BurningBody | Blessed Core | 100%:[Ruby Bolts, Blackstone Bolts, Steam Shooter Crossbow, Blackstone Powder, Blackstone] |
| `MelvorBase:SandSpitter` | Sand Spitter | Earth / Accurate | 70/1/1/65/100/1 | 2.6 |  | Bone | 50%:[Sandstone, Bucket of Sand, Rune Arrowtips, Sand Toss Gloves] |
| `MelvorBase:YoungBlackDragon` | Young Black Dragon | Fire / Powerful | 73/1/1/69/100/1 | 2.8 | BlackDragon |  |  |
| `MelvorBase:GreenDragon` | Green Dragon | Fire / Powerful | 74/1/1/55/85/1 | 2.6 | Dragonscales | Small Dragon Bone | 100%:[Green Dragonhide, Small Green Dragonscale, Dragonfang Stitch Kit] |
| `MelvorBase:SandNomadTrapper` | Sand Nomad Trapper | Earth / Accurate | 74/1/1/65/103/1 | 2.6 | SandCovered | Bone | 20%:[Adamant Crossbow, Rune Crossbow, Dawnsteel Crossbow, Emerald Bolts, Sand Trap Net] |
| `MelvorBase:SoulsmithWhelp` | Soulsmith Whelp | Neutral / Slash | 75/65/64/55/1/1 | 2.4 | Bleed25 |  |  |
| `MelvorBase:BlackstoneGolem` | Blackstone Golem | Fire / Crush | 78/83/84/70/1/1 | 3.1 | BurningBody | Blessed Iron Core | 100%:[Runite Ore, Dragonite Ore, Blackstone Powder, Blackstone, Blackstone Golem Core…] |
| `MelvorBase:SandMummy` | Sand Mummy | Neutral / Slash | 79/79/78/69/1/1 | 3.0 |  | Bone | 10%:[Silver Ruby Amulet, Silver Emerald Amulet, Silver Diamond Amulet, Silver Ruby Ring, Silver Emerald Ring…] |
| `MelvorBase:GlowingJellyfish` | Glowing Jellyfish | Water / Defensive | 80/1/1/70/1/108 | 3.0 | Stinger |  | 100%:[Raw Glowing Jellyfish, Raw Glowfin] |
| `MelvorBase:SiltMass` | Silt Mass | Water / Defensive | 80/1/1/58/1/90 | 3.0 | SiltBurns |  | 100%:[Water Rune, Earth Rune, Death Rune, Mud Wizard Hat, Mud Wizard Bottoms…] |
| `MelvorBase:WindDrifter` | Wind Drifter | Air / LongRange | 80/1/1/75/119/1 | 2.3 | RangedVulnerable | Big Bone | 100%:[Larx Herb Seed, Wind Drifter Amulet, Glitter Dust, Ranged Potion P2-A] |
| `MelvorBase:KythisstheVenomQueen` | Kythiss, the Venom Queen | Neutral / Accurate | 82/1/1/45/69/1 | 2.8 | Poisonous |  |  |
| `MelvorBase:TaintedTreant` | Tainted Treant | Air / Defensive | 82/1/1/35/1/55 | 3.3 | Treant | Tainted Treant Cutting |  |
| `MelvorBase:GlowingLurker` | Glowing Lurker | Neutral / Block | 83/82/82/71/1/1 | 2.7 |  | Big Bone | 75%:[Raw Sea Bass, Raw Lionfish, Giant Fish Bait, Glowing Lurker Cape] |
| `MelvorBase:BlueDragon` | Blue Dragon | Fire / Powerful | 85/1/1/65/100/1 | 2.6 | Dragonscales | Small Dragon Bone | 100%:[Blue Dragonhide, Small Blue Dragonscale] |
| `MelvorBase:SandNomadWarrior` | Sand Nomad Warrior | Air / Slash | 86/82/82/69/1/1 | 2.4 | SandCovered | Bone | 20%:[Adamant Shield, Rune Shield, Dawnsteel Shield, Dragon Shield, Sand Covered Belt] |
| `MelvorBase:Glowsquid` | Glowsquid | Water / Defensive | 88/1/1/72/1/111 | 2.8 | Hypnotic |  | 50%:[Sleepstone, Raw Glowing Squid, Silver Diamond Amulet, Mesmerizing Wand] |
| `MelvorBase:Vampire` | Vampire | Neutral / Stab | 88/93/93/78/1/1 | 2.8 |  | Blood Ashes | 30%:[Amulet of Melee, Gold Ruby Ring, Vampire Cloak, Vampire Fang, Barrentoe Herb Seed] |
| `MelvorBase:Nightwing` | Nightwing | Neutral / Accurate | 89/1/1/78/124/1 | 2.8 |  | Big Bone | 40%:[Emerald Bolts, Diamond Bolts, Amulet of Ranged, Elk Hide, Caribou Hide…] |
| `MelvorBase:DarkWizard` | Dark Wizard | Fire / Offensive | 90/1/1/78/1/124 | 2.8 |  | Bone | 40%:[Blood Rune, Decay Rune, Amulet of Magic, Dark Wizard Cloak, Barrentoe Herb Seed…] |
| `MelvorBase:MatureStonehopper` | Mature Stonehopper | Neutral / Crush | 90/49/50/42/1/1 | 2.8 | Hopper |  |  |
| `MelvorBase:SandDrake` | Sand Drake | Earth / Block | 91/85/84/73/1/1 | 2.4 |  | Small Dragon Bone | 65%:[Rune Boots, Hard Elk Leather Boots, Mud Wizard Boots, Sand Glider Boots, Sand Drake Scale] |
| `MelvorBase:Dreadspine` | Dreadspine | Neutral / LongRange | 92/1/1/79/126/1 | 2.3 | Poisonous | Bone | 40%:[Dragon Bone Arrow, Dragon Bone Bolts, Redwood Bow, Poisonous Sack, Barrentoe Herb Seed] |
| `MelvorBase:GlowingEel` | Glowing Eel | Neutral / Crush | 93/85/84/73/1/1 | 2.6 |  |  | 50%:[Dawnsteel Defender, Dragon Defender, Raw Tuna, Shocking Nova Defender] |
| `MelvorBase:SandSentinel` | Sand Sentinel | Earth / Offensive | 93/1/1/77/1/119 | 2.8 |  | Blessed Iron Core | 50%:[Sandstone, Clay, Silver Bar, Sand Waves Wand] |
| `MelvorBase:ShiftsandGuardianSentinel` | Shiftsand Guardian Sentinel | Earth / Defensive | 96/1/1/82/1/130 | 2.8 |  |  |  |
| `MelvorBase:HypnoticGlowsquid` | Hypnotic Glowsquid | Water / Defensive | 98/1/1/73/1/113 | 2.8 | Hypnotic |  | 50%:[Water Rune, Water Fury Wand, Water Fury Staff, Raw Glowing Squid, Sleepstone…] |
| `MelvorBase:SandNomadMage` | Sand Nomad Mage | Earth / Offensive | 99/1/1/73/1/116 | 2.8 | SandCovered | Bone | 25%:[Death Rune, Air Rune, Earth Rune, Decay Rune, Enchanted Sand Orb…] |
| `MelvorBase:RangedAmalgamation` | Ranged Amalgamation | Neutral / Powerful | 105/1/1/67/105/1 | 3.0 | RangedVulnerable | Amalgamation Ashes |  |
| `MelvorBase:ArcaneSentinel` | Arcane Sentinel | Air / Defensive | 110/1/1/50/1/78 | 3.0 | ShockTrap |  |  |
| `MelvorBase:MagicAmalgamation` | Magic Amalgamation | Earth / Offensive | 110/1/1/67/1/105 | 3.0 | MagicVulnerable | Amalgamation Ashes |  |
| `MelvorBase:ZuraxatheBroodMother` | Zuraxa, the Brood Mother | Air / Stab | 110/78/70/57/1/1 | 2.7 | Spider |  |  |
| `MelvorBase:MeleeAmalgamation` | Melee Amalgamation | Neutral / Slash | 115/78/78/67/1/1 | 3.2 | MeleeVulnerable | Amalgamation Ashes |  |
| `MelvorBase:WindElemental` | Wind Elemental | Air / Defensive | 115/1/1/78/1/120 | 2.4 | Windmaker | Magic Dust | 100%:[Air Rune, Decay Rune, Elemental Wizard Boots, Glitter Dust, Wind Barrier Ring] |
| `MelvorBase:ElderVampire` | Elder Vampire | Neutral / Stab | 120/97/94/80/1/1 | 2.4 |  | Blood Ashes | 30%:[Vampire Fang, Elder Vampire Ring, Gold Bar, Diamond, Barrentoe Herb Seed] |
| `MelvorBase:SeaDrake` | Sea Drake | Water / Slash | 122/82/82/70/1/1 | 2.6 | WindRider | Dragon Bone | 100%:[Rune Gloves, Rune Boots, Dawnsteel Platebody, Dawnsteel Scimitar, Amulet of Melee…] |
| `MelvorBase:DisorientatingGlowsquid` | Disorientating Glowsquid | Water / Defensive | 125/1/1/74/1/115 | 2.8 |  |  |  |
| `MelvorBase:Dracolith` | Dracolith | Fire / Powerful | 125/1/1/94/145/1 | 3.2 | Dracolith | Large Dragon Bone | 60%:[Coal, Stone, Runite Ore, Dragonite Ore, Molten Glass…] |
| `MelvorBase:ScarGolem` | Scar Golem | Earth / Crush | 125/95/97/82/1/1 | 3.2 |  | Blessed Iron Core | 30%:[Molten Glass, Meteorite Ore, Uncut Diamond, Golden Stardust, Resonating Scarstone] |
| `MelvorBase:Zephyr` | Zephyr | Air / Powerful | 125/1/1/81/125/1 | 2.3 | Windmaker | Big Bone | 100%:[Feathers, Emerald Bolts, Diamond Bolts, Glitter Dust, Wind Dance Charm] |
| `MelvorBase:DracolithWyrm` | Dracolith Wyrm | Fire / Offensive | 128/1/1/94/1/145 | 3.2 | Dracolith | Large Dragon Bone | 60%:[Coal, Gold Bar, Fire Rune, Dragonite Ore, Molten Glass…] |
| `MelvorBase:RedDragon` | Red Dragon | Fire / Powerful | 130/1/1/75/116/1 | 2.6 | Dragonscales | Dragon Bone | 100%:[Red Dragonhide, Small Red Dragonscale, Dragon Bone Casing] |
| `MelvorBase:DracolithRavager` | Dracolith Ravager | Fire / Crush | 133/110/110/95/1/1 | 3.2 | Dracolith | Large Dragon Bone | 50%:[Coal, Gold Bar, Uncut Diamond, Dragonite Ore, Molten Glass…] |
| `MelvorBase:SoulsmithNovice` | Soulsmith Novice | Water / Defensive | 135/1/1/55/1/85 | 2.8 | CorruptingTouch |  |  |
| `MelvorBase:DracolithSpitfire` | Dracolith Spitfire | Fire / Accurate | 136/1/1/95/147/1 | 3.2 | Dracolith | Large Dragon Bone | 65%:[Coal, Gold Bar, Diamond Bolts, Dragonite Ore, Molten Glass…] |
| `MelvorBase:ElderWyvern` | Elder Wyvern | Neutral / Crush | 140/96/96/83/1/1 | 2.9 | Wyvern | Dragon Bone | 20%:[Dragonite Bar, Wyvern Horn, Scorched Powder, Dragon Mallet, Gold Ruby Amulet] |
| `MelvorBase:StormLynx` | Storm Lynx | Air / Powerful | 140/1/1/92/142/1 | 2.6 | StormWrapped | Big Bone | 25%:[Storm Lynx Hide, Emerald Bolts, Diamond Bolts, Gold Emerald Amulet, Caribou Leather Body…] |
| `MelvorBase:TornadicElemental` | Tornadic Elemental | Air / Offensive | 140/1/1/83/1/129 | 2.4 | Windmaker | Magic Dust | 100%:[Air Rune, Decay Rune, Elemental Wizard Hat, Glitter Dust, Tornadic Staff] |
| `MelvorBase:KelsarinWastelander` | Kelsarin Wastelander | Neutral / Slash | 145/108/107/93/1/1 | 2.6 | Rage | Bone | 50%:[Steel Bar, Runite Bar, Dragon Scimitar, Scabjaw Beast Amulet, Bone Casing…] |
| `MelvorBase:BlackDragon` | Black Dragon | Fire / Powerful | 148/1/1/85/131/1 | 2.9 | BlackDragon | Dragon Bone | 100%:[Black Dragonhide, Dragonite Bar, Charcoal, Scorched Powder, Small Black Dragonscale] |
| `MelvorBase:BloodImp` | Blood Imp | Air / Stab | 148/100/98/87/1/1 | 2.4 | BloodCirculation |  | 60%:[Rune Dagger, Dragon Dagger, Blood Sapping Dagger, Blood Catalyst] |
| `MelvorBase:DracolithTyrant` | Dracolith Tyrant | Fire / Offensive | 148/1/1/96/1/147 | 3.2 | Dracolith | Large Dragon Bone | 75%:[Coal, Gold Bar, Earth Rune, Fire Rune, Dragonite Ore…] |
| `MelvorBase:KelsarinSkirmisher` | Kelsarin Skirmisher | Earth / Accurate | 148/1/1/93/143/1 | 2.4 | Rage | Bone | 50%:[Dragon Javelin, Kelsarin Javelin, Blood Hawk Amulet, Kelsarin Gloves] |
| `MelvorBase:StormFang` | Storm Fang | Air / Stab | 148/107/106/92/1/1 | 2.4 | StormWrapped | Big Bone | 25%:[Storm Fang, Rune Dagger, Dawnsteel Dagger, Dragon Dagger, Dragon Platebody…] |
| `MelvorBase:Moongazer` | Moongazer | Earth / Offensive | 150/1/1/81/1/126 | 2.8 | Starblighted | Magic Dust | 30%:[Astral Rune, Stardust, Meteorite Ore, Pure Essence, Moongazer Spectacles] |
| `MelvorBase:StarblightedMage` | Starblighted Mage | Water / Offensive | 150/1/1/80/1/124 | 2.7 | Starblighted | Bone | 30%:[Astral Rune, Decay Rune, Starblight Powder Sack, Super Magic Potion P1-A, Elemental Wizard Hat…] |
| `MelvorBase:StarblightMarksman` | Starblighted Marksman | Fire / Accurate | 150/1/1/80/124/1 | 2.9 | Starblighted | Bone | 30%:[Emerald Bolts, Diamond Bolts, Starblight Powder Sack, Super Ranged Potion P1-A, Caribou Leather Cowl…] |
| `MelvorBase:StarblightedWarrior` | Starblighted Warrior | Earth / Block | 150/93/93/80/1/1 | 2.5 | Starblighted | Bone | 30%:[Dragon Sword, Striped Mullet, Starblight Powder Sack, Super Melee Potion P1-A, Dragon Helmet…] |
| `MelvorBase:KelsarinMauler` | Kelsarin Mauler | Earth / Crush | 152/109/108/93/1/1 | 3.3 | Rage | Bone | 50%:[Beastslayer Bottoms IV, Gold Ruby Amulet, Dragon Mallet, Dragon Gloves, Kelsarin Maul] |
| `MelvorBase:WindRipperDrake` | Wind Ripper Drake | Air / Accurate | 153/1/1/85/131/1 | 2.3 | Windmaker | Dragon Bone | 100%:[Dragon Bone Arrow, Dragon Arrows, Spectre Arrows, Glitter Dust, Wind Ripper Scale] |
| `MelvorBase:DancingCactus` | Dancing Cactus | Neutral / Accurate | 155/1/1/40/63/1 | 1.7 | ThornBody | Thorned Buckle |  |
| `MelvorBase:SapphireDragon` | Sapphire Dragon | Fire / Defensive | 155/1/1/86/1/133 | 2.9 | Gemscales | Large Dragon Bone | 25%:[Uncut Sapphire, Scorched Powder, Dragonite Bar, Elemental Wizard Bottoms, Sapphire Gemscale] |
| `MelvorBase:KelsarinArcher` | Kelsarin Archer | Earth / LongRange | 156/1/1/93/144/1 | 2.7 | Rage | Bone | 50%:[Caribou Leather Chaps, Dragon Arrows, Dragon Bone Arrow, Spectre Arrows, Kelsarin Bow] |
| `MelvorBase:StormElemental` | Storm Elemental | Air / Offensive | 156/1/1/92/1/142 | 2.8 | StormWrapped | Magic Dust | 25%:[Storm Elemental Core, Air Rune, Water Rune, Mystic Air Wand, Elemental Wizard Robe…] |
| `MelvorBase:DrownedCrewman` | Drowned Crewman | Water / Slash | 157/103/102/91/1/1 | 2.6 | Hivemind | Bone | 20%:[Gold Sapphire Ring, Silver Diamond Ring, Gold Diamond Ring, Hivemind Hat] |
| `MelvorBase:KelsarinWarmage` | Kelsarin Warmage | Earth / Offensive | 159/1/1/94/1/145 | 2.7 | Rage | Bone | 50%:[Earth Rune, Air Rune, Soul Rune, Elemental Wizard Bottoms, Earth Fury Staff…] |
| `MelvorBase:DrownedRifleman` | Drowned Rifleman | Water / LongRange | 162/1/1/92/138/1 | 2.9 | Hivemind | Bone | 20%:[Hard Elk Leather Vambraces, Studded Elk Leather Vambraces, Dragon 2H Crossbow, Diamond Bolts, Drowned Vambraces] |
| `MelvorBase:RubyDragon` | Ruby Dragon | Fire / Crush | 165/101/100/87/1/1 | 2.9 | Gemscales | Large Dragon Bone | 25%:[Uncut Ruby, Scorched Powder, Dragonite Bar, Dragon Platelegs, Ruby Gemscale] |
| `MelvorBase:StormBeast` | Storm Beast | Neutral / Crush | 165/107/107/92/1/1 | 2.8 | StormWrapped | Large Bone | 50%:[Rune Shield, Dawnsteel Shield, Dragon Shield, Storm Essence, Storm in a Bottle] |
| `MelvorBase:DrownedPossessor` | Drowned Possessor | Water / Offensive | 168/1/1/93/1/140 | 2.8 | Hivemind | Bone | 20%:[Water Wizard Robe, Mud Wizard Robe, Elemental Wizard Robe, Mind Drain Medallion] |
| `MelvorBase:DrownedQuartermaster` | Drowned Quartermaster | Water / Slash | 168/105/105/93/1/1 | 2.6 | Hivemind | Bone | 20%:[Dragon Boots, Elemental Wizard Boots, Caribou Leather Boots, Drowned Boots] |
| `MelvorBase:BloodHound` | Blood Hound | Neutral / Slash | 170/102/102/88/1/1 | 2.6 | BloodCirculation |  | 60%:[Rune Boots, Dragon Boots, Scent of Blood Ring, Blood Catalyst, Blood Boots] |
| `MelvorBase:DrownedPirateCaptain` | Drowned Pirate Captain | Water / Block | 175/106/106/93/1/1 | 2.6 | Hivemind | Bone | 20%:[Caribou Leather Cowl, Dragon Helmet, Elemental Wizard Hat, Drowned Defender] |
| `MelvorBase:EmeraldDragon` | Emerald Dragon | Fire / Powerful | 175/1/1/88/136/1 | 2.9 | Gemscales | Large Dragon Bone | 25%:[Uncut Emerald, Scorched Powder, Dragonite Bar, Caribou Leather Chaps, Emerald Gemscale] |
| `MelvorBase:BloodFiend` | Blood Fiend | Neutral / Accurate | 195/1/1/89/139/1 | 2.7 | BloodCirculation |  | 50%:[Redwood Bow, Rune Arrows, Dragon Arrows, Blood Volley Bow, Blood Catalyst] |
| `MelvorBase:BloodReaper` | Blood Reaper | Water / Slash | 195/104/104/89/1/1 | 2.7 | BloodCirculation |  | 50%:[Rune 2H Sword, Dragon 2H Sword, Dragonite Bar, Blood Reap Scythe, Blood Catalyst] |
| `MelvorBase:BloodSummoner` | Blood Summoner | Water / Defensive | 195/1/1/89/1/139 | 2.7 | BloodCirculation |  | 50%:[Water Fury Staff, Blood Rune, Decay Rune, Blood Spikes Staff, Blood Catalyst] |
| `MelvorBase:MagmortheMoltenBehemoth` | Magmor, the Molten Behemoth | Fire / Crush | 200/87/86/72/1/1 | 3.6 | BurningBody |  |  |
| `MelvorBase:DrownedOne` | Drowned One | Water / Defensive | 210/1/1/94/1/147 | 2.6 | Hivemind | Bone | 20%:[Water Rune, Decay Rune, Soul Rune, Water Fury Wand, Raw Glowing Squid…] |
| `MelvorBase:DrownedVessel` | Drowned Vessel | Water / LongRange | 215/1/1/94/147/1 | 2.6 | Hivemind | Bone | 20%:[Ruby Bolts, Emerald Bolts, Diamond Bolts, Dragon Crossbow, Gold Bar…] |
| `MelvorBase:BabyWurm` | Baby Wurm | Earth / Crush | 220/92/92/80/1/1 | 3.0 | Sandstorm | Large Bone | 100%:[Sandstone, Dawnsteel Spear, Dragon Spear, Sandstorm Ring, Wurm Lure] |
| `MelvorBase:Ringleader` | Ringleader | Neutral / Crush | 236/46/46/39/1/1 | 3.1 | OverwhelmingStrength | Bruiser Belt |  |
| `MelvorBase:DrownedFlayer` | Drowned Flayer | Water / Slash | 247/110/110/94/1/1 | 2.6 | Hivemind | Bone | 20%:[Adamant Scimitar, Rune Scimitar, Dragon Scimitar, Gold Diamond Ring, Flaying Grasp Whip…] |
| `MelvorBase:Krakeling` | Krakeling | Water / Crush | 255/105/114/94/1/1 | 3.0 | Hivemind | Large Bone | 20%:[Adamant Shield, Rune Shield, Dragon Shield, Gold Diamond Amulet, Krakeling Shield…] |
| `MelvorBase:DrownedOvermind` | Drowned Overmind | Water / Defensive | 260/1/1/94/1/149 | 3.0 | Hivemind | Bone | 20%:[Water Rune, Blood Rune, Soul Rune, Fire Fury Wand, Jadestone…] |
| `MelvorBase:QazaraktheShiftsandGuardian` | Qazarak, the Shiftsand Guardian | Earth / Offensive | 275/1/1/82/1/130 | 2.8 |  |  |  |
| `MelvorBase:EraxitheBlightedScar` | Eraxi, the Blighted Scar | Earth / Slash | 360/97/97/83/1/1 | 2.7 | Starblighted |  |  |
| `MelvorBase:SanguistheCrimsonArcanist` | Sanguis, the Crimson Arcanist | Water / Defensive | 370/1/1/90/1/141 | 2.8 | BloodCirculation |  |  |
| `MelvorBase:MesmeristheSlumberingPrincess` | Mesmeris, the Slumbering Princess | Water / Defensive | 375/1/1/75/1/117 | 2.8 | Hypnotic |  |  |
| `MelvorBase:IceYeti` | Ice Yeti | Neutral / Powerful | 420/1/1/60/94/1 | 2.8 | OverwhelmingStrength | Icy Strand |  |
| `MelvorBase:StormDragon` | Storm Dragon | Air / Powerful | 420/1/1/93/143/1 | 3.0 | StormWrapped | Large Dragon Bone | 100%:[Storm Dragonhide, Dragon Bone Bolts, Storm Essence, Storm Dragonhide Vambraces] |
| `MelvorBase:Talm` | Talm | Neutral / Slash | 650/83/78/69/1/1 | 2.8 | FleshMending | Mending Flesh |  |
| `MelvorBase:KingBlackDragon` | King Black Dragon | Fire / Powerful | 660/1/1/88/140/1 | 3.0 | BlackDragon |  |  |
| `MelvorBase:KingOyadazminis` | King Oyadazminis | Neutral / Slash | 1000/81/83/70/1/1 | 3.0 | DwarvenPride |  |  |
| `MelvorBase:SoulsmithLieutenant` | Soulsmith Lieutenant | Air / Offensive | 1100/1/1/80/1/125 | 2.1 | SmokeBody |  |  |
| `MelvorBase:SandWurm` | Sand Wurm | Earth / Crush | 1200/107/106/92/1/1 | 3.4 | Sandstorm |  |  |
| `MelvorBase:FlamberianDefector` | Flamberian Defector | Fire / Accurate | 1300/1/1/85/132/1 | 2.8 | InnerFlame |  |  |
| `MelvorBase:ShamblingBeastPhase1` | Shambling Beast - Phase 1 | Earth / Crush | 1400/104/103/89/1/1 | 3.6 | AcidShambler |  |  |
| `MelvorBase:ShamblingBeastPhase2` | Shambling Beast - Phase 2 | Earth / LongRange | 1400/1/1/89/138/1 | 3.3 | AcidShambler |  |  |
| `MelvorBase:SoulsmithCorruptor` | Soulsmith Corruptor | Water / Offensive | 1500/1/1/95/1/148 | 2.9 | PlagueTouch |  |  |
| `MelvorBase:BrambleSerpent` | Bramble Serpent | Neutral / Block | 1600/109/108/93/1/1 | 3.1 | Thornhide |  |  |
| `MelvorBase:TriHornedKracken` | Tri Horned Kracken | Water / Stab | 1700/105/105/90/1/1 | 4.0 | WaterDomain |  |  |
| `MelvorBase:KrakentheDrownedOverlord` | Kraken, the Drowned Overlord | Water / Offensive | 1900/1/1/94/1/150 | 4.2 | Hivemind |  |  |
| `MelvorBase:LunarEntity` | Lunar Entity | Neutral / Powerful | 1900/1/1/97/151/1 | 3.2 | MoonlightTouch |  |  |
| `MelvorBase:Rassal` | Rassal | Water / Offensive | 2500/1/1/99/1/154 | 2.8 | CrimsonEyes |  |  |
| `MelvorBase:MalformedBloodTitanPhase1` | Malformed Blood Titan - Phase 1 | Water / Crush | 2800/115/116/99/1/1 | 3.8 | MalformedBloodTitan |  |  |
| `MelvorBase:MalformedBloodTitanPhase2` | Malformed Blood Titan - Phase 2 | Water / Powerful | 2800/1/1/99/154/1 | 3.8 | MalformedBloodTitan |  |  |
| `MelvorBase:MalformedBloodTitanPhase3` | Malformed Blood Titan - Phase 3 | Water / Offensive | 2800/1/1/99/1/154 | 3.8 | MalformedBloodTitan |  |  |

## 法术（Magic Spells）

| ID | 名称 | 法术书 | 元素 | 等级 | 符文消耗 | 效果/属性 |
|---|---|---|---|---|---|---|
| `MelvorBase:AirStrike` | Air Strike | StandardSpells | Air | 1 | 2× Air Rune, Mind Rune | SpellMaxHit:25 |
| `MelvorBase:WaterStrike` | Water Strike | StandardSpells | Water | 5 | 2× Water Rune, Mind Rune | SpellMaxHit:25 |
| `MelvorBase:EarthStrike` | Earth Strike | StandardSpells | Earth | 10 | 2× Earth Rune, Mind Rune | SpellMaxHit:25 |
| `MelvorBase:FireStrike` | Fire Strike | StandardSpells | Fire | 15 | 2× Fire Rune, Mind Rune | SpellMaxHit:25 |
| `MelvorBase:AirBolt` | Air Bolt | StandardSpells | Air | 20 | 3× Air Rune, Chaos Rune | SpellMaxHit:45 |
| `MelvorBase:WaterBolt` | Water Bolt | StandardSpells | Water | 22 | 3× Water Rune, Chaos Rune | SpellMaxHit:45 |
| `MelvorBase:EarthBolt` | Earth Bolt | StandardSpells | Earth | 24 | 3× Earth Rune, Chaos Rune | SpellMaxHit:45 |
| `MelvorBase:FireBolt` | Fire Bolt | StandardSpells | Fire | 26 | 3× Fire Rune, Chaos Rune | SpellMaxHit:45 |
| `MelvorBase:AirBlast` | Air Blast | StandardSpells | Air | 30 | 4× Air Rune, 2× Chaos Rune | SpellMaxHit:60 |
| `MelvorBase:WaterBlast` | Water Blast | StandardSpells | Water | 32 | 4× Water Rune, 2× Chaos Rune | SpellMaxHit:60 |
| `MelvorBase:EarthBlast` | Earth Blast | StandardSpells | Earth | 34 | 4× Earth Rune, 2× Chaos Rune | SpellMaxHit:60 |
| `MelvorBase:FireBlast` | Fire Blast | StandardSpells | Fire | 36 | 4× Fire Rune, 2× Chaos Rune | SpellMaxHit:60 |
| `MelvorBase:AirWave` | Air Wave | StandardSpells | Air | 40 | 5× Air Rune, Death Rune | SpellMaxHit:75 |
| `MelvorBase:WaterWave` | Water Wave | StandardSpells | Water | 42 | 5× Water Rune, Death Rune | SpellMaxHit:75 |
| `MelvorBase:EarthWave` | Earth Wave | StandardSpells | Earth | 44 | 5× Earth Rune, Death Rune | SpellMaxHit:75 |
| `MelvorBase:FireWave` | Fire Wave | StandardSpells | Fire | 46 | 5× Fire Rune, Death Rune | SpellMaxHit:75 |
| `MelvorBase:AirSurge` | Air Surge | StandardSpells | Air | 50 | 6× Air Rune, 2× Death Rune | SpellMaxHit:85 |
| `MelvorBase:WaterSurge` | Water Surge | StandardSpells | Water | 52 | 6× Water Rune, 2× Death Rune | SpellMaxHit:85 |
| `MelvorBase:EarthSurge` | Earth Surge | StandardSpells | Earth | 54 | 6× Earth Rune, 2× Death Rune | SpellMaxHit:85 |
| `MelvorBase:FireSurge` | Fire Surge | StandardSpells | Fire | 56 | 6× Fire Rune, 2× Death Rune | SpellMaxHit:85 |
| `MelvorBase:AirVortex` | Air Vortex | StandardSpells | Air | 60 | 7× Air Rune, Decay Rune | SpellMaxHit:95 |
| `MelvorBase:WaterVortex` | Water Vortex | StandardSpells | Water | 62 | 7× Water Rune, Decay Rune | SpellMaxHit:95 |
| `MelvorBase:EarthVortex` | Earth Vortex | StandardSpells | Earth | 64 | 7× Earth Rune, Decay Rune | SpellMaxHit:95 |
| `MelvorBase:FireVortex` | Fire Vortex | StandardSpells | Fire | 66 | 7× Fire Rune, Decay Rune | SpellMaxHit:95 |
| `MelvorBase:AirCrush` | Air Crush | StandardSpells | Air | 70 | 8× Air Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:Gust` | Gust | AdvancedSpells | Air | 70 | 8× Air Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:Hypnosis` | Hypnosis | AdvancedSpells | Water | 75 | 8× Water Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:StarBlast` | Star Blast | AstralSpells | Air | 75 | 4× Air Rune, Decay Rune, Astral Rune | SpellMaxHit:110 |
| `MelvorBase:WaterCrush` | Water Crush | StandardSpells | Water | 75 | 8× Water Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:MoonRay` | Moon Ray | AstralSpells | Water | 79 | 4× Water Rune, Decay Rune, Astral Rune | SpellMaxHit:110 |
| `MelvorBase:EarthCrush` | Earth Crush | StandardSpells | Earth | 80 | 8× Earth Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:SandBurial` | Sand Burial | AdvancedSpells | Earth | 80 | 8× Earth Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:MoonShatter` | Moon Shatter | AstralSpells | Earth | 83 | 4× Earth Rune, Decay Rune, Astral Rune | SpellMaxHit:110 |
| `MelvorBase:BlackFlameblast` | Black Flameblast | AdvancedSpells | Fire | 85 | 8× Fire Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:FireCrush` | Fire Crush | StandardSpells | Fire | 85 | 8× Fire Rune, 2× Decay Rune | SpellMaxHit:110 |
| `MelvorBase:FireballRain` | Fireball Rain | AstralSpells | Fire | 87 | 4× Fire Rune, Decay Rune, Astral Rune | SpellMaxHit:110 |
| `MelvorBase:AirTorrent` | Air Torrent | StandardSpells | Air | 90 | 9× Air Rune, Blood Rune | SpellMaxHit:120 |
| `MelvorBase:LightningShock` | Lightning Shock | AdvancedSpells | Air | 90 | 9× Air Rune, Soul Rune | SpellMaxHit:120 |
| `MelvorBase:Starfall` | Starfall | AstralSpells | Air | 90 | 4× Air Rune, Soul Rune, Astral Rune | SpellMaxHit:120 |
| `MelvorBase:Nightwave` | Nightwave | AstralSpells | Water | 92 | 4× Water Rune, Soul Rune, Astral Rune | SpellMaxHit:120 |
| `MelvorBase:SanguineVortex` | Sanguine Vortex | AdvancedSpells | Water | 92 | 9× Water Rune, Soul Rune | SpellMaxHit:120 |
| `MelvorBase:WaterTorrent` | Water Torrent | StandardSpells | Water | 92 | 9× Water Rune, Blood Rune | SpellMaxHit:120 |
| `MelvorBase:BoulderBlast` | Boulder Blast | AdvancedSpells | Earth | 94 | 9× Earth Rune, Soul Rune | SpellMaxHit:120 |
| `MelvorBase:EarthTorrent` | Earth Torrent | StandardSpells | Earth | 94 | 9× Earth Rune, Blood Rune | SpellMaxHit:120 |
| `MelvorBase:MeteorShower` | Meteor Shower | AstralSpells | Earth | 95 | 4× Earth Rune, Soul Rune, Astral Rune | SpellMaxHit:120 |
| `MelvorBase:DracolithFlameburst` | Dracolith Flameburst | AdvancedSpells | Fire | 96 | 9× Fire Rune, Soul Rune | SpellMaxHit:120 |
| `MelvorBase:FireTorrent` | Fire Torrent | StandardSpells | Fire | 96 | 9× Fire Rune, Blood Rune | SpellMaxHit:120 |
| `MelvorBase:Nova` | Nova | AstralSpells | Fire | 97 | 4× Fire Rune, Soul Rune, Astral Rune | SpellMaxHit:120 |

## 魔法附魔（Imbuements）

| ID | 名称 | 元素 | 等级 | 符文消耗 | 附魔效果 |
|---|---|---|---|---|---|
| `MelvorBase:SuffocateI` | Suffocate I | Air | 30 | Air Rune, Body Rune | Effect:10% Suffocate@OnAttack |
| `MelvorBase:DrenchI` | Drench I | Water | 32 | Water Rune, Body Rune | Effect:10% Drenched@OnAttack |
| `MelvorBase:FractureI` | Fracture I | Earth | 34 | Earth Rune, Body Rune | Effect:10% Fracture@OnAttack |
| `MelvorBase:BurnI` | Burn I | Fire | 36 | Fire Rune, Body Rune | Effect:4% Burn@OnAttack |
| `MelvorBase:SuffocateII` | Suffocate II | Air | 50 | Air Rune, 2× Body Rune | Effect:20% Suffocate@OnAttack |
| `MelvorBase:DrenchII` | Drench II | Water | 52 | Water Rune, 2× Body Rune | Effect:20% Drenched@OnAttack |
| `MelvorBase:FractureII` | Fracture II | Earth | 54 | Earth Rune, 2× Body Rune | Effect:20% Fracture@OnAttack |
| `MelvorBase:BurnII` | Burn II | Fire | 57 | Fire Rune, 2× Body Rune | Effect:8% Burn@OnAttack |
| `MelvorBase:SuffocateIII` | Suffocate III | Air | 75 | Air Rune, 2× Body Rune, Decay Rune | Effect:30% Suffocate@OnAttack |
| `MelvorBase:DrenchIII` | Drench III | Water | 77 | Water Rune, 2× Body Rune, Decay Rune | Effect:30% Drenched@OnAttack |
| `MelvorBase:FractureIII` | Fracture III | Earth | 81 | Earth Rune, 2× Body Rune, Decay Rune | Effect:30% Fracture@OnAttack |
| `MelvorBase:BurnIII` | Burn III | Fire | 86 | Fire Rune, 2× Body Rune, Decay Rune | Effect:12% Burn@OnAttack |
| `MelvorBase:SuffocateIV` | Suffocate IV | Air | 90 | Air Rune, 3× Body Rune, 2× Soul Rune | Effect:40% Suffocate@OnAttack |
| `MelvorBase:DrenchIV` | Drench IV | Water | 92 | Water Rune, 3× Body Rune, 2× Soul Rune | Effect:40% Drenched@OnAttack |
| `MelvorBase:FractureIV` | Fracture IV | Earth | 94 | Earth Rune, 3× Body Rune, 2× Soul Rune | Effect:40% Fracture@OnAttack |
| `MelvorBase:BurnIV` | Burn IV | Fire | 97 | Fire Rune, 3× Body Rune, 2× Soul Rune | Effect:15% Burn@OnAttack |
| `MelvorBase:AsphyxiateI` | Asphyxiate I | Air | 100 | 2× Air Rune, Body Rune | Effect:10% Asphyxiate@OnAttack |
| `MelvorBase:FloodI` | Flood I | Water | 101 | 2× Water Rune, Body Rune | Effect:10% Flooded@OnAttack |
| `MelvorBase:ShatterI` | Shatter I | Earth | 102 | 2× Earth Rune, Body Rune | Effect:10% Shatter@OnAttack |
| `MelvorBase:ScorchI` | Scorch I | Fire | 103 | 2× Fire Rune, Body Rune | Effect:4% Scorch@OnAttack |
| `MelvorBase:AsphyxiateII` | Asphyxiate II | Air | 105 | 3× Air Rune, 2× Body Rune | Effect:20% Asphyxiate@OnAttack |
| `MelvorBase:FloodII` | Flood II | Water | 106 | 3× Water Rune, 2× Body Rune | Effect:20% Flooded@OnAttack |
| `MelvorBase:ShatterII` | Shatter II | Earth | 107 | 3× Earth Rune, 2× Body Rune | Effect:20% Shatter@OnAttack |
| `MelvorBase:ScorchII` | Scorch II | Fire | 108 | 3× Fire Rune, 2× Body Rune | Effect:8% Scorch@OnAttack |
| `MelvorBase:AsphyxiateIII` | Asphyxiate III | Air | 110 | 4× Air Rune, 2× Body Rune, Soul Rune | Effect:30% Asphyxiate@OnAttack |
| `MelvorBase:FloodIII` | Flood III | Water | 111 | 4× Water Rune, 2× Body Rune, Soul Rune | Effect:30% Flooded@OnAttack |
| `MelvorBase:ShatterIII` | Shatter III | Earth | 112 | 4× Earth Rune, 2× Body Rune, Soul Rune | Effect:30% Shatter@OnAttack |
| `MelvorBase:ScorchIII` | Scorch III | Fire | 113 | 4× Fire Rune, 2× Body Rune, Soul Rune | Effect:12% Scorch@OnAttack |
| `MelvorBase:AsphyxiateIV` | Asphyxiate IV | Air | 115 | 5× Air Rune, 3× Body Rune, 2× Soul Rune | Effect:40% Asphyxiate@OnAttack |
| `MelvorBase:FloodIV` | Flood IV | Water | 116 | 5× Water Rune, 3× Body Rune, 2× Soul Rune | Effect:40% Flooded@OnAttack |
| `MelvorBase:ShatterIV` | Shatter IV | Earth | 117 | 5× Earth Rune, 3× Body Rune, 2× Soul Rune | Effect:40% Shatter@OnAttack |
| `MelvorBase:ScorchIV` | Scorch IV | Fire | 118 | 5× Fire Rune, 3× Body Rune, 2× Soul Rune | Effect:15% Scorch@OnAttack |

## 祷告（Prayers）

| ID | 名称 | 槽位 | 消耗 | 需求 | 加成 |
|---|---|---|---|---|---|
| `MelvorBase:Guard` | Guard | CombatPrayer | 1 PrayerPoints | Prayer Lv.1 | Combat.FlatCombatStatValue(StabDefenceBonus) +10, Combat.FlatCombatStatValue(SlashDefenceBonus) +10, Combat.FlatCombatStatValue(BlockDefenceBonus) +10, Combat.FlatCombatStatValue(CrushDefenceBonus) +10 |
| `MelvorBase:Evade` | Evade | CombatPrayer | 1 PrayerPoints | Prayer Lv.2 | Combat.FlatCombatStatValue(AccurateDefenceBonus) +15, Combat.FlatCombatStatValue(PowerfulDefenceBonus) +15, Combat.FlatCombatStatValue(LongRangeDefenceBonus) +15 |
| `MelvorBase:Protect` | Protect | CombatPrayer | 1 PrayerPoints | Prayer Lv.3 | Combat.FlatCombatStatValue(OffensiveDefenceBonus) +20, Combat.FlatCombatStatValue(DefensiveDefenceBonus) +20 |
| `MelvorBase:Strength` | Strength | CombatPrayer | 1 PrayerPoints | Prayer Lv.6 | Combat.PercentMaxHit(Melee) +3.0%, Combat.FlatCombatStatValue(StabAttackBonus) +5, Combat.FlatCombatStatValue(SlashAttackBonus) +5, Combat.FlatCombatStatValue(BlockAttackBonus) +5, Combat.FlatCombatStatValue(CrushAttackBonus) +5 |
| `MelvorBase:Power` | Power | CombatPrayer | 1 PrayerPoints | Prayer Lv.8 | Combat.PercentMaxHit(Ranged) +3.0%, Combat.FlatCombatStatValue(AccurateAttackBonus) +5, Combat.FlatCombatStatValue(PowerfulAttackBonus) +5, Combat.FlatCombatStatValue(LongRangeAttackBonus) +5 |
| `MelvorBase:Will` | Will | CombatPrayer | 1 PrayerPoints | Prayer Lv.10 | Combat.PercentMaxHit(Magic) +3.0%, Combat.FlatCombatStatValue(OffensiveAttackBonus) +5, Combat.FlatCombatStatValue(DefensiveAttackBonus) +5 |
| `MelvorBase:PiercingGuard` | Piercing Guard | CombatPrayer | 1 PrayerPoints | Prayer Lv.13 | Combat.PercentAccuracyRating +10.0%, Combat.FlatPowerRating +84 |
| `MelvorBase:ProtectItem` | Protect Item | CombatPrayer | 4 PrayerPoints | Prayer Lv.16 | Combat.NoDeathPenalty +1 |
| `MelvorBase:ToughSkin` | Tough Skin | CombatPrayer | 3 PrayerPoints | Prayer Lv.20 | Combat.AvoidanceChance(Bleed) +15.0%, Combat.AvoidanceChance(Burn) +15.0%, Combat.AvoidanceChance(Sting) +15.0%, Combat.AvoidanceChance(Poison) +15.0% |
| `MelvorBase:SteelSkin` | Steel Skin | CombatPrayer | 3 PrayerPoints | Prayer Lv.24 | Combat.FlatCombatStatValue(StabDefenceBonus) +75, Combat.FlatCombatStatValue(SlashDefenceBonus) +75, Combat.FlatCombatStatValue(BlockDefenceBonus) +75, Combat.FlatCombatStatValue(CrushDefenceBonus) +40, Combat.FlatProtectionRating(Normal) +30 |
| `MelvorBase:Swiftness` | Swiftness | CombatPrayer | 3 PrayerPoints | Prayer Lv.26 | Combat.FlatCombatStatValue(AccurateDefenceBonus) +80, Combat.FlatCombatStatValue(PowerfulDefenceBonus) +80, Combat.FlatCombatStatValue(LongRangeDefenceBonus) +80, Combat.FlatProtectionRating(Normal) +30 |
| `MelvorBase:Ward` | Ward | CombatPrayer | 3 PrayerPoints | Prayer Lv.28 | Combat.FlatCombatStatValue(OffensiveDefenceBonus) +85, Combat.FlatCombatStatValue(DefensiveDefenceBonus) +85, Combat.FlatProtectionRating(Normal) +30 |
| `MelvorBase:PowerfulStrength` | Powerful Strength | CombatPrayer | 4 PrayerPoints | Prayer Lv.32 | Combat.PercentMaxHit(Melee) +5.0%, Combat.FlatCombatStatValue(StabAttackBonus) +15, Combat.FlatCombatStatValue(SlashAttackBonus) +15, Combat.FlatCombatStatValue(BlockAttackBonus) +15, Combat.FlatCombatStatValue(CrushAttackBonus) +15, Effect:5% Stun@OnAttack |
| `MelvorBase:BroadPrecision` | Broad Precision | CombatPrayer | 4 PrayerPoints | Prayer Lv.34 | Combat.PercentMaxHit(Ranged) +5.0%, Combat.FlatCombatStatValue(AccurateAttackBonus) +15, Combat.FlatCombatStatValue(PowerfulAttackBonus) +15, Combat.FlatCombatStatValue(LongRangeAttackBonus) +15, Effect:5% Stun@OnAttack |
| `MelvorBase:ElementalLore` | Elemental Lore | CombatPrayer | 4 PrayerPoints | Prayer Lv.36 | Combat.PercentMaxHit(Magic) +5.0%, Combat.FlatCombatStatValue(OffensiveAttackBonus) +15, Combat.FlatCombatStatValue(DefensiveAttackBonus) +15, Effect:5% Stun@OnAttack |
| `MelvorBase:PiercingLight` | Piercing Light | CombatPrayer | 3 PrayerPoints | Prayer Lv.41 | Combat.PercentAccuracyRating +15.0%, Combat.FlatPowerRating +252 |
| `MelvorBase:UnyieldingSpirit` | Unyielding Spirit | CombatPrayer | 5 PrayerPoints | Prayer Lv.44 | Combat.PercentAttackInterval -2.0%, Combat.AvoidanceChance(Stun) +10.0%, Combat.AvoidanceChance(Sleep) +10.0% |
| `MelvorBase:Guidance` | Guidance | CombatPrayer | 5 PrayerPoints | Prayer Lv.48 | Combat.MinHitBasedOnMaxHit +0.03, Combat.FlatCriticalHitChance +3.0% |
| `MelvorBase:Battleharden` | Battleharden | CombatPrayer | 6 PrayerPoints | Prayer Lv.52 | Combat.AvoidanceChance(Stun) +25.0% |
| `MelvorBase:Vigilance` | Vigilance | CombatPrayer | 5 PrayerPoints | Prayer Lv.56 | Combat.FlatCombatStatValue(StabDefenceBonus) +100, Combat.FlatCombatStatValue(SlashDefenceBonus) +100, Combat.FlatCombatStatValue(BlockDefenceBonus) +100, Combat.FlatCombatStatValue(CrushDefenceBonus) +100, Combat.FlatProtectionRating(Normal) +60 |
| `MelvorBase:Elusion` | Elusion | CombatPrayer | 5 PrayerPoints | Prayer Lv.58 | Combat.FlatCombatStatValue(AccurateDefenceBonus) +150, Combat.FlatCombatStatValue(PowerfulDefenceBonus) +150, Combat.FlatCombatStatValue(LongRangeDefenceBonus) +150, Combat.FlatProtectionRating(Normal) +60 |
| `MelvorBase:Barrier` | Barrier | CombatPrayer | 5 PrayerPoints | Prayer Lv.60 | Combat.FlatCombatStatValue(OffensiveDefenceBonus) +200, Combat.FlatCombatStatValue(DefensiveDefenceBonus) +200, Combat.FlatProtectionRating(Normal) +60 |
| `MelvorBase:Chivalry` | Chivalry | CombatPrayer | 7 PrayerPoints | Prayer Lv.63 | Combat.PercentMaxHit(Melee) +8.0%, Combat.FlatCriticalHitChance +5.0%, Combat.FlatCombatStatValue(StabAttackBonus) +25, Combat.FlatCombatStatValue(SlashAttackBonus) +25, Combat.FlatCombatStatValue(BlockAttackBonus) +25, Combat.FlatCombatStatValue(CrushAttackBonus) +25 |
| `MelvorBase:Deadeye` | Deadeye | CombatPrayer | 7 PrayerPoints | Prayer Lv.65 | Combat.PercentMaxHit(Ranged) +8.0%, Combat.FlatCriticalHitChance +5.0%, Combat.FlatCombatStatValue(AccurateAttackBonus) +25, Combat.FlatCombatStatValue(PowerfulAttackBonus) +25, Combat.FlatCombatStatValue(LongRangeAttackBonus) +25 |
| `MelvorBase:Empowerment` | Empowerment | CombatPrayer | 7 PrayerPoints | Prayer Lv.67 | Combat.PercentMaxHit(Magic) +8.0%, Combat.FlatCriticalHitChance +5.0%, Combat.FlatCombatStatValue(OffensiveAttackBonus) +25, Combat.FlatCombatStatValue(DefensiveAttackBonus) +25 |
| `MelvorBase:Retribution` | Retribution | CombatPrayer | 8 PrayerPoints | Prayer Lv.72 | Combat.PercentAttackReflect +1.0% |
| `MelvorBase:Stoic` | Stoic | CombatPrayer | 7 PrayerPoints | Prayer Lv.75 | Combat.AvoidanceChance(Bleed) +25.0%, Combat.AvoidanceChance(Burn) +25.0%, Combat.AvoidanceChance(Sting) +25.0%, Combat.AvoidanceChance(Poison) +25.0% |
| `MelvorBase:Radiance` | Radiance | CombatPrayer | 4 PrayerPoints | Prayer Lv.80, Astrology Lv.80, 占星观测 HydenObservation1 1 次 | Combat.FlatLight +10 |
| `MelvorBase:Rally` | Rally | CombatPrayer | 6 PrayerPoints | Prayer Lv.80 | Combat.MinHitBasedOnMaxHit +0.05, Combat.PercentAccuracyRating +10.0%, Combat.PercentEvasionRating +10.0% |
| `MelvorBase:Dispersion` | Dispersion | CombatPrayer | 7 PrayerPoints | Prayer Lv.82, Astrology Lv.82, 占星观测 HydenObservation1 1 次 | Combat.MinHitBasedOnMaxHit +0.04, Combat.DoubleWardDamageChance +12.0% |
| `MelvorBase:Awakening` | Awakening | CombatPrayer | 9 PrayerPoints | Prayer Lv.84 | Combat.AvoidanceChance(Sleep) +25.0% |
| `MelvorBase:Penance` | Penance | CombatPrayer | 7 PrayerPoints | Prayer Lv.85, Astrology Lv.85, 占星观测 HydenObservation1 1 次 | Combat.PercentMaxHit +6.0%, Combat.FlatCombatStatValue(Armour) -20 |
| `MelvorBase:Piety` | Piety | CombatPrayer | 9 PrayerPoints | Prayer Lv.87 | Combat.PercentMaxHit(Melee) +12.0%, Combat.FlatPowerRating(Melee,Normal) +420, Combat.FlatCombatStatValue(StabAttackBonus) +35, Combat.FlatCombatStatValue(SlashAttackBonus) +35, Combat.FlatCombatStatValue(BlockAttackBonus) +35, Combat.FlatCombatStatValue(CrushAttackBonus) +35 |
| `MelvorBase:Solstice` | Solstice | CombatPrayer | 4 PrayerPoints | Prayer Lv.88, Astrology Lv.88, 占星观测 HydenObservation1 1 次 | Combat.AvoidanceChance(Starblight) +40.0% |
| `MelvorBase:Rigour` | Rigour | CombatPrayer | 9 PrayerPoints | Prayer Lv.89 | Combat.PercentMaxHit(Ranged) +12.0%, Combat.FlatPowerRating(Ranged,Normal) +420, Combat.FlatCombatStatValue(AccurateAttackBonus) +35, Combat.FlatCombatStatValue(PowerfulAttackBonus) +35, Combat.FlatCombatStatValue(LongRangeAttackBonus) +35 |
| `MelvorBase:Augury` | Augury | CombatPrayer | 9 PrayerPoints | Prayer Lv.91 | Combat.PercentMaxHit(Magic) +12.0%, Combat.FlatPowerRating(Magic,Normal) +420, Combat.FlatCombatStatValue(OffensiveAttackBonus) +35, Combat.FlatCombatStatValue(DefensiveAttackBonus) +35 |
| `MelvorBase:Zenith` | Zenith | CombatPrayer | 6 PrayerPoints | Prayer Lv.92, Astrology Lv.92, 占星观测 HydenObservation1 1 次 | Combat.FlatCombatStatValue(Armour) +20 |
| `MelvorBase:Defiance` | Defiance | CombatPrayer | 6 PrayerPoints | Prayer Lv.94 | Combat.FlatProtectionRating(Normal) +90 |
| `MelvorBase:Inhibitance` | Inhibitance | CombatPrayer | 1 PrayerPoints | Prayer Lv.95 | Combat.AvoidanceChance(Melding) +1 |
| `MelvorBase:Revelation` | Revelation | CombatPrayer | 9 PrayerPoints | Prayer Lv.95, Astrology Lv.95, 占星观测 HydenObservation1 1 次 | Combat.FlatHitChance +7.0% |
| `MelvorBase:Faith` | Faith | CombatPrayer | 10 PrayerPoints | Prayer Lv.97 | Combat.FlatCriticalHitChance +10.0%, Combat.FlatCriticalHitMultiplier +25.0% |

## 战斗被动（Combat Passives）

| ID | 名称 | 效果 |
|---|---|---|
| `MelvorBase:Slime` | Slime | Effect:Rejuvenate@AtStartOfFight |
| `MelvorBase:Stinger` | Stinger | Effect:30% Sting@OnAttack |
| `MelvorBase:Ensnare` | Ensnare | Effect:25% Ensnared@OnAttack |
| `MelvorBase:Sharp` | Sharp | Effect:5% Bleed@OnAttack |
| `MelvorBase:Treant` | Treant | Effect:10% Stun@OnAttack |
| `MelvorBase:BurningBody` | Burning Body | Effect:30% Burn@OnAttack, Effect:30% Burn@WhenAttacked |
| `MelvorBase:Poisonous` | Poisonous | Combat.AvoidanceChance(Poison) +90.0%, Effect:50% Poison@OnAttack |
| `MelvorBase:Spider` | Spider | Effect:30% Poison@OnAttack, Effect:30% Ensnared@OnAttack |
| `MelvorBase:Wyvern` | Wyvern | Effect:5% Staggered@OnAttack, Effect:Guarded@WhenAttacked |
| `MelvorBase:Spirit` | Spirit | Effect:30% Evasive@WhenAttacked |
| `MelvorBase:Bleed25` | Bleed Strike | Effect:25% Bleed@OnAttack |
| `MelvorBase:Dragonscales` | Dragonscales | Combat.AvoidanceChance(Burn) +1 |
| `MelvorBase:Explosive` | Explosive | Effect:Explosive@OnDeath |
| `MelvorBase:SandCovered` | Sand Covered | Effect:Blind@WhenAttacked |
| `MelvorBase:BlackDragon` | Black Dragon | Combat.AvoidanceChance(Burn) +1, Effect:25% Scorch@WhenAttacked |
| `MelvorBase:RangedVulnerable` | Ranged Vulnerable | Combat.ImmunityFrom(Melee) +1, Combat.ImmunityFrom(Magic) +1 |
| `MelvorBase:Hivemind` | Hivemind | Effect:Hivemind@OnAttack |
| `MelvorBase:BloodCirculation` | Blood Circulation | Combat.AvoidanceChance(Bleed) +75.0%, Effect:25% Bleed@OnAttack |
| `MelvorBase:Petrify` | Petrify | Effect:15% Stun@AtStartOfFight |
| `MelvorBase:ShiftingSands` | Shifting Sands | Effect:10% Blinded@OnAttack, Effect:10% Exposed@OnAttack, Effect:10% Ensnared@OnAttack, Effect:10% Guarded@OnAttack |
| `MelvorBase:Hypnotic` | Hypnotic | Effect:10% Sleep@OnAttack |
| `MelvorBase:Sandstorm` | Sandstorm | Effect:Sandstorm@OnAttack, Effect:Blinded@OnAttack |
| `MelvorBase:Gemscales` | Gemscales | Combat.AvoidanceChance(Burn) +1 |
| `MelvorBase:StormWrapped` | Storm Wrapped | Effect:20% Stun@OnAttack, Effect:20% Stun@WhenAttacked |
| `MelvorBase:Rage` | Rage | Effect:Rage@WhenAttacked |
| `MelvorBase:Dracolith` | Dracolith | Combat.AvoidanceChance(Burn) +1, Effect:30% Burn@WhenAttacked |
| `MelvorBase:Desert` | Desert | Effect:DesertHeat@AtStartOfFight |
| `MelvorBase:RangedMagicImmunity` | Ranged and Magic Immunity | Combat.ImmunityFrom(Ranged) +1, Combat.ImmunityFrom(Magic) +1 |
| `MelvorBase:Starblighted` | Starblighted | Effect:10% Starblight@OnAttack |
| `MelvorBase:Windmaker` | Windmaker | Effect:25% Haste@WhenAttacked, Effect:25% Slowed@WhenAttacked |
| `MelvorBase:OverwhelmingStrength` | Overwhelming Strength | Combat.MinHitBasedOnMaxHit +0.3 |
| `MelvorBase:ThornBody` | Thorn Body | Combat.PercentAttackReflect +25.0% |
| `MelvorBase:ShockTrap` | Shock Trap | Effect:25% Stun@WhenAttacked, Effect:25% Ensnared@OnAttack |
| `MelvorBase:FleshMending` | FleshMending | Effect:FleshMending@AtStartOfFight, Effect:40% Bleed@OnAttack |
| `MelvorBase:DwarvenPride` | Dwarven Pride | Effect:DwarvenPride@WhenAttacked |
| `MelvorBase:SmokeBody` | Smoke Body | Effect:SmokeBody@WhenAttacked |
| `MelvorBase:InnerFlame` | Inner Flame | Effect:BurningFlame@OnAttack, Effect:50% Burn@OnAttack |
| `MelvorBase:AcidShambler` | Acid Shambler | Combat.EffectLifesteal(Poison) +1.0%, Combat.AvoidanceChance(Sting) +75.0%, Combat.AvoidanceChance(Poison) +75.0%, Effect:AcidBurn@OnAttack, Effect:15% AcidBurns@OnAttack |
| `MelvorBase:WaterDomain` | Water Domain | Effect:40% Slowed@OnAttack, Effect:40% Haste@OnAttack |
| `MelvorBase:Thornhide` | Thornhide | Combat.PercentAttackReflect +40.0% |
| `MelvorBase:PlagueTouch` | Plague Touch | Effect:PlagueTouch@OnAttack |
| `MelvorBase:MoonlightTouch` | Moonlight Touch | Effect:5% Starblighted@OnAttack, Effect:5% Sleep@OnAttack |
| `MelvorBase:CrimsonEyes` | Crimson Eyes | Combat.EffectLifesteal(Bleed) +1.0%, Combat.AvoidanceChance(Stun) +75.0%, Combat.AvoidanceChance(Sleep) +75.0%, Combat.AvoidanceChance(Bleed) +75.0%, Effect:15% Accurate@OnAttack, Effect:15% Evasive@OnAttack, Effect:15% Haste@OnAttack |
| `MelvorBase:MalformedBloodTitan` | Malformed Blood Titan | Combat.MinHitBasedOnMaxHit +0.3, Combat.EffectLifesteal(Bleed) +1.0%, Combat.AvoidanceChance(Stun) +75.0%, Combat.AvoidanceChance(Sleep) +75.0%, Combat.AvoidanceChance(Bleed) +75.0%, Effect:25% Exposed@OnAttack, Effect:Malformed@AtStartOfFight |
| `MelvorBase:SiltBurns` | Silt Burns | Effect:30% SiltBurns@OnAttack |
| `MelvorBase:WindRider` | Wind Rider | Effect:WindRider@OnAttack |
| `MelvorBase:Hopper` | Hopper | Effect:50% Haste@OnAttack, Effect:50% Evasive@OnAttack |
| `MelvorBase:Unwavering` | Unwavering | Combat.AvoidanceChance(Stun) +1, Combat.AvoidanceChance(Staggered) +1 |
| `MelvorBase:MeleeVulnerable` | Melee Vulnerable | Combat.ImmunityFrom(Ranged) +1, Combat.ImmunityFrom(Magic) +1 |
| `MelvorBase:MagicVulnerable` | Magic Vulnerable | Combat.ImmunityFrom(Melee) +1, Combat.ImmunityFrom(Ranged) +1 |
| `MelvorBase:CorruptingTouch` | Corrupting Touch | Effect:20% Blinded@OnAttack, Effect:20% Exposed@OnAttack, Effect:20% Slowed@OnAttack |

## 屠魔大师（Slayer Masters）

| ID | 名称 | 基础任务数 | 刷新费用 | 区域 | 解锁需求 |
|---|---|---|---|---|---|
| `MelvorBase:Kuren` | Kuren | 15 | 250 Slayer Coins | GolbinForest, CorruptedFarmlands |  |
| `MelvorBase:Allevia` | Allevia | 25 | 750 Slayer Coins | SlimeForest | Slayer Lv.10 |
| `MelvorBase:Satsgar` | Satsgar | 35 | 1500 Slayer Coins | GreenMangroves | Slayer Lv.20 |
| `MelvorBase:Fells` | Fells | 45 | 2500 Slayer Coins | StingingNest, ToxicBog | Slayer Lv.30 |
| `MelvorBase:Galan` | Galan | 55 | 3500 Slayer Coins | ToweringDivide | Slayer Lv.40 |
| `MelvorBase:Hans` | Hans | 65 | 5000 Slayer Coins | DragonsPass, BlackstoneBasin | Slayer Lv.50 |
| `MelvorBase:Feriken` | Feriken | 80 | 7500 Slayer Coins | DesertPlains, GlowingDepths | Slayer Lv.60 |
| `MelvorBase:Telbran` | Telbran | 90 | 10000 Slayer Coins | GemstonePinnacles, WindyPlains | Slayer Lv.75 |
| `MelvorBase:Mariabelle` | Mariabelle | 110 | 15000 Slayer Coins | Bloodlands | Slayer Lv.90 |
| `MelvorBase:Zaos` | Zaos | 125 | 25000 Slayer Coins | ShipwreckIsles, DrownedAbyss | Slayer Lv.95 |
