# Ranching（牧场，被动技能）

> 实体 ID：`MelvorBase:Ranching` | 动物：20 | 牧地：15 | 围栏：53 | 围栏升级：4 | 变体：165
> 操控提示：购买牧地 `ranching_buy_land` → 建造/升级围栏 `ranching_buy_enclosure` / `ranching_upgrade_enclosure` → 购买围栏升级 `ranching_buy_enclosure_upgrade` → 购入动物 `ranching_buy_animal` → 日常照料 `ranching_maintain`。

## 牧场动物（Animals）

| ID | 名称 | 等级 | 经验 | 购入费用 | 饲料 | 产出周期(min) | 产物 |
|---|---|---|---|---|---|---|---|
| `MelvorBase:Sheep` | Sheep | 1 | 34 | 13,000 Gold Pieces |  | 60.0 | 4× Wool, 2× Raw Meat, 2× Fertiliser |
| `MelvorBase:Chicken` | Chicken | 5 | 31 | 6,000 Gold Pieces | 10× Grain | 60.0 | 2× Egg, 4× Feathers, Raw Chicken, Fertiliser |
| `MelvorBase:Cow` | Cow | 15 | 37 | 24,000 Gold Pieces |  | 60.0 | 3× Milk, 2× Cowhide, 2× Raw Beef, 3× Fertiliser |
| `MelvorBase:Bee` | Bee | 25 | 6 | 2,000 Gold Pieces | 2× Ambervine Leaf | 60.0 | Honey, 2× Beeswax |
| `MelvorBase:Pig` | Pig | 35 | 40 | 3,000 Gold Pieces | 30× Grain | 60.0 | 6× Raw Meat, 2× Fertiliser |
| `MelvorBase:Silkworm` | Silkworm | 45 | 8 | 1,000 Gold Pieces | 2× Ambervine Leaf | 60.0 | 3× Silk |
| `MelvorBase:Elk` | Elk | 55 | 52 | 100,000 Gold Pieces |  | 60.0 | Elk Hide, Elk Antler, 2× Raw Meat, 3× Fertiliser |
| `MelvorBase:Mealworm` | Mealworm | 60 | 8 | 1,000 Gold Pieces | 2× Spikemoss Leaf | 60.0 | 2× Mealworm |
| `MelvorBase:Wolf` | Wolf | 70 | 68 | 63,000 Gold Pieces | 4× Raw Meat | 60.0 | 2× Wolf Fang, Wolf Fur |
| `MelvorBase:GreenDragon` | Green Dragon | 75 | 116 | 255,000 Gold Pieces | 10× Raw Meat | 60.0 | 4× Green Dragonhide, 2× Small Green Dragonscale |
| `MelvorBase:BlueDragon` | Blue Dragon | 78 | 120 | 420,000 Gold Pieces | 10× Raw Meat | 60.0 | 4× Blue Dragonhide, 2× Small Blue Dragonscale |
| `MelvorBase:Caribou` | Caribou | 80 | 76 | 460,000 Gold Pieces |  | 60.0 | Caribou Hide, 2× Caribou Antler, 3× Raw Meat, 4× Fertiliser |
| `MelvorBase:RedDragon` | Red Dragon | 82 | 124 | 590,000 Gold Pieces | 10× Raw Meat | 60.0 | 4× Red Dragonhide, 2× Small Red Dragonscale |
| `MelvorBase:BlackDragon` | Black Dragon | 86 | 127 | 1,470,000 Gold Pieces | 10× Raw Meat | 60.0 | 4× Black Dragonhide, 2× Small Black Dragonscale |
| `MelvorBase:TopazGolem` | Topaz Golem | 92 | 138 | 1,000,000 Gold Pieces | Geode Dust | 60.0 | 2× Uncut Topaz, 4× Gemstone Fragment |
| `MelvorBase:SapphireGolem` | Sapphire Golem | 93 | 146 | 1,100,000 Gold Pieces | Geode Dust | 60.0 | 2× Uncut Sapphire, 4× Gemstone Fragment |
| `MelvorBase:RubyGolem` | Ruby Golem | 94 | 154 | 1,135,000 Gold Pieces | Geode Dust | 60.0 | 2× Uncut Ruby, 4× Gemstone Fragment |
| `MelvorBase:EmeraldGolem` | Emerald Golem | 95 | 162 | 1,225,000 Gold Pieces | Geode Dust | 60.0 | 2× Uncut Emerald, 4× Gemstone Fragment |
| `MelvorBase:DiamondGolem` | Diamond Golem | 96 | 170 | 1,850,000 Gold Pieces | Geode Dust | 60.0 | 2× Uncut Diamond, 4× Gemstone Fragment |
| `MelvorBase:JadestoneGolem` | Jadestone Golem | 98 | 178 | 2,160,000 Gold Pieces | Geode Dust | 60.0 | 2× Uncut Jadestone, 4× Gemstone Fragment |

## 牧地（Ranching Lands）

| ID | 名称 | 解锁费用 | 需求 |
|---|---|---|---|
| `MelvorBase:Land1` | Land 1 | 5,000 Gold Pieces | Ranching Lv.1 |
| `MelvorBase:Land2` | Land 2 | 35,000 Gold Pieces | Ranching Lv.5 |
| `MelvorBase:Land3` | Land 3 | 125,000 Gold Pieces | Ranching Lv.10 |
| `MelvorBase:Land4` | Land 4 | 250,000 Gold Pieces | Ranching Lv.15 |
| `MelvorBase:Land5` | Land 5 | 400,000 Gold Pieces | Ranching Lv.20 |
| `MelvorBase:Land6` | Land 6 | 1,000,000 Gold Pieces | Ranching Lv.30 |
| `MelvorBase:Land7` | Land 7 | 1,500,000 Gold Pieces | Ranching Lv.40 |
| `MelvorBase:Land8` | Land 8 | 2,500,000 Gold Pieces | Ranching Lv.50 |
| `MelvorBase:Land9` | Land 9 | 4,500,000 Gold Pieces | Ranching Lv.60 |
| `MelvorBase:Land10` | Land 10 | 8,500,000 Gold Pieces | Ranching Lv.70 |
| `MelvorBase:Land11` | Land 11 | 12,000,000 Gold Pieces | Ranching Lv.75 |
| `MelvorBase:Land12` | Land 12 | 18,000,000 Gold Pieces | Ranching Lv.80 |
| `MelvorBase:Land13` | Land 13 | 25,000,000 Gold Pieces | Ranching Lv.85 |
| `MelvorBase:Land14` | Land 14 | 35,000,000 Gold Pieces | Ranching Lv.90 |
| `MelvorBase:Land15` | Land 15 | 45,000,000 Gold Pieces | Ranching Lv.95 |

## 围栏（Enclosures）

| ID | 名称 | 容量 | 适配动物 | 建造费用 | 需求 |
|---|---|---|---|---|---|
| `MelvorBase:ChickenCoopI` | Chicken Coop I | 2 | Chicken | 250× Normal Log | Ranching Lv.5, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopII` | Chicken Coop II | 3 | Chicken | 350× Normal Log | Ranching Lv.8, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopIII` | Chicken Coop III | 4 | Chicken | 500× Oak Log | Ranching Lv.15, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopIV` | Chicken Coop IV | 6 | Chicken | 500× Willow Log | Ranching Lv.25, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopV` | Chicken Coop V | 8 | Chicken | 500× Teak Log | Ranching Lv.35, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopVI` | Chicken Coop VI | 10 | Chicken | 625× Maple Log, 40× Adamantite Bar | Ranching Lv.45, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopVII` | Chicken Coop VII | 12 | Chicken | 1250× Mahogany Log, 75× Runite Bar | Ranching Lv.55, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopVIII` | Chicken Coop VIII | 15 | Chicken | 1250× Yew Log, 100× Dawnsteel Bar | Ranching Lv.65, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopIX` | Chicken Coop IX | 18 | Chicken | 1500× Magic Log, 150× Dawnsteel Bar | Ranching Lv.75, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopX` | Chicken Coop X | 20 | Chicken | 2000× Hard Oak Log, 200× Dragonite Bar | Ranching Lv.85, Shop:The Grain Mill |
| `MelvorBase:ChickenCoopXI` | Chicken Coop XI | 22 | Chicken | 2500× Redwood Log, 250× Dragonite Bar | Ranching Lv.92, Shop:The Grain Mill |
| `MelvorBase:CowSheepEnclosureI` | Cows & Sheep Pasture I | 2 | Sheep, Cow | 200× Normal Log | Ranching Lv.1 |
| `MelvorBase:CowSheepEnclosureII` | Cows & Sheep Pasture II | 3 | Sheep, Cow | 300× Normal Log | Ranching Lv.2 |
| `MelvorBase:CowSheepEnclosureIII` | Cows & Sheep Pasture III | 4 | Sheep, Cow | 750× Oak Log | Ranching Lv.10 |
| `MelvorBase:CowSheepEnclosureIV` | Cows & Sheep Pasture IV | 5 | Sheep, Cow | 750× Willow Log | Ranching Lv.25 |
| `MelvorBase:CowSheepEnclosureV` | Cows & Sheep Pasture V | 6 | Sheep, Cow | 750× Teak Log | Ranching Lv.35 |
| `MelvorBase:CowSheepEnclosureVI` | Cows & Sheep Pasture VI | 8 | Sheep, Cow | 750× Maple Log, 100× Adamantite Bar | Ranching Lv.45 |
| `MelvorBase:CowSheepEnclosureVII` | Cows & Sheep Pasture VII | 10 | Sheep, Cow | 1250× Mahogany Log, 125× Runite Bar | Ranching Lv.55 |
| `MelvorBase:CowSheepEnclosureVIII` | Cows & Sheep Pasture VIII | 12 | Sheep, Cow | 1500× Yew Log, 200× Dawnsteel Bar | Ranching Lv.65 |
| `MelvorBase:CowSheepEnclosureIX` | Cows & Sheep Pasture IX | 14 | Sheep, Cow | 2000× Magic Log, 350× Dawnsteel Bar | Ranching Lv.75 |
| `MelvorBase:CowSheepEnclosureX` | Cows & Sheep Pasture X | 16 | Sheep, Cow | 2500× Hard Oak Log, 450× Dragonite Bar | Ranching Lv.85 |
| `MelvorBase:CowSheepEnclosureXI` | Cows & Sheep Pasture XI | 18 | Sheep, Cow | 3000× Redwood Log, 625× Dragonite Bar | Ranching Lv.94 |
| `MelvorBase:PigEnclosureI` | Pig Pen I | 3 | Pig | 750× Willow Log | Ranching Lv.35, Shop:The Grain Mill |
| `MelvorBase:PigEnclosureII` | Pig Pen II | 6 | Pig | 750× Teak Log | Ranching Lv.40, Shop:The Grain Mill |
| `MelvorBase:PigEnclosureIII` | Pig Pen III | 10 | Pig | 750× Maple Log, 175× Adamantite Bar | Ranching Lv.50, Shop:The Grain Mill |
| `MelvorBase:PigEnclosureIV` | Pig Pen IV | 12 | Pig | 1250× Yew Log, 350× Runite Bar | Ranching Lv.65, Shop:The Grain Mill |
| `MelvorBase:PigEnclosureV` | Pig Pen V | 15 | Pig | 2000× Magic Log, 625× Dawnsteel Bar | Ranching Lv.80, Shop:The Grain Mill |
| `MelvorBase:PigEnclosureVI` | Pig Pen VI | 18 | Pig | 3000× Redwood Log, 1000× Dawnsteel Bar | Ranching Lv.93, Shop:The Grain Mill |
| `MelvorBase:BeeEnclosureI` | Bee Box I | 10 | Bee | 500× Willow Log | Ranching Lv.25 |
| `MelvorBase:BeeEnclosureII` | Bee Box II | 30 | Bee | 1250× Mahogany Log | Ranching Lv.50 |
| `MelvorBase:BeeEnclosureIII` | Bee Box III | 50 | Bee | 2000× Magic Log | Ranching Lv.75 |
| `MelvorBase:BeeEnclosureIV` | Bee Box IV | 70 | Bee | 3000× Redwood Log | Ranching Lv.95 |
| `MelvorBase:WormEnclosureI` | Worm Cabinet I | 5 | Silkworm, Mealworm | 750× Maple Log | Ranching Lv.45 |
| `MelvorBase:WormEnclosureII` | Worm Cabinet II | 15 | Silkworm, Mealworm | 1500× Yew Log | Ranching Lv.66 |
| `MelvorBase:WormEnclosureIII` | Worm Cabinet III | 22 | Silkworm, Mealworm | 2250× Magic Log | Ranching Lv.75 |
| `MelvorBase:WormEnclosureIV` | Worm Cabinet IV | 30 | Silkworm, Mealworm | 3000× Redwood Log | Ranching Lv.96 |
| `MelvorBase:ElkEnclosureI` | Elk Enclosure I | 2 | Elk, Caribou | 1500× Mahogany Log, 150× Adamantite Bar | Ranching Lv.55, 狩猎捕获物种 TameElk ≥ 1 |
| `MelvorBase:ElkEnclosureII` | Elk Enclosure II | 4 | Elk, Caribou | 2250× Yew Log, 175× Runite Bar | Ranching Lv.65, 狩猎捕获物种 TameElk ≥ 1 |
| `MelvorBase:ElkEnclosureIII` | Elk Enclosure III | 6 | Elk, Caribou | 3000× Magic Log, 300× Dawnsteel Bar | Ranching Lv.75, 狩猎捕获物种 TameElk ≥ 1 |
| `MelvorBase:ElkEnclosureIV` | Elk Enclosure IV | 8 | Elk, Caribou | 3500× Hard Oak Log, 300× Dragonite Bar | Ranching Lv.85, 狩猎捕获物种 TameElk ≥ 1 |
| `MelvorBase:ElkEnclosureV` | Elk Enclosure V | 12 | Elk, Caribou | 4000× Redwood Log, 500× Dragonite Bar | Ranching Lv.95, 狩猎捕获物种 TameElk ≥ 1 |
| `MelvorBase:WolfEnclosureI` | Wolf Den I | 3 | Wolf | 500× Yew Log, 200× Runite Bar | Ranching Lv.70, 击杀 1× Wolf |
| `MelvorBase:WolfEnclosureII` | Wolf Den II | 5 | Wolf | 1000× Magic Log, 350× Dawnsteel Bar | Ranching Lv.77, 击杀 1× Wolf |
| `MelvorBase:WolfEnclosureIII` | Wolf Den III | 8 | Wolf | 1500× Hard Oak Log, 500× Dragonite Bar | Ranching Lv.85, 击杀 1× Wolf |
| `MelvorBase:WolfEnclosureIV` | Wolf Den IV | 12 | Wolf | 2000× Redwood Log, 750× Dragonite Bar | Ranching Lv.97, 击杀 1× Wolf |
| `MelvorBase:DragonEnclosureI` | Dragon Lair I | 2 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 150× Stone, 500× Runite Bar, 250× Ruby | Ranching Lv.75, 击杀 1× Green Dragon |
| `MelvorBase:DragonEnclosureII` | Dragon Lair II | 3 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 300× Stone, 750× Dawnsteel Bar, 300× Emerald | Ranching Lv.82 |
| `MelvorBase:DragonEnclosureIII` | Dragon Lair III | 4 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 500× Stone, 800× Dragonite Bar, 750× Diamond | Ranching Lv.88, 击杀 1× Green Dragon |
| `MelvorBase:DragonEnclosureIV` | Dragon Lair IV | 5 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 1000× Stone, 1250× Dragonite Bar, 1250× Jadestone | Ranching Lv.96, 击杀 1× Green Dragon |
| `MelvorBase:GolemEnclosureI` | Golem Quarry I | 2 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 500× Stone, 500× Hard Oak Log, 2000× Pure Essence | Ranching Lv.92, Mining Lv.99 |
| `MelvorBase:GolemEnclosureII` | Golem Quarry II | 3 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 1000× Stone, 1000× Redwood Log, 3000× Pure Essence | Ranching Lv.94, Mining Lv.99 |
| `MelvorBase:GolemEnclosureIII` | Golem Quarry III | 4 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 1500× Stone, 1500× Redwood Log, 5000× Pure Essence | Ranching Lv.96, Mining Lv.99 |
| `MelvorBase:GolemEnclosureIV` | Golem Quarry IV | 6 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 3000× Stone, 2500× Redwood Log, 8000× Pure Essence | Ranching Lv.98, Mining Lv.99 |

## 围栏升级（Enclosure Upgrades）

| ID | 名称 | 费用 | 加成 |
|---|---|---|---|
| `MelvorBase:AshenEnclosureSupport` | Ashen Enclosure Support | 500× Ashen Log | Ranching.EnclosureMaintenanceSkipChance +25.0% |
| `MelvorBase:IronsteelEnclosureSupport` | Ironsteel Enclosure Support | 300× Ironsteel Bar | Ranching.EnclosureMaintenanceSkipChance +5.0% |
| `MelvorBase:DragonruneEnclosureSupport` | Dragonrune Enclosure Support | 800× Dragonrune Bar | Ranching.EnclosureMaintenanceSkipChance +5.0%, Ranching.FlatHappiness +0.01 |
| `MelvorBase:NightreedBedding` | Nightreed Bedding | 600× Nightreed Braid, 100× Silk, 1000× Feathers | PercentXPGained +1.0%, Ranching.FlatHappiness +0.01 |
