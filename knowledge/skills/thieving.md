# Thieving（偷窃）

> 实体 ID：`MelvorBase:Thieving` | 组件：`Action` | 目标：44 | 干扰装置：36
> **死亡风险提醒**：偷窃失败会承受 `Damage` 伤害（Max Hit）并进入眩晕！规划时务必对比当前 Max HP 与 Auto-Eat 阈值，必要时开启 `safety.proactive_eat: true`。

## 偷窃目标（Targets）

| ID | 名称 | 类型 | 地点 | 等级 | 经验 | 间隔(s) | 阶段 | 警觉/最大伤害 | 金币 | 战利品 |
|---|---|---|---|---|---|---|---|---|---|---|
| `MelvorBase:Citizen` | Citizen | NPC | LowtownDistrict | 1 | 7 | 3.0 | 1 | 32/25 | 3-12 | C:Stone,Bread R:Lemon,Silver Topaz Ring |
| `MelvorBase:Thug` | Thug | NPC | LowtownDistrict | 5 | 9 | 3.0 | 1 | 40/32 | 3-13 | C:Leather Boots,Leather Vambraces,Leather Cowl,Leather Chaps… R:Silver Bar,Silver Topaz Amulet,Balaclava |
| `MelvorBase:LockedThugChest` | Locked Thug Chest | Chest | LowtownDistrict | 10 | 38 | 8.0 | 1 | 203/45 | 4-16 | C:Uncut Topaz,Silver Bar,Iron Dagger,Hard Leather Boots… R:Hard Leather Cowl,Gold Topaz Ring,Thug Armband,Thug Chest Key Half (b) |
| `MelvorBase:CookingStall` | Cooking Stall | Stall | SeashadePort | 12 | 10 | 6.0 | 1 | 60/37 | 0-0 | C:Wheat,Bread,Flour,Milk… |
| `MelvorBase:ThugChief` | Thug Chief | NPC | LowtownDistrict | 15 | 13 | 3.0 | 1 | 120/52 | 5-21 | C:Copper Gloves,Copper Helmet,Copper Mallet,Copper Platebody… R:Iron Mallet,Thug Chief Ring,Thug Chest Key Half (a) |
| `MelvorBase:Craftsman` | Craftsman | NPC | SeashadePort | 17 | 14 | 3.0 | 1 | 124/57 | 6-24 | C:Clay,Bucket of Sand,Bucket of Water,Pack of Vials… R:Unpowered Orb,Empty Lantern,Craftman's Monocle |
| `MelvorBase:Fisherman` | Fisherman | NPC | SeashadePort | 20 | 17 | 3.0 | 1 | 177/62 | 6-28 | C:Basic Bait,Raw Shrimp,Raw Sardine,Raw Herring… R:Raw Salmon,Raw Lobster,Fisherman's Raincoat |
| `MelvorBase:Farmer` | Farmer | NPC | FarmersMarket | 25 | 19 | 3.0 | 1 | 185/72 | 7-38 | C:Potato,Onion,Lettuce,Wheat… R:Corn,Straw Hat,Rancher's Chest Key Half (a) |
| `MelvorBase:WizardScholar` | Wizard Scholar | NPC | MageTower | 28 | 20 | 3.0 | 1 | 189/80 | 8-44 | C:Air Rune,Water Rune,Mind Rune,Air Staff… R:Water Wizard Boots,Air Rune,Water Rune,Lost Sibling's Wand (c) |
| `MelvorBase:Chef` | Chef | NPC | SeashadePort | 30 | 22 | 3.0 | 1 | 238/82 | 8-49 | C:Bread,Beef,Chicken Sandwich,Banana Pancake… R:Apple Pie,Salmon Sushi,Chef's Hat |
| `MelvorBase:CapitalGuard` | Capital Guard | NPC | Quests | 32 | 17 | 3.0 | 1 | 414/100 | 11-85 | R:Confiscated Visitor Pass |
| `MelvorBase:Bandit` | Bandit | NPC | BanditEncampment | 33 | 22 | 3.0 | 1 | 243/90 | 9-57 | C:Oak Bow,Studded Leather Shield,Chainmail Cowl,Steel Crossbow… R:Mithril 2H Crossbow,Chainmail Chaps,Bandit Gloves |
| `MelvorBase:LockedRanchersChest` | Locked Rancher's Chest | Chest | FarmersMarket | 33 | 74 | 8.0 | 1 | 480/97 | 9-57 | C:Feathers,Cowhide,Wool,Silk… R:Elk Hide,Elk Antler,Rancher's Belt,Rancher's Chest Key Half (b) |
| `MelvorBase:MarketSeedStall` | Market Seed Stall | Stall | FarmersMarket | 35 | 20 | 6.0 | 1 | 164/67 | 0-0 | C:Potato Seed,Onion Seed,Lettuce Seed,Wheat Seed… R:Banana Tree Seed,Apple Tree Seed,Cherry Tree Seed |
| `MelvorBase:Astrologer` | Astrologer | NPC | MageTower | 36 | 25 | 3.0 | 1 | 248/95 | 10-66 | C:Stardust,Magic Dust,Moonlight Minnow,Earth Rune… R:Astral Rune,Golden Stardust,Astrolabe |
| `MelvorBase:Herbalist` | Herbalist | NPC | FarmersMarket | 38 | 25 | 3.0 | 1 | 251/100 | 10-72 | C:Woodcutting Potion P1-A,Fishing Potion P1-A,Mining Potion P1-A,Woodcutting Potion P2-A… R:Sporlyle Herb Seed,Mortar and Pestle |
| `MelvorBase:BanditFletcher` | Bandit Fletcher | NPC | BanditEncampment | 42 | 30 | 3.0 | 1 | 349/107 | 11-85 | C:Iron Arrows,Steel Arrows,Mithril Arrows,Adamant Arrows… R:Maple Bow,Rune Javelin,Fletcher's Vambrace |
| `MelvorBase:Runecrafter` | Runecrafter | NPC | MageTower | 47 | 35 | 3.0 | 1 | 357/117 | 12-103 | C:Earth Rune,Mind Rune,Fire Rune,Chaos Rune… R:Air Rune,Water Rune,Earth Rune,Fire Rune… |
| `MelvorBase:AbyssalVaultDoor` | Abyssal Vault Door | Chest | IvoryAthenaeum | 50 | 137 | 8.0 | 1 | 1100/189 | 11-85 | C:Maple Log,Adamantite Bar,Fire Rune,Decay Rune… |
| `MelvorBase:Archivist` | Archivist | NPC | IvoryAthenaeum | 50 | 48 | 3.0 | 1 | 550/140 | 11-85 | C:Air Rune,Mind Rune,Unpowered Orb,Death Rune… R:Ivory Athenaeum Key |
| `MelvorBase:BanditWoodcutter` | Bandit Woodcutter | NPC | BanditEncampment | 50 | 41 | 3.0 | 1 | 454/147 | 12-115 | C:Stick,Normal Log,Oak Log,Willow Log… R:Bird Nest,Eagle Nest,Yew Log,Woodcutter's Gloves… |
| `MelvorBase:ForbiddenLibrary` | Forbidden Library | Heist | MageTower | 50 | 1213 | 4.0 | 10 | 1420/177 | 29-173 | C:Body Rune,Death Rune,Decay Rune,Fire Battlestaff… Fin:Fire Battlewand,Earth Battlestaff,Mystic Air Wand,Mystic Water Staff… |
| `MelvorBase:LowerFloors` | Lower Floors | Heist | IvoryAthenaeum | 50 | 4000 | 3.0 | 30 | 1420/177 | 11-85 | C:Bread,Lockpick,Adamant Helmet,Mud Wizard Hat… Fin:Map of Lower Floors,Abyssal Vault Key Mould |
| `MelvorBase:Blacksmith` | Blacksmith | NPC | CapitalMarketplace | 53 | 42 | 3.0 | 1 | 458/156 | 13-129 | C:Copper Helmet,Copper Dagger,Iron Sword,Iron Helmet… R:Adamant 2H Sword,Adamant Helmet,Blacksmith's Tongs |
| `MelvorBase:Wizard` | Wizard | NPC | MageTower | 53 | 42 | 3.0 | 1 | 458/156 | 13-129 | C:Chaos Rune,Body Rune,Death Rune,Air Battlewand… R:Dust Wizard Robe,Decay Rune,Mystify Wand |
| `MelvorBase:CraftingStall` | Crafting Stall | Stall | CapitalMarketplace | 55 | 39 | 6.0 | 1 | 339/111 | 0-0 | C:Leather,Wool,Silk,String… |
| `MelvorBase:BanditLeader` | Bandit Leader | NPC | BanditEncampment | 57 | 47 | 3.0 | 1 | 465/165 | 14-146 | C:Steel Arrows,Mithril Arrows,Adamant Arrows,Rune Arrows… R:Hard Elk Leather Boots,Studded Elk Leather Vambraces,Bandit Bow |
| `MelvorBase:StolenGoods` | Stolen Goods | Heist | BanditEncampment | 60 | 2515 | 4.0 | 15 | 1870/207 | 34-242 | C:Topaz Bolts,Lockpick,Sapphire Bolts,Ruby Bolts… Fin:Hard Elk Leather Vambraces,Hard Elk Leather Boots,Hard Elk Leather Cowl,Hard Elk Leather Shield… |
| `MelvorBase:Miner` | Miner | NPC | KeltestaMiningTown | 61 | 54 | 3.0 | 1 | 594/174 | 15-166 | C:Stone,Copper Ore,Iron Ore,Coal… R:Runite Ore,Dawnsteel Ore,Miner's Helmet,Miner's Boots |
| `MelvorBase:LockedBankChest` | Locked Bank Chest | Chest | CapitalMarketplace | 63 | 187 | 8.0 | 1 | 1247/198 | 15-177 | C:Topaz,Sapphire,Silver Bar,Gold Bar R:Diamond,Jewelled Necklace,Bank Box,Bank Chest Key Half (b) |
| `MelvorBase:CapitalCitizen` | Capital Citizen | NPC | CapitalMarketplace | 65 | 61 | 3.0 | 1 | 600/183 | 15-187 | C:Silver Bar,Silver Topaz Ring,Silver Topaz Amulet,Silver Sapphire Ring… R:Silver Emerald Ring,Silver Diamond Ring,Commoner Shoes,Bank Chest Key Half (a) |
| `MelvorBase:StoneMason` | Stone Mason | NPC | KeltestaMiningTown | 66 | 62 | 3.0 | 1 | 602/186 | 16-193 | C:Stone,Clay,Blackstone,Blackstone Powder… R:Uncut Emerald,Geode,Stone,Prized Stone (c) |
| `MelvorBase:CapitalSeedStall` | Capital Seed Stall | Stall | CapitalMarketplace | 70 | 57 | 6.0 | 1 | 583/132 | 0-0 | C:Corn Seed,Watermelon Seed,Snape Grass Seed,Tomato Seed… R:Peach Tree Seed,Orange Tree Seed,Mango Tree Seed |
| `MelvorBase:DeepMine` | Deep Mine | Heist | KeltestaMiningTown | 70 | 2364 | 4.0 | 15 | 2420/237 | 38-323 | C:Silver Ore,Rune Essence,Pure Essence,Coal… Fin:Uncut Diamond,Uncut Jadestone,Diamond,Jadestone… |
| `MelvorBase:Carpenter` | Carpenter | NPC | KeltestaMiningTown | 72 | 47 | 3.0 | 1 | 765/201 | 17-227 | C:Normal Log,Teak Log,Mahogany Log,Magic Log… R:Hard Oak Log,Redwood Log,Blessed Log,Keltesta Top… |
| `MelvorBase:PalaceCitizen` | Palace Citizen | NPC | DesertPalace | 80 | 53 | 3.0 | 1 | 946/255 | 18-278 | C:Gold Bar,Gold Topaz Ring,Gold Topaz Amulet,Gold Ruby Ring… R:Gold Diamond Ring,Gold Diamond Amulet,Fancy Top |
| `MelvorBase:OreStall` | Ore Stall | Stall | KeltestaMiningTown | 85 | 71 | 6.0 | 1 | 739/182 | 0-0 | C:Copper Ore,Iron Ore,Coal,Silver Ore… |
| `MelvorBase:PalaceGuard` | Palace Guard | NPC | DesertPalace | 89 | 83 | 3.0 | 1 | 960/283 | 20-341 | C:Sugar,Lockpick,Adamant Scimitar,Adamant Gloves… R:Dragon Gloves,Dragon Scimitar,Palace Scimitar |
| `MelvorBase:LockedBeastChest` | Locked Beast Chest | Chest | GolCamp | 90 | 379 | 8.0 | 1 | 2370/315 | 20-349 | C:Striped Hyena Hide,Wolf Fur,Scabjaw Beast Horn,Blood Hawk Talon… R:Caribou Hide,Caribou Antler,Beastcrafter's Knife,Map to Torag Grounds… |
| `MelvorBase:GemStall` | Gem Stall | Stall | DesertPalace | 92 | 76 | 6.0 | 1 | 873/192 | 0-0 | C:Uncut Topaz,Uncut Sapphire,Uncut Ruby,Uncut Emerald… |
| `MelvorBase:PalaceBattlemage` | Palace Battlemage | NPC | DesertPalace | 92 | 112 | 3.0 | 1 | 1118/290 | 21-364 | C:Earth Rune,Air Rune,Water Rune,Decay Rune… R:Elemental Wizard Hat,Earth Fury Wand,Palace Wand |
| `MelvorBase:PalaceVault` | Palace Vault | Heist | DesertPalace | 92 | 5152 | 4.0 | 25 | 3580/353 | 49-546 | C:Emerald,Diamond,Gold Emerald Ring,Gold Emerald Amulet… Fin:Gold Jadestone Amulet,Winged Boots,Aphiros Medallion |
| `MelvorBase:Hunter` | Hunter | NPC | GolCamp | 94 | 87 | 3.0 | 1 | 1122/297 | 21-379 | C:Basic Snare,Lockpick,Basic Small Bird Catcher,Basic Net… R:Fortified String,Retracker Kit,Beast Chest Key Half (a) |
| `MelvorBase:Chieftain` | Chieftain | NPC | GolCamp | 97 | 94 | 3.0 | 1 | 1126/304 | 22-403 | C:Black Fang Arrow,Black Fang Bolts,Dragon Bone Arrow,Dragon Bone Bolts… R:Spectre Amulet,Beastslayer Helmet IV,Beastslayer Gloves |

## 干扰装置（Thieving Distractions）

| ID | 名称 | 加成 | 需求 |
|---|---|---|---|
| `MelvorBase:PebbleSling` | Pebble Sling | Thieving.PercentStunInterval -5.0% | Shop:Pebble Sling |
| `MelvorBase:Mischief` | Mischief | Thieving.StunAvoidanceChance +5.0% | Agility Lv.10 |
| `MelvorBase:GoldRingsonaString` | Gold Rings on a String | Thieving.PercentPerception -5.0% | Shop:Gold Rings on a String |
| `MelvorBase:BaitScattering` | Bait Scattering | Thieving.PercentStunInterval -5.0% | Shop:Bait Scattering |
| `MelvorBase:TangledNetting` | Tangled Netting | Thieving.StunAvoidanceChance +5.0% | Attack Lv.15 |
| `MelvorBase:RareCatch` | Rare Catch | Thieving.PercentPerception -5.0% | BankItemFound: 1× Rusty Ancient Dagger |
| `MelvorBase:RottenFishPanic` | Rotten Fish Panic | Thieving.PercentInterval -5.0% | Shop:Rotten Fish Panic |
| `MelvorBase:BeeFree` | Bee Free | Thieving.PercentStunInterval -5.0% | Shop:Bee Free |
| `MelvorBase:StinkyFertilizer` | Stinky Fertiliser | Thieving.StunAvoidanceChance +5.0% | Shop:Stinky Fertiliser |
| `MelvorBase:BringTheExpert` | Bring the Expert | Thieving.PercentPerception -5.0% | Firemaking Lv.25 |
| `MelvorBase:PeculiarTool` | Peculiar Tool | Thieving.PercentInterval -5.0% | BankItemFound: 1× Farmer's Scythe |
| `MelvorBase:FlyingBooks` | Flying Books | Thieving.PercentStunInterval -5.0% | Shop:Flying Books |
| `MelvorBase:UnstableElements` | Unstable Elements | Thieving.StunAvoidanceChance +5.0% | Shop:Unstable Elements |
| `MelvorBase:FakeWizard` | Fake Wizard | Thieving.PercentPerception -5.0% | Magic Lv.40 |
| `MelvorBase:HolyDistraction` | Holy Distraction | Thieving.PercentInterval -5.0% | FiremakingItemSpent: 50× Blessed Log |
| `MelvorBase:SmallFire` | Small Fire | Thieving.PercentStunInterval -5.0% | Firemaking Lv.55 |
| `MelvorBase:FakeArrows` | Fake Arrows | Thieving.StunAvoidanceChance +5.0% | Shop:Fake Arrows |
| `MelvorBase:TaintedWine` | Tainted Wine | Thieving.PercentPerception -5.0% | Shop:Tainted Wine |
| `MelvorBase:DistractingArchery` | Distracting Archery | Thieving.PercentInterval -5.0% | Ranged Lv.50 |
| `MelvorBase:RuneMarbles` | Rune Marbles | Thieving.PercentStunInterval -5.0% | Shop:Rune Marbles |
| `MelvorBase:SleightofHand` | Sleight of Hand | Thieving.StunAvoidanceChance +5.0% | Agility Lv.65 |
| `MelvorBase:RareFind` | Rare Find | Thieving.PercentPerception -5.0% | Shop:Rare Find |
| `MelvorBase:Blockade` | Blockade | Thieving.PercentInterval -5.0% | Defence Lv.65 |
| `MelvorBase:BakedGoods` | Baked Goods | Thieving.PercentStunInterval -5.0% | Shop:Baked Goods |
| `MelvorBase:BlockedPassage` | Blocked Passage | Thieving.StunAvoidanceChance +5.0% | Strength Lv.65 |
| `MelvorBase:RarePickaxe` | Rare Pickaxe | Thieving.PercentInterval -5.0% | BankItemFound: 1× Stoner's Pickaxe (Damaged) |
| `MelvorBase:Sandstorm` | Sandstorm | Thieving.PercentPerception -5.0% | ToolbeltItemEquipped({'Item': 'SandstormRing', 'Quantity': 1}) |
| `MelvorBase:OrnamentalDragonSpear` | Ornamental Dragon Spear | Thieving.StunAvoidanceChance +5.0% | Shop:Ornamental Dragon Spear |
| `MelvorBase:SlimeGetaway` | Slime Getaway | Thieving.PercentInterval -5.0% | Shop:Slime Getaway |
| `MelvorBase:CoalMiner` | Coal Miner | Thieving.PercentPerception -5.0% | MiningItemGained: 20,000× Coal |
| `MelvorBase:SandPitfall` | Sand Pitfall | Thieving.PercentStunInterval -5.0% | Hunting Lv.75 |
| `MelvorBase:RappelGetaway` | Rappel Getaway | Thieving.StunAvoidanceChance +5.0% | Agility Lv.82, 敏捷技巧 Rappelling Lv.25 |
| `MelvorBase:DesertMerchant` | Desert Merchant | Thieving.PercentInterval -5.0% | Shop:Desert Merchant |
| `MelvorBase:BruteForce` | Brute Force | Thieving.PercentStunInterval -5.0% | Strength Lv.80 |
| `MelvorBase:VeteranHunter` | Veteran Hunter | Thieving.PercentPerception -5.0% | HuntingAnimalStatistic({'Value': 25, 'Statistic': 'HuntingAnimalTrapped', 'Animal': 'GarTorag'}) |
| `MelvorBase:JungleMedicine` | Jungle Medicine | Thieving.PercentInterval -5.0% | Shop:Jungle Medicine |
