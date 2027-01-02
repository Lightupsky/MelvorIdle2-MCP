using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using System.Text.Json;

namespace Melvor2Bridge
{
    /// <summary>
    /// Unified dispatcher for all live Melvor Idle 2 game operations.
    /// Used both by direct HTTP endpoints (/op, /start, /stop) and by the
    /// autonomous in-game PlanScheduler. Every mutating call is marshalled
    /// onto the Godot main thread via Bridge.RunOnMain.
    /// </summary>
    internal static class GameOperations
    {
        internal static readonly HashSet<string> ContinuousOps = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
        {
            "start_action", "combat_fight", "combat_dungeon", "wait"
        };

        public static string HandleOpHttp(string body)
        {
            using var doc = JsonDocument.Parse(string.IsNullOrWhiteSpace(body) ? "{}" : body);
            var root = doc.RootElement;
            string op = GetStr(root, "op");
            if (string.IsNullOrWhiteSpace(op))
                return Bridge.Serialize(new { ok = false, error = "missing 'op'" });
            JsonElement p = root.TryGetProperty("params", out var pp) ? pp : root;
            var res = ExecuteOp(op, p);
            return Bridge.Serialize(res);
        }

        public static string HandleLegacyStart(string body)
        {
            using var doc = JsonDocument.Parse(string.IsNullOrWhiteSpace(body) ? "{}" : body);
            var res = ExecuteOp("start_action", doc.RootElement);
            return Bridge.Serialize(res);
        }

        public static string HandleLegacyStop(string body)
        {
            using var doc = JsonDocument.Parse(string.IsNullOrWhiteSpace(body) ? "{}" : body);
            var res = ExecuteOp("stop_action", doc.RootElement);
            return Bridge.Serialize(res);
        }

        internal static Dictionary<string, object> ExecuteOp(string op, JsonElement p)
        {
            var game = Bridge.GetGame();
            if (game == null)
                return Err("game not found yet (main menu or still loading?)");

            try
            {
                return ExecuteOpInner(game, op, p);
            }
            catch (Exception ex)
            {
                var inner = ex is TargetInvocationException tie && tie.InnerException != null ? tie.InnerException : ex;
                var d = Err($"{op} threw {inner.GetType().Name}: {inner.Message}");
                d["error_code"] = inner.GetType().Name;
                return d;
            }
        }

        private static Dictionary<string, object> ExecuteOpInner(object game, string op, JsonElement p)
        {
            switch (op.ToLowerInvariant())
            {
                // --- Active Skill Actions ---
                case "start_action": return OpStartAction(game, p);
                case "stop_action": return OpStopAction(game, p);
                case "wait": return Ok("wait", "waiting on current state");
                case "fishing_select_bait": return OpFishingBait(game, p);
                case "firemaking_bonfire_add": return OpBonfireAdd(game, p);
                case "firemaking_bonfire_upgrade": return OpBonfireUpgrade(game);
                case "astrology_unlock_node": return OpAstrologyUnlockNode(game, p);
                case "agility_create_shortcut": return OpAgilityShortcut(game, p);
                case "hunting_select_trap": return OpHuntingSelectTrap(game, p);
                case "hunting_toggle_bait": return OpHuntingToggleBait(game, p);
                case "hunting_toggle_trapless": return OpHuntingToggleTrapless(game, p);

                // --- Combat / Equipment / Loadouts / Slayer ---
                case "combat_fight": return OpCombatFight(game, p);
                case "combat_dungeon": return OpCombatDungeon(game, p);
                case "combat_stop": return OpCombatStop(game);
                case "select_food": return OpSelectFood(game, p);
                case "eat_food": return OpEatFood(game);
                case "equip": return OpEquip(game, p);
                case "unequip": return OpUnequip(game, p);
                case "equip_tool": return OpEquipTool(game, p);
                case "unequip_tool": return OpUnequipTool(game, p);
                case "swap_loadout": return OpSwapLoadout(game, p);
                case "select_spell": return OpSelectSpell(game, p);
                case "select_imbuement": return OpSelectImbuement(game, p);
                case "toggle_prayer": return OpTogglePrayer(game, p);
                case "set_stance": return OpSetStance(game, p);
                case "slayer_task": return OpSlayerTask(game, p);

                // --- Bank & Shop ---
                case "shop_buy": return OpShopBuy(game, p);
                case "bank_sell": return OpBankSell(game, p);
                case "bank_open": return OpBankOpen(game, p);
                case "bank_bury": return OpBankBury(game, p);
                case "bank_upgrade": return OpBankUpgrade(game, p);

                // --- Quests ---
                case "quest_start": return OpQuestStart(game, p);
                case "quest_submit": return OpQuestSubmit(game, p);
                case "quest_confirm": return OpQuestConfirm(game, p);
                case "quest_claim": return OpQuestClaim(game, p);

                // --- Passive Skills: Farming & Ranching ---
                case "farming_harvest_all": return OpFarmingHarvestAll(game, p);
                case "farming_plant_all": return OpFarmingPlantAll(game, p);
                case "farming_water_all": return OpFarmingWaterAll(game, p);
                case "farming_purchase_plots": return OpFarmingPurchasePlots(game, p);
                case "farming_grain_mill": return OpFarmingGrainMill(game, p);
                case "ranching_maintain": return OpRanchingMaintain(game, p);
                case "ranching_buy_land": return OpRanchingBuyLand(game, p);
                case "ranching_buy_enclosure": return OpRanchingBuyEnclosure(game, p);
                case "ranching_upgrade_enclosure": return OpRanchingUpgradeEnclosure(game, p);
                case "ranching_remove_enclosure": return OpRanchingRemoveEnclosure(game, p);
                case "ranching_buy_enclosure_upgrade": return OpRanchingBuyEnclosureUpgrade(game, p);
                case "ranching_buy_animal": return OpRanchingBuyAnimal(game, p);
                case "ranching_sell_animal": return OpRanchingSellAnimal(game, p);
                case "ranching_toggle_autobuy": return OpRanchingToggleAutobuy(game, p);
                case "ranching_toggle_treat": return OpRanchingToggleTreat(game, p);

                default:
                    return Err($"unknown op: {op}");
            }
        }

        // ------------------------------------------------------------------
        // Active Skill Actions
        // ------------------------------------------------------------------

        private static Dictionary<string, object> OpStartAction(object game, JsonElement p)
        {
            string entityId = GetStr(p, "entity");
            string compId = GetStr(p, "component");
            string recipeId = GetStr(p, "recipe");
            string pathId = GetStr(p, "path");
            if (string.IsNullOrWhiteSpace(entityId))
                return Err("missing 'entity'");

            entityId = Bridge.NormalizeId(entityId);
            var action = Bridge.FindComponent(game, entityId, compId);
            if (action == null)
                return Err($"action component not found: {entityId}/{compId ?? "(any)"}");

            string typeName = action.GetType().Name;
            string normRecipe = string.IsNullOrWhiteSpace(recipeId) ? null : Bridge.NormalizeId(recipeId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                bool alreadyStarted = Bridge.Prop(action, "IsStarted") is bool b0 && b0;
                var curDescId = Bridge.Prop(Bridge.Prop(action, "CurrentDescription"), "Id")?.ToString();

                // Toggle-safe check: Mining/Woodcutting/Thieving/Astrology/Agility toggle OFF if re-selected!
                if (alreadyStarted && normRecipe != null
                    && string.Equals(curDescId, normRecipe, StringComparison.OrdinalIgnoreCase))
                {
                    if (typeName == "HuntingActionComponent" && HasHuntingSetupOverrides(p))
                    {
                        var curAnimalObj = Bridge.Prop(action, "CurrentAnimal") ?? FindOption(action, normRecipe);
                        var prepErr = ApplyHuntingSetupOnMain(game, action, curAnimalObj, p);
                        if (prepErr != null) return prepErr;
                        var resDict = BuildHuntingSetupResult(game, action, curAnimalObj);
                        resDict["started"] = true;
                        resDict["already_running"] = true;
                        resDict["entity"] = entityId;
                        resDict["recipe"] = normRecipe;
                        return resDict;
                    }
                    return new Dictionary<string, object>
                    {
                        ["ok"] = true,
                        ["started"] = true,
                        ["already_running"] = true,
                        ["entity"] = entityId,
                        ["component"] = Bridge.Prop(action, "Id")?.ToString(),
                        ["recipe"] = normRecipe
                    };
                }

                if (normRecipe != null)
                {
                    var option = FindOption(action, normRecipe);
                    if (option == null)
                        return Err($"recipe/option not found on {entityId}: {normRecipe}");

                    // If switching recipes within the same already-running Artisan/Crafting/Fishing
                    // skill, stop the old recipe first so SelectRecipe + TryStart/StartCreating
                    // actually switches to the new recipe instead of leaving the old one running.
                    bool isToggleGather = typeName == "MiningActionComponent"
                        || typeName == "WoodcuttingActionComponent"
                        || typeName == "ThievingActionComponent"
                        || typeName == "AstrologyActionComponent"
                        || typeName == "AgilityActionComponent";
                    if (alreadyStarted && !isToggleGather)
                    {
                        var tryStop = action.GetType().GetMethod("TryStop", new[] { typeof(bool) });
                        if (tryStop != null) tryStop.Invoke(action, new object[] { true });
                        else action.GetType().GetMethod("TryStop", Type.EmptyTypes)?.Invoke(action, null);

                        if (Bridge.Prop(action, "IsStarted") is bool stillRunning && stillRunning)
                        {
                            var am = Bridge.Prop(game, "ActionManager");
                            am?.GetType().GetMethod("TryStopActive", Type.EmptyTypes)?.Invoke(am, null);
                        }
                    }

                    // Special case: Hunting -> apply optional trap/bait/trapless, then SelectAnimal + StartTracking
                    if (typeName == "HuntingActionComponent")
                    {
                        var setupErr = ApplyHuntingSetupOnMain(game, action, option, p);
                        if (setupErr != null) return setupErr;

                        var animalData = Bridge.Prop(option, "Animal");
                        var animalReqs = Bridge.Prop(animalData, "Requirements");
                        if (animalReqs != null && !(Bridge.Prop(animalReqs, "AreMet") is bool rm && rm))
                            return Err($"requirements not met for hunting animal {normRecipe}");

                        var canTrack = action.GetType().GetMethod("CanTrackAnimal")?.Invoke(action, new[] { option });
                        if (canTrack is bool ct && !ct)
                        {
                            var selTrap = Bridge.Prop(option, "SelectedTrap");
                            var selTrapId = Bridge.Prop(selTrap, "Id")?.ToString();
                            int trapQty = selTrapId != null ? Bridge.GetBankItemQuantity(game, selTrapId) : 0;
                            return Err($"cannot hunt {normRecipe}: no usable trap selected (selected_trap={selTrapId ?? "none"}, qty={trapQty}, trapless={Bridge.Prop(option, "TraplessEnabled")}). Select a trap via 'trap' param or hunting_select_trap.");
                        }

                        var sel = action.GetType().GetMethod("SelectAnimal");
                        sel?.Invoke(action, new[] { option });
                        // StartTracking() toggles OFF if SelectedAnimal == CurrentAnimal, so guard with ReferenceEquals
                        if (ReferenceEquals(Bridge.Prop(action, "CurrentAnimal"), option))
                            action.GetType().GetMethod("TryStart", Type.EmptyTypes)?.Invoke(action, null);
                        else
                            action.GetType().GetMethod("StartTracking")?.Invoke(action, null);
                    }
                    // Special case: Thieving -> TryStartActiveRecipe
                    else if (typeName == "ThievingActionComponent")
                    {
                        var ts = action.GetType().GetMethod("TryStartActiveRecipe");
                        ts?.Invoke(action, new[] { option });
                    }
                    // Special case: Astrology -> StudyConstellation
                    else if (typeName == "AstrologyActionComponent")
                    {
                        var sc = action.GetType().GetMethod("StudyConstellation");
                        sc?.Invoke(action, new[] { option });
                    }
                    // Special case: Agility -> optionally SelectPath then SelectCourse
                    else if (typeName == "AgilityActionComponent")
                    {
                        if (!string.IsNullOrWhiteSpace(pathId))
                        {
                            var pathObj = FindOptionInDict(Bridge.Prop(option, "ActivePaths"), Bridge.NormalizeId(pathId));
                            if (pathObj != null)
                                option.GetType().GetMethod("SelectPath")?.Invoke(option, new[] { pathObj });
                        }
                        action.GetType().GetMethod("SelectCourse")?.Invoke(action, new[] { option });
                    }
                    else
                    {
                        var select = FindSelectMethod(action, option);
                        if (select == null)
                            return Err($"no Select* method on {typeName} accepts {option.GetType().Name}");
                        select.Invoke(action, new[] { option });
                    }
                }

                // If still not started (e.g. Artisan / Fishing / Cooking / Smithing), call StartCreating(recipe) / StartCreating() / TryStart()
                bool started = Bridge.Prop(action, "IsStarted") is bool b1 && b1;
                string curActiveId = Bridge.Prop(Bridge.Prop(action, "CurrentDescription"), "Id")?.ToString();

                // Guard: if a previous recipe stayed running because Select* couldn't replace it yet,
                // stop it so we actually attempt to start the requested recipe cleanly.
                if (started && normRecipe != null && !string.Equals(curActiveId, normRecipe, StringComparison.OrdinalIgnoreCase))
                {
                    var am = Bridge.Prop(game, "ActionManager");
                    am?.GetType().GetMethod("TryStopActive", Type.EmptyTypes)?.Invoke(am, null);
                    started = Bridge.Prop(action, "IsStarted") is bool bStop && bStop;
                }

                if (!started)
                {
                    if (normRecipe != null)
                    {
                        var optObj = FindOption(action, normRecipe);
                        if (optObj != null)
                        {
                            var startWithArg = action.GetType().GetMethod("StartCreating", new[] { optObj.GetType() });
                            if (startWithArg != null)
                            {
                                startWithArg.Invoke(action, new[] { optObj });
                                started = Bridge.Prop(action, "IsStarted") is bool bArg && bArg;
                            }
                        }
                    }
                    if (!started)
                    {
                        var startCreating = action.GetType().GetMethod("StartCreating", Type.EmptyTypes);
                        if (startCreating != null)
                        {
                            startCreating.Invoke(action, null);
                            started = Bridge.Prop(action, "IsStarted") is bool b3 && b3;
                        }
                    }
                    if (!started)
                    {
                        var tryStart = action.GetType().GetMethod("TryStart", Type.EmptyTypes);
                        if (tryStart != null)
                        {
                            var res = tryStart.Invoke(action, null);
                            started = (res is bool sb && sb) || (Bridge.Prop(action, "IsStarted") is bool b2 && b2);
                        }
                    }
                }

                curActiveId = Bridge.Prop(Bridge.Prop(action, "CurrentDescription"), "Id")?.ToString();
                if (started && normRecipe != null && !string.IsNullOrWhiteSpace(curActiveId)
                    && !string.Equals(curActiveId, normRecipe, StringComparison.OrdinalIgnoreCase))
                {
                    // Never return ok=true when a DIFFERENT recipe remained running!
                    var am = Bridge.Prop(game, "ActionManager");
                    am?.GetType().GetMethod("TryStopActive", Type.EmptyTypes)?.Invoke(am, null);
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["started"] = false,
                        ["entity"] = entityId,
                        ["recipe"] = normRecipe,
                        ["previous_action"] = curActiveId,
                        ["error_code"] = "RecipeSwitchFailed",
                        ["error"] = $"Failed to switch {entityId} from {curActiveId} to {normRecipe} (requirements or ingredients unmet)"
                    };
                }

                if (!started)
                {
                    var optObj = normRecipe != null ? FindOption(action, normRecipe) : null;
                    var rawOpt = StateQueries.UnwrapEntry(optObj);
                    var unmetReqs = StateQueries.DescribeUnmetConditions(Bridge.Prop(rawOpt, "Requirements"));
                    var unmetDisp = StateQueries.DescribeUnmetConditions(Bridge.Prop(rawOpt, "DisplayRequirements"));
                    var allUnmet = unmetReqs.Concat(unmetDisp).Distinct().ToList();
                    string reason = allUnmet.Count > 0
                        ? $"Cannot start {entityId}/{normRecipe ?? "(current)"}: unmet requirements ({string.Join("; ", allUnmet)})"
                        : $"Cannot start {entityId}/{normRecipe ?? "(current)"}: requirements, tool/display condition, or ingredients unmet";
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["started"] = false,
                        ["entity"] = entityId,
                        ["component"] = Bridge.Prop(action, "Id")?.ToString(),
                        ["recipe"] = normRecipe,
                        ["error_code"] = allUnmet.Count > 0 ? "RequirementsNotMet" : "ActionStartFailed",
                        ["missing_requirements"] = allUnmet,
                        ["error"] = reason
                    };
                }

                return new Dictionary<string, object>
                {
                    ["ok"] = true,
                    ["started"] = true,
                    ["entity"] = entityId,
                    ["component"] = Bridge.Prop(action, "Id")?.ToString(),
                    ["recipe"] = normRecipe,
                    ["action"] = Bridge.NameOf(Bridge.Prop(action, "CurrentDescription"))
                };
            });
        }

        private static Dictionary<string, object> OpStopAction(object game, JsonElement p)
        {
            string entityId = GetStr(p, "entity");
            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var am = Bridge.Prop(game, "ActionManager");
                if (string.IsNullOrWhiteSpace(entityId))
                {
                    var m = am?.GetType().GetMethod("TryStopActive", Type.EmptyTypes);
                    bool stopped = m != null && m.Invoke(am, null) is bool b && b;
                    return new Dictionary<string, object> { ["ok"] = true, ["stopped"] = stopped };
                }

                var nid = Bridge.NormalizeId(entityId);
                var active = Bridge.Prop(am, "ActiveActions") as IEnumerable;
                if (active != null)
                {
                    foreach (var action in active)
                    {
                        var ent = Bridge.Prop(action, "Entity");
                        if (!string.Equals(Bridge.Prop(ent, "Id")?.ToString(), nid, StringComparison.OrdinalIgnoreCase))
                            continue;
                        var tryStop = action.GetType().GetMethod("TryStop", new[] { typeof(bool) });
                        var res = tryStop != null
                            ? tryStop.Invoke(action, new object[] { true })
                            : action.GetType().GetMethod("TryStop", Type.EmptyTypes)?.Invoke(action, null);
                        bool stopped = res is bool b && b;
                        return new Dictionary<string, object>
                        {
                            ["ok"] = true,
                            ["stopped"] = stopped,
                            ["entity"] = nid
                        };
                    }
                }
                return new Dictionary<string, object>
                {
                    ["ok"] = true,
                    ["stopped"] = false,
                    ["entity"] = nid,
                    ["note"] = "no active action on this entity"
                };
            });
        }

        private static Dictionary<string, object> OpFishingBait(object game, JsonElement p)
        {
            string itemId = GetStr(p, "item");
            var comp = Bridge.FindComponent(game, "MelvorBase:Fishing", "BaitComponent");
            if (comp == null) return Err("FishingBaitComponent not found");
            object item = string.IsNullOrWhiteSpace(itemId) ? null : Bridge.LookupDataObject(game, "Item", itemId);
            if (!string.IsNullOrWhiteSpace(itemId) && item == null) return Err($"item not found: {itemId}");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("SelectBait")?.Invoke(comp, new[] { item }); return null; });
            return Ok("fishing_select_bait", itemId ?? "(cleared)");
        }

        private static Dictionary<string, object> OpBonfireAdd(object game, JsonElement p)
        {
            int amount = GetInt(p, "amount", 10);
            var comp = Bridge.FindComponent(game, "MelvorBase:Firemaking", "Bonfire");
            if (comp == null) return Err("FiremakingBonfireComponent not found");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("AddLogs")?.Invoke(comp, new object[] { amount }); return null; });
            return Ok("firemaking_bonfire_add", $"added {amount} logs");
        }

        private static Dictionary<string, object> OpBonfireUpgrade(object game)
        {
            var comp = Bridge.FindComponent(game, "MelvorBase:Firemaking", "Bonfire");
            if (comp == null) return Err("FiremakingBonfireComponent not found");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("PurchaseNextBonfire")?.Invoke(comp, null); return null; });
            return Ok("firemaking_bonfire_upgrade", "purchased next bonfire");
        }

        private static Dictionary<string, object> OpAstrologyUnlockNode(object game, JsonElement p)
        {
            string conId = GetStr(p, "constellation");
            string nodeId = GetStr(p, "node");
            bool? majorParam = p.ValueKind == JsonValueKind.Object && p.TryGetProperty("major", out var pm)
                && (pm.ValueKind == JsonValueKind.True || pm.ValueKind == JsonValueKind.False)
                ? pm.GetBoolean()
                : (bool?)null;
            bool skipIfUnlocked = GetBool(p, "skip_if_unlocked", true);

            var action = Bridge.FindComponent(game, "MelvorBase:Astrology", "Action");
            if (action == null) return Err("AstrologyActionComponent not found");
            var normCon = Bridge.NormalizeId(conId);
            var normNode = Bridge.NormalizeId(nodeId);
            var con = FindOption(action, normCon);
            var node = Bridge.LookupDataObject(game, "AstrologyNode", normNode);
            if (con == null) return Err($"constellation not found: {conId}");
            if (node == null) return Err($"node not found: {nodeId}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                string nodeType = Bridge.Prop(node, "NodeType")?.ToString();
                bool isMajor = majorParam ?? string.Equals(nodeType, "Major", StringComparison.OrdinalIgnoreCase);

                var checkM = con.GetType().GetMethod(isMajor ? "IsMajorNodeUnlocked" : "IsMinorNodeUnlocked");
                bool alreadyUnlocked = checkM != null && checkM.Invoke(con, new[] { node }) is bool au && au;
                if (alreadyUnlocked)
                {
                    if (skipIfUnlocked)
                    {
                        return new Dictionary<string, object>
                        {
                            ["ok"] = true,
                            ["unlocked"] = true,
                            ["already_unlocked"] = true,
                            ["skipped"] = true,
                            ["constellation"] = normCon,
                            ["node"] = normNode
                        };
                    }
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["constellation"] = normCon,
                        ["node"] = normNode,
                        ["error_code"] = "AlreadyUnlocked",
                        ["error"] = $"Astrology node already unlocked: {normNode}"
                    };
                }

                int avail = Convert.ToInt32(Bridge.Prop(con, isMajor ? "AvailableMajorNodeCount" : "AvailableMinorNodeCount") ?? 0);
                int used = Convert.ToInt32(Bridge.Prop(con, isMajor ? "MajorNodeUnlockCount" : "MinorNodeUnlockCount") ?? 0);
                int free = Math.Max(0, avail - used);
                if (free <= 0)
                {
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["constellation"] = normCon,
                        ["node"] = normNode,
                        ["error_code"] = "NoFreeAstrologySlots",
                        ["error"] = $"NoFreeAstrologySlots on {normCon}: {(isMajor ? "major" : "minor")} slots {used}/{avail} used"
                    };
                }

                var reqs = Bridge.Prop(node, "UnlockRequirements");
                bool reqsMet = reqs == null || (Bridge.Prop(reqs, "AreMet") is bool rm && rm);
                if (!reqsMet)
                {
                    var unmet = StateQueries.DescribeUnmetConditions(reqs);
                    string detail = unmet.Count > 0 ? string.Join("; ", unmet) : "unlock requirements not met";
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["constellation"] = normCon,
                        ["node"] = normNode,
                        ["error_code"] = "RequirementsNotMet",
                        ["missing_requirements"] = unmet,
                        ["error"] = $"RequirementsNotMet for {normNode}: {detail}"
                    };
                }

                var m = con.GetType().GetMethod(isMajor ? "UnlockMajorNode" : "UnlockMinorNode");
                bool unlocked = m != null && m.Invoke(con, new[] { node }) is bool b && b;
                if (!unlocked)
                {
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["unlocked"] = false,
                        ["constellation"] = normCon,
                        ["node"] = normNode,
                        ["error_code"] = "AstrologyUnlockFailed",
                        ["error"] = $"Failed to unlock {(isMajor ? "major" : "minor")} node {normNode} on {normCon} (not part of constellation or requirements unmet)"
                    };
                }

                return new Dictionary<string, object>
                {
                    ["ok"] = true,
                    ["unlocked"] = true,
                    ["constellation"] = normCon,
                    ["node"] = normNode,
                    ["node_type"] = isMajor ? "Major" : "Minor"
                };
            });
        }

        private static Dictionary<string, object> OpAgilityShortcut(object game, JsonElement p)
        {
            string courseId = GetStr(p, "course");
            string obstacleId = GetStr(p, "obstacle");
            var action = Bridge.FindComponent(game, "MelvorBase:Agility", "Action");
            var course = FindOption(action, Bridge.NormalizeId(courseId));
            if (course == null) return Err($"course not found: {courseId}");
            string normObs = Bridge.NormalizeId(obstacleId);
            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                foreach (var path in Bridge.EnumerateDictionaryValues(Bridge.Prop(course, "ActivePaths")))
                {
                    foreach (var obs in Bridge.EnumerateDictionaryValues(Bridge.Prop(path, "Obstacles") ?? Bridge.Prop(path, "ActiveObstacles")))
                    {
                        var odata = Bridge.Prop(obs, "Obstacle");
                        if (string.Equals(Bridge.Prop(odata, "Id")?.ToString(), normObs, StringComparison.OrdinalIgnoreCase))
                        {
                            obs.GetType().GetMethod("CreateShortcut")?.Invoke(obs, null);
                            return Ok("agility_create_shortcut", normObs);
                        }
                    }
                }
                return Err($"obstacle not found in course {courseId}: {obstacleId}");
            });
        }

        private static bool HasHuntingSetupOverrides(JsonElement p)
        {
            if (p.ValueKind != JsonValueKind.Object) return false;
            return p.TryGetProperty("trap", out _)
                || p.TryGetProperty("trapless", out _)
                || p.TryGetProperty("use_bait", out _)
                || p.TryGetProperty("auto_swap", out _);
        }

        private static object ResolveHuntingAnimal(object action, string animalId, out string error)
        {
            error = null;
            if (!string.IsNullOrWhiteSpace(animalId))
            {
                var found = FindOption(action, Bridge.NormalizeId(animalId));
                if (found == null) error = $"hunting animal not found: {animalId}";
                return found;
            }
            var cur = Bridge.Prop(action, "SelectedAnimal") ?? Bridge.Prop(action, "CurrentAnimal");
            if (cur == null) error = "no hunting animal specified and none currently selected";
            return cur;
        }

        private static Dictionary<string, object> ApplyHuntingSetupOnMain(object game, object action, object activeAnimal, JsonElement p)
        {
            if (p.ValueKind == JsonValueKind.Object && p.TryGetProperty("auto_swap", out var pas)
                && (pas.ValueKind == JsonValueKind.True || pas.ValueKind == JsonValueKind.False))
            {
                action.GetType().GetProperty("AutoSwapToNextTrap")?.SetValue(action, pas.GetBoolean());
            }

            if (activeAnimal == null) return null;

            bool? traplessOpt = null;
            if (p.ValueKind == JsonValueKind.Object && p.TryGetProperty("trapless", out var ptl)
                && (ptl.ValueKind == JsonValueKind.True || ptl.ValueKind == JsonValueKind.False))
                traplessOpt = ptl.GetBoolean();

            string trapId = GetStr(p, "trap");
            if (traplessOpt == true)
            {
                var animalData = Bridge.Prop(activeAnimal, "Animal");
                if (!(Bridge.Prop(animalData, "EnableTrapless") is bool sup && sup))
                    return Err($"animal {Bridge.Prop(animalData, "Id")} does not support trapless hunting");
                var tlReqs = Bridge.Prop(animalData, "TraplessRequirements");
                if (tlReqs != null && !(Bridge.Prop(tlReqs, "AreMet") is bool met && met))
                    return Err($"trapless requirements not met for {Bridge.Prop(animalData, "Id")}");
                activeAnimal.GetType().GetMethod("EnableTrapless")?.Invoke(activeAnimal, null);
            }
            else if (!string.IsNullOrWhiteSpace(trapId))
            {
                var trapItem = Bridge.LookupDataObject(game, "Item", trapId);
                if (trapItem == null) return Err($"trap item not found: {trapId}");

                var compat = new List<string>();
                bool isCompat = false;
                if (Bridge.Prop(activeAnimal, "CompatibleTraps") is IEnumerable ctEnum)
                {
                    foreach (var ct in ctEnum)
                    {
                        var cid = Bridge.Prop(ct, "Id")?.ToString();
                        if (cid != null) compat.Add(cid);
                        if (ReferenceEquals(ct, trapItem) || string.Equals(cid, Bridge.Prop(trapItem, "Id")?.ToString(), StringComparison.OrdinalIgnoreCase))
                            isCompat = true;
                    }
                }
                if (!isCompat)
                    return Err($"trap {Bridge.NormalizeId(trapId)} is not compatible with {Bridge.Prop(Bridge.Prop(activeAnimal, "Animal"), "Id")}; compatible=[{string.Join(", ", compat)}]");

                // ActiveHuntingAnimal.SelectTrap silently returns when TraplessEnabled is true
                if (Bridge.Prop(activeAnimal, "TraplessEnabled") is bool tle && tle)
                    activeAnimal.GetType().GetMethod("DisableTrapless")?.Invoke(activeAnimal, null);

                activeAnimal.GetType().GetMethod("SelectTrap")?.Invoke(activeAnimal, new[] { trapItem });
            }
            else if (traplessOpt == false)
            {
                activeAnimal.GetType().GetMethod("DisableTrapless")?.Invoke(activeAnimal, null);
            }

            if (p.ValueKind == JsonValueKind.Object && p.TryGetProperty("use_bait", out var pub)
                && (pub.ValueKind == JsonValueKind.True || pub.ValueKind == JsonValueKind.False))
            {
                bool wantBait = pub.GetBoolean();
                var animalData = Bridge.Prop(activeAnimal, "Animal");
                var prefBait = Bridge.Prop(animalData, "PreferredBait");
                if (wantBait)
                {
                    if (prefBait == null)
                        return Err($"animal {Bridge.Prop(animalData, "Id")} has no preferred bait");
                    var baitId = Bridge.Prop(prefBait, "Id")?.ToString();
                    int baitQty = baitId != null ? Bridge.GetBankItemQuantity(game, baitId) : 0;
                    if (baitQty <= 0)
                        return Err($"cannot enable bait: 0x {baitId} in bank");
                }
                activeAnimal.GetType().GetMethod("ToggleBaitUsage")?.Invoke(activeAnimal, new object[] { wantBait });
            }

            return null;
        }

        private static Dictionary<string, object> BuildHuntingSetupResult(object game, object action, object activeAnimal)
        {
            var animalData = Bridge.Prop(activeAnimal, "Animal");
            var selTrap = Bridge.Prop(activeAnimal, "SelectedTrap");
            var selTrapId = Bridge.Prop(selTrap, "Id")?.ToString();
            var prefBait = Bridge.Prop(animalData, "PreferredBait");
            var prefBaitId = Bridge.Prop(prefBait, "Id")?.ToString();
            var compatList = new List<Dictionary<string, object>>();
            if (Bridge.Prop(activeAnimal, "CompatibleTraps") is IEnumerable ctEnum)
            {
                foreach (var ct in ctEnum)
                {
                    var cid = Bridge.Prop(ct, "Id")?.ToString();
                    compatList.Add(new Dictionary<string, object>
                    {
                        ["id"] = cid,
                        ["name"] = Bridge.NameOf(ct),
                        ["quantity"] = cid != null ? Bridge.GetBankItemQuantity(game, cid) : 0
                    });
                }
            }
            return new Dictionary<string, object>
            {
                ["ok"] = true,
                ["animal"] = Bridge.Prop(animalData, "Id")?.ToString(),
                ["selected_trap"] = selTrapId,
                ["selected_trap_name"] = Bridge.NameOf(selTrap),
                ["selected_trap_qty"] = selTrapId != null ? Bridge.GetBankItemQuantity(game, selTrapId) : 0,
                ["trapless_enabled"] = Bridge.Prop(activeAnimal, "TraplessEnabled"),
                ["use_bait"] = Bridge.Prop(activeAnimal, "UseBait"),
                ["preferred_bait"] = prefBaitId,
                ["preferred_bait_qty"] = prefBaitId != null ? Bridge.GetBankItemQuantity(game, prefBaitId) : 0,
                ["auto_swap_to_next_trap"] = Bridge.Prop(action, "AutoSwapToNextTrap"),
                ["compatible_traps"] = compatList
            };
        }

        private static Dictionary<string, object> OpHuntingSelectTrap(object game, JsonElement p)
        {
            var action = Bridge.FindComponent(game, "MelvorBase:Hunting", "Action");
            if (action == null) return Err("HuntingActionComponent not found");
            var activeAnimal = ResolveHuntingAnimal(action, GetStr(p, "animal"), out var err);
            if (activeAnimal == null) return Err(err);

            if (string.IsNullOrWhiteSpace(GetStr(p, "trap"))
                && !(p.ValueKind == JsonValueKind.Object && p.TryGetProperty("trapless", out _))
                && !(p.ValueKind == JsonValueKind.Object && p.TryGetProperty("auto_swap", out _)))
                return Err("hunting_select_trap requires 'trap' (item id) or 'trapless' / 'auto_swap'");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var applyErr = ApplyHuntingSetupOnMain(game, action, activeAnimal, p);
                if (applyErr != null) return applyErr;
                return BuildHuntingSetupResult(game, action, activeAnimal);
            });
        }

        private static Dictionary<string, object> OpHuntingToggleBait(object game, JsonElement p)
        {
            var action = Bridge.FindComponent(game, "MelvorBase:Hunting", "Action");
            if (action == null) return Err("HuntingActionComponent not found");
            var activeAnimal = ResolveHuntingAnimal(action, GetStr(p, "animal"), out var err);
            if (activeAnimal == null) return Err(err);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                bool cur = Bridge.Prop(activeAnimal, "UseBait") is bool b && b;
                bool desired = GetBool(p, "use_bait", !cur);
                var animalData = Bridge.Prop(activeAnimal, "Animal");
                var prefBait = Bridge.Prop(animalData, "PreferredBait");
                if (prefBait == null)
                    return Err($"animal {Bridge.Prop(animalData, "Id")} has no preferred bait");
                var baitId = Bridge.Prop(prefBait, "Id")?.ToString();
                if (desired && (baitId == null || Bridge.GetBankItemQuantity(game, baitId) <= 0))
                    return Err($"cannot enable bait: 0x {baitId} in bank");
                activeAnimal.GetType().GetMethod("ToggleBaitUsage")?.Invoke(activeAnimal, new object[] { desired });
                return BuildHuntingSetupResult(game, action, activeAnimal);
            });
        }

        private static Dictionary<string, object> OpHuntingToggleTrapless(object game, JsonElement p)
        {
            var action = Bridge.FindComponent(game, "MelvorBase:Hunting", "Action");
            if (action == null) return Err("HuntingActionComponent not found");
            var activeAnimal = ResolveHuntingAnimal(action, GetStr(p, "animal"), out var err);
            if (activeAnimal == null) return Err(err);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                bool cur = Bridge.Prop(activeAnimal, "TraplessEnabled") is bool b && b;
                bool desired = GetBool(p, "enabled", !cur);
                if (desired)
                {
                    var animalData = Bridge.Prop(activeAnimal, "Animal");
                    if (!(Bridge.Prop(animalData, "EnableTrapless") is bool sup && sup))
                        return Err($"animal {Bridge.Prop(animalData, "Id")} does not support trapless hunting");
                    var tlReqs = Bridge.Prop(animalData, "TraplessRequirements");
                    if (tlReqs != null && !(Bridge.Prop(tlReqs, "AreMet") is bool met && met))
                        return Err($"trapless requirements not met for {Bridge.Prop(animalData, "Id")}");
                    activeAnimal.GetType().GetMethod("EnableTrapless")?.Invoke(activeAnimal, null);
                }
                else
                {
                    activeAnimal.GetType().GetMethod("DisableTrapless")?.Invoke(activeAnimal, null);
                }
                return BuildHuntingSetupResult(game, action, activeAnimal);
            });
        }

        // ------------------------------------------------------------------
        // Combat / Equipment / Loadouts / Slayer
        // ------------------------------------------------------------------

        private static Dictionary<string, object> OpCombatFight(object game, JsonElement p)
        {
            string areaId = GetStr(p, "area");
            string enemyId = GetStr(p, "enemy");
            if (string.IsNullOrWhiteSpace(areaId) || string.IsNullOrWhiteSpace(enemyId))
                return Err("requires 'area' and 'enemy'");

            var areas = Bridge.FindComponent(game, "MelvorBase:Combat", "Areas");
            var action = Bridge.FindComponent(game, "MelvorBase:Combat", "Action");
            var area = Bridge.LookupDataObject(game, "CombatArea", areaId);
            var enemy = Bridge.LookupDataObject(game, "Enemy", enemyId);
            if (areas == null || action == null) return Err("Combat components not found");
            if (area == null) return Err($"CombatArea not found: {areaId}");
            if (enemy == null) return Err($"Enemy not found: {enemyId}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                areas.GetType().GetMethod("SelectEnemy")?.Invoke(areas, new[] { area, enemy });
                var tryStart = action.GetType().GetMethod("TryStart", Type.EmptyTypes);
                bool started = (Bridge.Prop(action, "IsStarted") is bool b0 && b0)
                    || (tryStart != null && tryStart.Invoke(action, null) is bool b1 && b1)
                    || (Bridge.Prop(action, "IsStarted") is bool b2 && b2);
                return new Dictionary<string, object>
                {
                    ["ok"] = started,
                    ["started"] = started,
                    ["area"] = Bridge.NormalizeId(areaId),
                    ["enemy"] = Bridge.NormalizeId(enemyId)
                };
            });
        }

        private static Dictionary<string, object> OpCombatDungeon(object game, JsonElement p)
        {
            string dungeonId = GetStr(p, "dungeon");
            if (string.IsNullOrWhiteSpace(dungeonId)) return Err("missing 'dungeon'");

            var areas = Bridge.FindComponent(game, "MelvorBase:Combat", "Areas");
            var action = Bridge.FindComponent(game, "MelvorBase:Combat", "Action");
            var dungeon = Bridge.LookupDataObject(game, "Dungeon", dungeonId);
            if (areas == null || action == null) return Err("Combat components not found");
            if (dungeon == null) return Err($"Dungeon not found: {dungeonId}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                areas.GetType().GetMethod("SelectDungeon")?.Invoke(areas, new[] { dungeon });
                var tryStart = action.GetType().GetMethod("TryStart", Type.EmptyTypes);
                bool started = (Bridge.Prop(action, "IsStarted") is bool b0 && b0)
                    || (tryStart != null && tryStart.Invoke(action, null) is bool b1 && b1)
                    || (Bridge.Prop(action, "IsStarted") is bool b2 && b2);
                return new Dictionary<string, object>
                {
                    ["ok"] = started,
                    ["started"] = started,
                    ["dungeon"] = Bridge.NormalizeId(dungeonId)
                };
            });
        }

        private static Dictionary<string, object> OpCombatStop(object game)
        {
            var areas = Bridge.FindComponent(game, "MelvorBase:Combat", "Areas");
            var action = Bridge.FindComponent(game, "MelvorBase:Combat", "Action");
            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                action?.GetType().GetMethod("TryStop", new[] { typeof(bool) })?.Invoke(action, new object[] { true });
                areas?.GetType().GetMethod("UnselectArea", Type.EmptyTypes)?.Invoke(areas, null);
                return Ok("combat_stop", "left combat");
            });
        }

        private static Dictionary<string, object> OpSelectFood(object game, JsonElement p)
        {
            string itemId = GetStr(p, "item");
            var food = Bridge.FindComponent(game, "MelvorBase:Combat", "Food");
            if (food == null) return Err("FoodComponent not found");
            if (string.IsNullOrWhiteSpace(itemId))
            {
                Bridge.RunOnMain(() => { food.GetType().GetMethod("UnselectFood")?.Invoke(food, null); return null; });
                return Ok("select_food", "unselected");
            }
            var item = Bridge.LookupDataObject(game, "Item", itemId);
            if (item == null) return Err($"item not found: {itemId}");
            Bridge.RunOnMain(() => { food.GetType().GetMethod("SelectFood")?.Invoke(food, new[] { item }); return null; });
            return Ok("select_food", Bridge.NormalizeId(itemId));
        }

        private static Dictionary<string, object> OpEatFood(object game)
        {
            var food = Bridge.FindComponent(game, "MelvorBase:Combat", "Food");
            if (food == null) return Err("FoodComponent not found");
            Bridge.RunOnMain(() => { food.GetType().GetMethod("ManualEat")?.Invoke(food, null); return null; });
            return Ok("eat_food", "ate food");
        }

        private static Dictionary<string, object> OpEquip(object game, JsonElement p)
        {
            string itemId = GetStr(p, "item");
            string slotId = GetStr(p, "slot");
            int qty = GetInt(p, "quantity", -1);
            if (string.IsNullOrWhiteSpace(itemId)) return Err("missing 'item'");

            var comp = Bridge.FindComponent(game, "MelvorBase:Combat", "ItemEquipping");
            var item = Bridge.LookupDataObject(game, "Item", itemId);
            if (comp == null) return Err("ItemEquippingComponent not found");
            if (item == null) return Err($"item not found: {itemId}");

            object slot = string.IsNullOrWhiteSpace(slotId)
                ? AutoDetectEquipmentSlot(game, item)
                : Bridge.LookupDataObject(game, "EquipmentSlot", slotId);
            if (slot == null) return Err($"could not resolve EquipmentSlot for {itemId} (specify 'slot')");

            int finalQty = qty > 0 ? qty : Math.Max(1, Bridge.GetBankItemQuantity(game, itemId));
            // Non-stackable equipment uses qty 1
            if (qty <= 0)
            {
                // Check CanEquipQuantity on EquipmentCapability if possible
                finalQty = 1;
                var bankQty = Bridge.GetBankItemQuantity(game, itemId);
                if (IsStackableEquipment(item) && bankQty > 0) finalQty = bankQty;
            }

            Bridge.RunOnMain(() =>
            {
                comp.GetType().GetMethod("EquipItem")?.Invoke(comp, new[] { item, (object)finalQty, slot });
                return null;
            });
            return new Dictionary<string, object>
            {
                ["ok"] = true,
                ["op"] = "equip",
                ["item"] = Bridge.NormalizeId(itemId),
                ["slot"] = Bridge.Prop(slot, "Id")?.ToString(),
                ["quantity"] = finalQty
            };
        }

        private static Dictionary<string, object> OpUnequip(object game, JsonElement p)
        {
            string slotId = GetStr(p, "slot");
            if (string.IsNullOrWhiteSpace(slotId)) return Err("missing 'slot'");
            var comp = Bridge.FindComponent(game, "MelvorBase:Combat", "ItemEquipping");
            var slot = Bridge.LookupDataObject(game, "EquipmentSlot", slotId);
            if (comp == null || slot == null) return Err($"slot not found: {slotId}");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("UnequipSlot")?.Invoke(comp, new[] { slot }); return null; });
            return Ok("unequip", Bridge.NormalizeId(slotId));
        }

        private static Dictionary<string, object> OpEquipTool(object game, JsonElement p)
        {
            string entityId = GetStr(p, "entity");
            string itemId = GetStr(p, "item");
            string slotId = GetStr(p, "slot");
            int qty = GetInt(p, "quantity", 1);
            if (string.IsNullOrWhiteSpace(entityId) || string.IsNullOrWhiteSpace(itemId))
                return Err("requires 'entity' and 'item'");

            var comp = Bridge.FindComponent(game, entityId, "ToolbeltEquipping");
            var tb = Bridge.FindComponent(game, entityId, "Toolbelt");
            var item = Bridge.LookupDataObject(game, "Item", itemId);
            if (comp == null || tb == null) return Err($"Toolbelt components not found on {entityId}");
            if (item == null) return Err($"item not found: {itemId}");

            object slot = string.IsNullOrWhiteSpace(slotId)
                ? AutoDetectToolbeltSlot(tb, item)
                : Bridge.LookupDataObject(game, "ToolbeltSlot", slotId);
            if (slot == null) return Err($"could not resolve ToolbeltSlot for {itemId} on {entityId} (specify 'slot')");

            Bridge.RunOnMain(() =>
            {
                comp.GetType().GetMethod("EquipItem")?.Invoke(comp, new[] { item, (object)qty, slot });
                return null;
            });
            return new Dictionary<string, object>
            {
                ["ok"] = true,
                ["op"] = "equip_tool",
                ["entity"] = Bridge.NormalizeId(entityId),
                ["item"] = Bridge.NormalizeId(itemId),
                ["slot"] = Bridge.Prop(slot, "Id")?.ToString()
            };
        }

        private static Dictionary<string, object> OpUnequipTool(object game, JsonElement p)
        {
            string entityId = GetStr(p, "entity");
            string slotId = GetStr(p, "slot");
            var comp = Bridge.FindComponent(game, entityId, "ToolbeltEquipping");
            var slot = Bridge.LookupDataObject(game, "ToolbeltSlot", slotId);
            if (comp == null || slot == null) return Err("ToolbeltEquipping or ToolbeltSlot not found");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("UnequipSlot")?.Invoke(comp, new[] { slot }); return null; });
            return Ok("unequip_tool", $"{entityId}/{slotId}");
        }

        private static Dictionary<string, object> OpSwapLoadout(object game, JsonElement p)
        {
            string slotId = GetStr(p, "slot");
            var comp = Bridge.FindComponent(game, "MelvorBase:Combat", "Loadouts");
            var slot = Bridge.LookupDataObject(game, "LoadoutSlot", slotId);
            if (comp == null || slot == null) return Err($"LoadoutSlot not found: {slotId}");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("SwapToLoadout")?.Invoke(comp, new[] { slot }); return null; });
            return Ok("swap_loadout", Bridge.NormalizeId(slotId));
        }

        private static Dictionary<string, object> OpSelectSpell(object game, JsonElement p)
        {
            string spellId = GetStr(p, "spell");
            var comp = Bridge.FindComponent(game, "MelvorBase:Combat", "MagicSpells");
            var spell = Bridge.LookupDataObject(game, "MagicSpell", spellId);
            if (comp == null || spell == null) return Err($"MagicSpell not found: {spellId}");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("SelectSpell")?.Invoke(comp, new[] { spell }); return null; });
            return Ok("select_spell", Bridge.NormalizeId(spellId));
        }

        private static Dictionary<string, object> OpSelectImbuement(object game, JsonElement p)
        {
            string imbId = GetStr(p, "imbuement");
            var comp = Bridge.FindComponent(game, "MelvorBase:Combat", "MagicSpells");
            if (comp == null) return Err("MagicSpellsComponent not found");
            if (string.IsNullOrWhiteSpace(imbId))
            {
                Bridge.RunOnMain(() => { comp.GetType().GetMethod("DeselectImbuement")?.Invoke(comp, null); return null; });
                return Ok("select_imbuement", "deselected");
            }
            var imb = Bridge.LookupDataObject(game, "Imbuement", imbId);
            if (imb == null) return Err($"Imbuement not found: {imbId}");
            Bridge.RunOnMain(() => { comp.GetType().GetMethod("SelectImbuement")?.Invoke(comp, new[] { imb }); return null; });
            return Ok("select_imbuement", Bridge.NormalizeId(imbId));
        }

        private static Dictionary<string, object> OpTogglePrayer(object game, JsonElement p)
        {
            string prayerId = GetStr(p, "prayer");
            var comp = Bridge.FindComponent(game, "MelvorBase:Combat", "Prayer");
            var prayer = Bridge.LookupDataObject(game, "Prayer", prayerId);
            if (comp == null || prayer == null) return Err($"Prayer not found: {prayerId}");
            bool? desired = p.TryGetProperty("enabled", out var pe) && (pe.ValueKind == JsonValueKind.True || pe.ValueKind == JsonValueKind.False)
                ? pe.GetBoolean()
                : (bool?)null;

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var isSel = comp.GetType().GetMethod("IsPrayerSelected");
                bool currently = isSel != null && isSel.Invoke(comp, new[] { prayer }) is bool b && b;
                if (desired.HasValue && currently == desired.Value)
                    return new Dictionary<string, object> { ["ok"] = true, ["prayer"] = Bridge.NormalizeId(prayerId), ["selected"] = currently, ["unchanged"] = true };
                comp.GetType().GetMethod("TogglePrayer")?.Invoke(comp, new[] { prayer });
                bool now = isSel != null && isSel.Invoke(comp, new[] { prayer }) is bool b2 && b2;
                return new Dictionary<string, object> { ["ok"] = true, ["prayer"] = Bridge.NormalizeId(prayerId), ["selected"] = now };
            });
        }

        private static Dictionary<string, object> OpSetStance(object game, JsonElement p)
        {
            string stanceId = GetStr(p, "stance");
            string wtId = GetStr(p, "weapon_type");
            var player = Bridge.FindComponent(game, "MelvorBase:Combat", "Player");
            var stance = Bridge.LookupDataObject(game, "AttackStance", stanceId);
            if (player == null || stance == null) return Err($"AttackStance not found: {stanceId}");

            object wt = string.IsNullOrWhiteSpace(wtId)
                ? Bridge.Prop(Bridge.Prop(Bridge.Prop(player, "Equipment"), "EquippedWeapon"), "Weapon")
                : Bridge.LookupDataObject(game, "WeaponType", wtId);
            if (wt != null && wt.GetType().Name != "WeaponType")
                wt = Bridge.Prop(wt, "Type");
            if (wt == null) return Err("could not determine WeaponType (pass 'weapon_type')");

            Bridge.RunOnMain(() => { player.GetType().GetMethod("SetSelectedStance")?.Invoke(player, new[] { wt, stance }); return null; });
            return Ok("set_stance", Bridge.NormalizeId(stanceId));
        }

        private static Dictionary<string, object> OpSlayerTask(object game, JsonElement p)
        {
            string masterId = GetStr(p, "master") ?? "MelvorBase:Kuren";
            string actionName = (GetStr(p, "action") ?? "start").ToLowerInvariant();
            var slayer = Bridge.FindComponent(game, "MelvorBase:Slayer", "Tasks");
            if (slayer == null) return Err("SlayerTasksComponent not found");
            var normMaster = Bridge.NormalizeId(masterId);

            object targetMaster = null;
            foreach (var m in Bridge.EnumerateDictionaryValues(Bridge.Prop(slayer, "ActiveMasters")))
            {
                if (string.Equals(Bridge.Prop(Bridge.Prop(m, "Data"), "Id")?.ToString(), normMaster, StringComparison.OrdinalIgnoreCase))
                {
                    targetMaster = m;
                    break;
                }
            }
            if (targetMaster == null) return Err($"SlayerMaster not found: {normMaster}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                switch (actionName)
                {
                    case "start": targetMaster.GetType().GetMethod("StartInitialTask")?.Invoke(targetMaster, null); break;
                    case "reroll": targetMaster.GetType().GetMethod("RerollTask")?.Invoke(targetMaster, null); break;
                    case "extend": targetMaster.GetType().GetMethod("ExtendTask")?.Invoke(targetMaster, null); break;
                    case "auto_on": targetMaster.GetType().GetProperty("AutoSlayerEnabled")?.SetValue(targetMaster, true); break;
                    case "auto_off": targetMaster.GetType().GetProperty("AutoSlayerEnabled")?.SetValue(targetMaster, false); break;
                    default: return Err($"unknown slayer action: {actionName}");
                }
                var cur = Bridge.Prop(targetMaster, "CurrentTask");
                return new Dictionary<string, object>
                {
                    ["ok"] = true,
                    ["master"] = normMaster,
                    ["action"] = actionName,
                    ["enemy"] = Bridge.Prop(cur, "Id")?.ToString(),
                    ["length"] = Bridge.Prop(targetMaster, "TaskLength")
                };
            });
        }

        // ------------------------------------------------------------------
        // Bank & Shop
        // ------------------------------------------------------------------

        private static bool IsInActiveShopCatalog(object shop, string normId)
        {
            if (shop == null || string.IsNullOrWhiteSpace(normId)) return false;
            var purchases = Bridge.Prop(shop, "Purchases") as IEnumerable;
            if (purchases == null) return true;
            foreach (var sp in purchases)
            {
                var id = Bridge.Prop(sp, "Id")?.ToString();
                if (string.Equals(id, normId, StringComparison.OrdinalIgnoreCase))
                    return true;
            }
            return false;
        }

        private static void CollectShopPrereqs(
            object sp,
            HashSet<string> visited,
            List<(object Sp, int MinAmount)> ordered,
            int depth = 0)
        {
            if (sp == null || depth > 12) return;
            string sid = Bridge.Prop(sp, "Id")?.ToString() ?? "";
            if (string.IsNullOrWhiteSpace(sid) || !visited.Add(sid)) return;

            var reqs = Bridge.Prop(sp, "Requirements");
            var conds = Bridge.Prop(reqs, "Conditions") as IEnumerable;
            if (conds != null)
            {
                foreach (var c in conds)
                {
                    var reqSp = Bridge.Prop(c, "ShopPurchase");
                    if (reqSp == null) continue;
                    int needAmt = 1;
                    var amtObj = Bridge.Prop(c, "Amount");
                    if (amtObj != null)
                    {
                        try { needAmt = Math.Max(1, Convert.ToInt32(amtObj)); }
                        catch { }
                    }
                    CollectShopPrereqs(reqSp, visited, ordered, depth + 1);
                    ordered.Add((reqSp, needAmt));
                }
            }
        }

        private static Dictionary<string, object> ExecuteSingleShopPurchase(
            object shop,
            object sp,
            int qty,
            bool buyMax,
            bool skipIfPurchased,
            bool allowUnlisted)
        {
            string normId = Bridge.Prop(sp, "Id")?.ToString() ?? "";
            var getPurchased = shop.GetType().GetMethod("GetUpgradesPurchased");
            var getCostTracker = shop.GetType().GetMethod("GetPurchaseCostTracker");
            var getCosts = shop.GetType().GetMethod("GetPurchaseCosts");
            var capQtyMethod = shop.GetType().GetMethod("CapPurchaseQuantity");
            var processMethod = shop.GetType().GetMethod("ProcessPurchase");

            if (!allowUnlisted && !IsInActiveShopCatalog(shop, normId))
            {
                return new Dictionary<string, object>
                {
                    ["ok"] = false,
                    ["purchase"] = normId,
                    ["error_code"] = "UnlistedShopPurchase",
                    ["error"] = $"ShopPurchase '{normId}' is unlisted/deprecated (not in active Shop.Purchases). Tool upgrades now use separate Head/Handle/Binding/Pole/Line/Hook purchases (e.g. MithrilPickaxeHead, YewFishingPole). Pass allow_unlisted=true only if intentional."
                };
            }

            int bought = getPurchased != null && getPurchased.Invoke(shop, new[] { sp }) is int bp ? bp : 0;
            int limit = Convert.ToInt32(Bridge.Prop(sp, "DefaultBuyLimit") ?? 0);
            if (limit > 0 && bought >= limit)
            {
                if (skipIfPurchased)
                {
                    return new Dictionary<string, object>
                    {
                        ["ok"] = true,
                        ["already_purchased"] = true,
                        ["skipped"] = true,
                        ["result"] = "AlreadyPurchased",
                        ["purchase"] = normId,
                        ["purchased"] = bought,
                        ["buy_limit"] = limit,
                        ["quantity"] = 0
                    };
                }
                return new Dictionary<string, object>
                {
                    ["ok"] = false,
                    ["purchase"] = normId,
                    ["purchased"] = bought,
                    ["buy_limit"] = limit,
                    ["error_code"] = "PurchaseLimitReached",
                    ["error"] = $"PurchaseLimitReached for {normId}: already purchased {bought}/{limit}"
                };
            }

            var reqs = Bridge.Prop(sp, "Requirements");
            bool reqsMet = reqs == null || (Bridge.Prop(reqs, "AreMet") is bool rm && rm);
            if (!reqsMet)
            {
                var unmet = StateQueries.DescribeUnmetConditions(reqs);
                string detail = unmet.Count > 0 ? string.Join("; ", unmet) : "requirements not met";
                return new Dictionary<string, object>
                {
                    ["ok"] = false,
                    ["purchase"] = normId,
                    ["result"] = "RequirementsNotMet",
                    ["error_code"] = "RequirementsNotMet",
                    ["missing_requirements"] = unmet,
                    ["error"] = $"RequirementsNotMet for {normId}: {detail}"
                };
            }

            object tracker = null;
            int maxAff = 0;
            try
            {
                tracker = getCostTracker?.Invoke(shop, new[] { sp });
                maxAff = StateQueries.GetTrackerMaxAffordable(tracker);
            }
            catch { }

            int effQty = buyMax ? maxAff : Math.Max(1, qty);
            if (capQtyMethod != null && effQty > 0)
            {
                try
                {
                    if (capQtyMethod.Invoke(shop, new[] { sp, (object)effQty }) is int capped)
                        effQty = capped;
                }
                catch { }
            }
            else if (limit > 0)
            {
                effQty = Math.Min(effQty, Math.Max(0, limit - bought));
            }

            if (effQty <= 0)
            {
                StateQueries.ReadCostTrackerDetails(tracker, 1, out _, out _, out var shortages0);
                string errCode0 = maxAff <= 0 ? "CantAfford" : "PurchaseLimitReached";
                string errMsg0 = shortages0.Count > 0
                    ? $"{errCode0} for {normId}: {string.Join(", ", shortages0)}"
                    : $"{errCode0} for {normId} (bought {bought}/{limit}, max_affordable={maxAff})";
                return new Dictionary<string, object>
                {
                    ["ok"] = false,
                    ["purchase"] = normId,
                    ["purchased"] = bought,
                    ["buy_limit"] = limit,
                    ["max_affordable"] = maxAff,
                    ["missing_costs"] = shortages0,
                    ["error_code"] = errCode0,
                    ["error"] = errMsg0
                };
            }

            string preVal = null;
            try
            {
                var tx = getCosts?.Invoke(shop, new[] { sp, (object)effQty });
                preVal = tx?.GetType().GetMethod("Validate")?.Invoke(tx, null)?.ToString();
            }
            catch { }

            if (!string.IsNullOrEmpty(preVal) && preVal != "Success")
            {
                StateQueries.ReadCostTrackerDetails(tracker, effQty, out _, out _, out var shortages);
                string shortText = shortages.Count > 0 ? string.Join(", ", shortages) : $"max_affordable={maxAff}";
                return new Dictionary<string, object>
                {
                    ["ok"] = false,
                    ["purchase"] = normId,
                    ["quantity"] = effQty,
                    ["max_affordable"] = maxAff,
                    ["result"] = preVal,
                    ["error_code"] = preVal,
                    ["missing_costs"] = shortages,
                    ["error"] = $"{preVal} for {normId} x{effQty}: {shortText}"
                };
            }

            var res = processMethod?.Invoke(shop, new[] { sp, (object)effQty });
            string resStr = res?.ToString() ?? "Unknown";
            bool ok = resStr == "Success";
            int newBought = getPurchased != null && getPurchased.Invoke(shop, new[] { sp }) is int nbp ? nbp : bought;
            var outDict = new Dictionary<string, object>
            {
                ["ok"] = ok,
                ["result"] = resStr,
                ["purchase"] = normId,
                ["quantity"] = effQty,
                ["purchased"] = newBought,
                ["buy_limit"] = limit
            };
            if (!ok)
            {
                StateQueries.ReadCostTrackerDetails(tracker, effQty, out _, out _, out var postShortages);
                outDict["error_code"] = resStr;
                outDict["missing_costs"] = postShortages;
                outDict["error"] = postShortages.Count > 0
                    ? $"{resStr} for {normId} x{effQty}: {string.Join(", ", postShortages)}"
                    : $"ProcessPurchase returned {resStr} for {normId} x{effQty}";
            }
            return outDict;
        }

        private static Dictionary<string, object> OpShopBuy(object game, JsonElement p)
        {
            string purchaseId = GetStr(p, "purchase") ?? GetStr(p, "id");
            int qty = GetInt(p, "quantity", 1);
            bool buyMax = GetBool(p, "max", false);
            bool skipIfPurchased = GetBool(p, "skip_if_purchased", true);
            bool buyPrereqs = GetBool(p, "buy_prereqs", false) || GetBool(p, "auto_prereqs", false);
            bool allowUnlisted = GetBool(p, "allow_unlisted", false);
            if (string.IsNullOrWhiteSpace(purchaseId)) return Err("missing 'purchase'");

            var shop = Bridge.FindComponent(game, "MelvorBase:Shop", "Shop");
            var sp = Bridge.LookupDataObject(game, "ShopPurchase", purchaseId);
            if (shop == null || sp == null) return Err($"ShopPurchase not found: {purchaseId}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var prereqsBought = new List<string>();
                if (buyPrereqs)
                {
                    var getPurchased = shop.GetType().GetMethod("GetUpgradesPurchased");
                    var ordered = new List<(object Sp, int MinAmount)>();
                    CollectShopPrereqs(sp, new HashSet<string>(StringComparer.OrdinalIgnoreCase), ordered);
                    foreach (var (preSp, minAmt) in ordered)
                    {
                        int haveBought = getPurchased != null && getPurchased.Invoke(shop, new[] { preSp }) is int pbp ? pbp : 0;
                        if (haveBought >= minAmt) continue;
                        var preRes = ExecuteSingleShopPurchase(shop, preSp, minAmt - haveBought, false, true, allowUnlisted);
                        bool preOk = preRes.TryGetValue("ok", out var po) && po is bool pb && pb;
                        if (!preOk)
                        {
                            preRes["failed_prereq_for"] = Bridge.NormalizeId(purchaseId);
                            if (prereqsBought.Count > 0) preRes["prereqs_bought"] = prereqsBought;
                            return preRes;
                        }
                        if (!(preRes.TryGetValue("already_purchased", out var ap) && ap is bool ab && ab))
                            prereqsBought.Add(Bridge.Prop(preSp, "Id")?.ToString() ?? "");
                    }
                }

                var finalRes = ExecuteSingleShopPurchase(shop, sp, qty, buyMax, skipIfPurchased, allowUnlisted);
                if (prereqsBought.Count > 0)
                    finalRes["prereqs_bought"] = prereqsBought;
                return finalRes;
            });
        }

        private static Dictionary<string, object> OpBankSell(object game, JsonElement p)
        {
            string itemId = GetStr(p, "item");
            int qty = GetInt(p, "quantity", -1);
            var sale = Bridge.FindComponent(game, "MelvorBase:Bank", "ItemSales");
            var item = Bridge.LookupDataObject(game, "Item", itemId);
            if (sale == null || item == null) return Err($"Item or ItemSaleComponent not found: {itemId}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                int have = Bridge.GetBankItemQuantity(game, itemId);
                int sellQty = qty <= 0 ? have : Math.Min(have, qty);
                if (sellQty <= 0) return Err($"no quantity of {itemId} to sell");
                var stats = sale.GetType().GetMethod("GetItemStats")?.Invoke(sale, new[] { item });
                sale.GetType().GetMethod("SellItem")?.Invoke(sale, new[] { item, stats, sellQty });
                return new Dictionary<string, object> { ["ok"] = true, ["sold"] = sellQty, ["item"] = Bridge.NormalizeId(itemId) };
            });
        }

        private static Dictionary<string, object> OpBankOpen(object game, JsonElement p)
        {
            string itemId = GetStr(p, "item");
            int qty = GetInt(p, "quantity", -1);
            var opening = Bridge.FindComponent(game, "MelvorBase:Bank", "ItemOpening");
            var item = Bridge.LookupDataObject(game, "Item", itemId);
            if (opening == null || item == null) return Err($"Item or ItemOpeningComponent not found: {itemId}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                int have = Bridge.GetBankItemQuantity(game, itemId);
                int openQty = qty <= 0 ? have : Math.Min(have, qty);
                if (openQty <= 0) return Err($"no quantity of {itemId} to open");
                opening.GetType().GetMethod("OpenItem")?.Invoke(opening, new[] { item, (object)openQty });
                return new Dictionary<string, object> { ["ok"] = true, ["opened"] = openQty, ["item"] = Bridge.NormalizeId(itemId) };
            });
        }

        private static Dictionary<string, object> OpBankBury(object game, JsonElement p)
        {
            string itemId = GetStr(p, "item");
            int qty = GetInt(p, "quantity", -1);
            var burying = Bridge.FindComponent(game, "MelvorBase:Bank", "ItemBurying");
            var item = Bridge.LookupDataObject(game, "Item", itemId);
            if (burying == null || item == null) return Err($"Item or ItemBuryingComponent not found: {itemId}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                int have = Bridge.GetBankItemQuantity(game, itemId);
                int buryQty = qty <= 0 ? have : Math.Min(have, qty);
                if (buryQty <= 0) return Err($"no quantity of {itemId} to bury");
                var stats = burying.GetType().GetMethod("GetItemStats")?.Invoke(burying, new[] { item });
                burying.GetType().GetMethod("BuryItem")?.Invoke(burying, new[] { item, stats, buryQty });
                return new Dictionary<string, object> { ["ok"] = true, ["buried"] = buryQty, ["item"] = Bridge.NormalizeId(itemId) };
            });
        }

        private static Dictionary<string, object> OpBankUpgrade(object game, JsonElement p)
        {
            string upId = GetStr(p, "upgrade");
            int qty = GetInt(p, "quantity", 1);
            var upgComp = Bridge.FindComponent(game, "MelvorBase:Bank", "ItemUpgrading");
            var upg = Bridge.LookupDataObject(game, "ItemUpgrade", upId);
            if (upgComp == null || upg == null) return Err($"ItemUpgrade not found: {upId}");

            bool ok = (bool)Bridge.RunOnMain(() =>
            {
                var res = upgComp.GetType().GetMethod("ExecuteUpgrade")?.Invoke(upgComp, new[] { upg, (object)qty });
                return res is bool b && b;
            });
            return new Dictionary<string, object> { ["ok"] = ok, ["upgrade"] = Bridge.NormalizeId(upId), ["quantity"] = qty };
        }

        // ------------------------------------------------------------------
        // Quests
        // ------------------------------------------------------------------

        private static object FindActiveQuest(object game, string questId, out object qComp)
        {
            qComp = Bridge.FindComponent(game, "MelvorBase:Quests", "Quests");
            if (qComp == null || string.IsNullOrWhiteSpace(questId)) return null;
            var nid = Bridge.NormalizeId(questId);
            foreach (var aq in Bridge.EnumerateDictionaryValues(Bridge.Prop(qComp, "ActiveQuests")))
            {
                var id = Bridge.Prop(Bridge.Prop(aq, "Data"), "Id")?.ToString();
                if (string.Equals(id, nid, StringComparison.OrdinalIgnoreCase))
                    return aq;
            }
            return null;
        }

        private static Dictionary<string, object> OpQuestStart(object game, JsonElement p)
        {
            string qid = GetStr(p, "quest");
            bool skipIfStarted = GetBool(p, "skip_if_started", true);
            var aq = FindActiveQuest(game, qid, out _);
            if (aq == null) return Err($"quest not found: {qid}");

            var normQ = Bridge.NormalizeId(qid);
            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                string curState = Bridge.Prop(aq, "State")?.ToString() ?? "";
                if (string.Equals(curState, "InProgress", StringComparison.OrdinalIgnoreCase)
                    || string.Equals(curState, "Completed", StringComparison.OrdinalIgnoreCase)
                    || string.Equals(curState, "Claimed", StringComparison.OrdinalIgnoreCase))
                {
                    if (skipIfStarted)
                    {
                        return new Dictionary<string, object>
                        {
                            ["ok"] = true,
                            ["already_started"] = true,
                            ["skipped"] = true,
                            ["quest"] = normQ,
                            ["state"] = curState
                        };
                    }
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["quest"] = normQ,
                        ["state"] = curState,
                        ["error_code"] = "QuestAlreadyStarted",
                        ["error"] = $"Quest {normQ} has already been started (state={curState})"
                    };
                }

                var data = Bridge.Prop(aq, "Data");
                var reqs = Bridge.Prop(data, "Requirements");
                bool reqsMet = reqs == null || (Bridge.Prop(reqs, "AreMet") is bool rm && rm);
                if (!reqsMet)
                {
                    var unmet = StateQueries.DescribeUnmetConditions(reqs);
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["quest"] = normQ,
                        ["state"] = curState,
                        ["error_code"] = "RequirementsNotMet",
                        ["missing_requirements"] = unmet,
                        ["error"] = $"RequirementsNotMet for {normQ}: {(unmet.Count > 0 ? string.Join("; ", unmet) : "prerequisites not met")}"
                    };
                }

                try
                {
                    aq.GetType().GetMethod("Start", Type.EmptyTypes)?.Invoke(aq, null);
                }
                catch (Exception ex)
                {
                    var inner = ex is TargetInvocationException tie && tie.InnerException != null ? tie.InnerException : ex;
                    return new Dictionary<string, object>
                    {
                        ["ok"] = false,
                        ["quest"] = normQ,
                        ["state"] = Bridge.Prop(aq, "State")?.ToString(),
                        ["error_code"] = inner.GetType().Name,
                        ["error"] = $"quest_start {normQ} failed: {inner.Message}"
                    };
                }

                return new Dictionary<string, object>
                {
                    ["ok"] = true,
                    ["quest"] = normQ,
                    ["state"] = Bridge.Prop(aq, "State")?.ToString()
                };
            });
        }

        private static Dictionary<string, object> OpQuestSubmit(object game, JsonElement p)
        {
            string qid = GetStr(p, "quest");
            string stepId = GetStr(p, "step");
            string taskId = GetStr(p, "task");
            var aq = FindActiveQuest(game, qid, out var qComp);
            if (aq == null) return Err($"quest not found: {qid}");

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var steps = Bridge.Prop(aq, "ActiveSteps") as IEnumerable;
                if (steps != null)
                {
                    foreach (var step in steps)
                    {
                        var sid = Bridge.Prop(step, "Id")?.ToString();
                        if (stepId != null && sid != stepId) continue;
                        if (stepId == null && Bridge.Prop(step, "State")?.ToString() != "Active") continue;
                        var tasks = Bridge.Prop(step, "ActiveTasks") as IEnumerable;
                        if (tasks == null) continue;
                        foreach (var task in tasks)
                        {
                            var tid = Bridge.Prop(task, "Id")?.ToString();
                            if (taskId != null && tid != taskId) continue;
                            bool costsMet = Bridge.Prop(task, "CostsMet") is bool cm && cm;
                            if (taskId == null && costsMet) continue;
                            var ok = qComp.GetType().GetMethod("ExecuteTaskCosts")?.Invoke(qComp, new[] { task });
                            bool submitted = ok is bool b && b;
                            return new Dictionary<string, object>
                            {
                                ["ok"] = submitted,
                                ["quest"] = Bridge.NormalizeId(qid),
                                ["step"] = sid,
                                ["task"] = tid,
                                ["quest_state"] = Bridge.Prop(aq, "State")?.ToString()
                            };
                        }
                    }
                }
                return Err($"no active task awaiting cost submission on {qid}");
            });
        }

        private static Dictionary<string, object> OpQuestConfirm(object game, JsonElement p)
        {
            string qid = GetStr(p, "quest");
            var aq = FindActiveQuest(game, qid, out _);
            if (aq == null) return Err($"quest not found: {qid}");
            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                int confirmed = 0;
                var steps = Bridge.Prop(aq, "ActiveSteps") as IEnumerable;
                if (steps != null)
                {
                    foreach (var step in steps)
                    {
                        if (Bridge.Prop(step, "State")?.ToString() != "Active") continue;
                        var tasks = Bridge.Prop(step, "ActiveTasks") as IEnumerable;
                        if (tasks == null) continue;
                        foreach (var task in tasks)
                        {
                            task.GetType().GetMethod("ConfirmConditionGoals")?.Invoke(task, null);
                            confirmed++;
                        }
                    }
                }
                return new Dictionary<string, object> { ["ok"] = confirmed > 0, ["confirmed_tasks"] = confirmed, ["quest_state"] = Bridge.Prop(aq, "State")?.ToString() };
            });
        }

        private static Dictionary<string, object> OpQuestClaim(object game, JsonElement p)
        {
            string qid = GetStr(p, "quest");
            var aq = FindActiveQuest(game, qid, out var qComp);
            if (aq == null) return Err($"quest not found: {qid}");
            var normQ = Bridge.NormalizeId(qid);
            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                string curState = Bridge.Prop(aq, "State")?.ToString() ?? "";
                if (string.Equals(curState, "Claimed", StringComparison.OrdinalIgnoreCase))
                {
                    return new Dictionary<string, object>
                    {
                        ["ok"] = true,
                        ["claimed"] = true,
                        ["already_claimed"] = true,
                        ["skipped"] = true,
                        ["quest"] = normQ,
                        ["state"] = curState
                    };
                }
                var res = qComp.GetType().GetMethod("ClaimRewards")?.Invoke(qComp, new[] { aq });
                bool claimed = res is bool b && b;
                string afterState = Bridge.Prop(aq, "State")?.ToString() ?? curState;
                var d = new Dictionary<string, object>
                {
                    ["ok"] = claimed,
                    ["claimed"] = claimed,
                    ["quest"] = normQ,
                    ["state"] = afterState
                };
                if (!claimed)
                {
                    d["error_code"] = "QuestNotCompleted";
                    d["error"] = $"Quest {normQ} rewards not claimable yet (state={afterState})";
                }
                return d;
            });
        }

        // ------------------------------------------------------------------
        // Passive Skills: Farming & Ranching
        // ------------------------------------------------------------------

        /// <summary>
        /// Reads a boolean capability of a passive plot (CanPlant / CanWater /
        /// CanHarvest / CanPurchase).
        ///
        /// On Melvor Idle 2 v0.11.9-alpha these are exposed as *methods*, not
        /// properties, so Bridge.Prop(plot, "CanPlant") returned null and every
        /// farming operation silently did nothing (planting 0 plots, buying 0
        /// plots, harvesting 0 plots).
        ///
        /// Tries the property first, then the method. When neither is
        /// readable it returns true and lets the game perform the final
        /// validation, so a refusal surfaces as a caught exception instead of
        /// a silently skipped plot.
        /// </summary>
        private static bool PlotFlag(object plot, string name)
        {
            if (plot == null) return false;
            var type = plot.GetType();
            try
            {
                var prop = type.GetProperty(name);
                if (prop != null && prop.CanRead && prop.PropertyType == typeof(bool))
                {
                    var value = prop.GetValue(plot);
                    if (value is bool b) return b;
                }
            }
            catch { /* fall through to the method form */ }
            try
            {
                var method = type.GetMethod(name, Type.EmptyTypes);
                if (method != null && method.ReturnType == typeof(bool))
                {
                    var value = method.Invoke(plot, null);
                    if (value is bool b) return b;
                }
            }
            catch { /* fall through to the permissive default */ }
            return true;
        }

        /// <summary>
        /// Invokes a parameterless plot action (Plant / Water / Harvest /
        /// Purchase) and reports whether the game accepted it.
        /// </summary>
        private static bool TryPlotAction(object plot, string method, out bool completed)
        {
            completed = false;
            if (plot == null) return false;
            try
            {
                var target = plot.GetType().GetMethod(method, Type.EmptyTypes);
                if (target == null) return false;
                target.Invoke(plot, null);
                completed = true;
                return true;
            }
            catch
            {
                completed = false;
                return false;
            }
        }

        /// <summary>
        /// Invokes a plot method with one argument and reports whether the game
        /// accepted the call.
        /// </summary>
        private static bool TryPlotAction(object plot, string method, object argument, out bool completed)
        {
            completed = false;
            if (plot == null) return false;
            try
            {
                var target = plot.GetType().GetMethod(method, new[] { argument?.GetType() });
                if (target == null) return false;
                target.Invoke(plot, new[] { argument });
                completed = true;
                return true;
            }
            catch
            {
                completed = false;
                return false;
            }
        }

        /// <summary>
        /// Invokes a plot method that returns a boolean and reports the result.
        /// Falls back to <paramref name="fallback"/> when the method is missing
        /// or throws.
        /// </summary>
        private static bool InvokePlotBool(object plot, string method, bool fallback = true)
        {
            if (plot == null) return fallback;
            try
            {
                var target = plot.GetType().GetMethod(method, Type.EmptyTypes);
                if (target == null || target.ReturnType != typeof(bool)) return fallback;
                var value = target.Invoke(plot, null);
                return value is bool b ? b : fallback;
            }
            catch
            {
                return fallback;
            }
        }

        private static Dictionary<string, object> OpFarmingHarvestAll(object game, JsonElement p)
        {
            string catFilter = GetStr(p, "category");
            var farm = Bridge.FindComponent(game, "MelvorBase:Farming", "Passive");
            if (farm == null) return Err("FarmingPassiveComponent not found");
            int harvested = (int)Bridge.RunOnMain(() =>
            {
                int count = 0;
                foreach (var plot in Bridge.EnumerateDictionaryValues(Bridge.Prop(farm, "ActivePlots")))
                {
                    if (!MatchesFarmingCategory(plot, catFilter)) continue;
                    if (PlotFlag(plot, "CanHarvest"))
                    {
                        if (TryPlotAction(plot, "Harvest", out bool done) && done) count++;
                    }
                }
                return count;
            });
            return new Dictionary<string, object> { ["ok"] = true, ["harvested"] = harvested };
        }

        private static Dictionary<string, object> OpFarmingPlantAll(object game, JsonElement p)
        {
            string recipeId = GetStr(p, "recipe");
            string catFilter = GetStr(p, "category");
            if (string.IsNullOrWhiteSpace(recipeId)) return Err("missing 'recipe'");
            var farm = Bridge.FindComponent(game, "MelvorBase:Farming", "Passive");
            var recipe = Bridge.LookupDataObject(game, "FarmingRecipe", recipeId);
            if (farm == null || recipe == null) return Err($"FarmingRecipe not found: {recipeId}");

            string recipeCat = Bridge.Prop(Bridge.Prop(recipe, "Category"), "Id")?.ToString();
            string effectiveCat = string.IsNullOrWhiteSpace(catFilter) ? recipeCat : Bridge.NormalizeId(catFilter);

            int planted = (int)Bridge.RunOnMain(() =>
            {
                int count = 0;
                foreach (var plot in Bridge.EnumerateDictionaryValues(Bridge.Prop(farm, "ActivePlots")))
                {
                    if (!MatchesFarmingCategory(plot, effectiveCat)) continue;
                    if (!(Bridge.Prop(plot, "IsPurchased") is bool isp && isp)) continue;
                    if (PlotFlag(plot, "CanHarvest"))
                        TryPlotAction(plot, "Harvest", out _);
                    // NOTE: ActiveFarmingPlot.CanPlant 需要先 SelectedRecipe != null，
                    // 而 SelectedRecipe 由 SelectRecipe() 设置；必须在检查前先选种。
                    if (!TryPlotAction(plot, "SelectRecipe", recipe, out bool recipeSelected) || !recipeSelected) continue;
                    if (!InvokePlotBool(plot, "CanPlantSelectedRecipe")) continue;
                    if (TryPlotAction(plot, "Plant", out bool planted) && planted) count++;
                }
                return count;
            });
            return new Dictionary<string, object> { ["ok"] = true, ["planted"] = planted, ["recipe"] = Bridge.NormalizeId(recipeId) };
        }

        private static Dictionary<string, object> OpFarmingWaterAll(object game, JsonElement p)
        {
            string catFilter = GetStr(p, "category");
            var farm = Bridge.FindComponent(game, "MelvorBase:Farming", "Passive");
            if (farm == null) return Err("FarmingPassiveComponent not found");
            int watered = (int)Bridge.RunOnMain(() =>
            {
                int count = 0;
                foreach (var plot in Bridge.EnumerateDictionaryValues(Bridge.Prop(farm, "ActivePlots")))
                {
                    if (!MatchesFarmingCategory(plot, catFilter)) continue;
                    if (PlotFlag(plot, "CanWater"))
                    {
                        if (TryPlotAction(plot, "Water", out bool done) && done) count++;
                    }
                }
                return count;
            });
            return new Dictionary<string, object> { ["ok"] = true, ["watered"] = watered };
        }

        private static Dictionary<string, object> OpFarmingPurchasePlots(object game, JsonElement p)
        {
            string catFilter = GetStr(p, "category");
            int maxCount = GetInt(p, "max_count", 10);
            var farm = Bridge.FindComponent(game, "MelvorBase:Farming", "Passive");
            if (farm == null) return Err("FarmingPassiveComponent not found");
            int bought = (int)Bridge.RunOnMain(() =>
            {
                int count = 0;
                foreach (var plot in Bridge.EnumerateDictionaryValues(Bridge.Prop(farm, "ActivePlots")))
                {
                    if (count >= maxCount) break;
                    if (!MatchesFarmingCategory(plot, catFilter)) continue;
                    if (PlotFlag(plot, "CanPurchase"))
                    {
                        TryPlotAction(plot, "Purchase", out _);
                        if (Bridge.Prop(plot, "IsPurchased") is bool isp && isp) count++;
                    }
                }
                return count;
            });
            return new Dictionary<string, object> { ["ok"] = true, ["purchased_plots"] = bought };
        }

        private static Dictionary<string, object> OpFarmingGrainMill(object game, JsonElement p)
        {
            string act = (GetStr(p, "action") ?? "collect").ToLowerInvariant();
            string recipeId = GetStr(p, "recipe");
            var mill = Bridge.FindComponent(game, "MelvorBase:Farming", "GrainMill");
            if (mill == null) return Err("FarmingGrainMillComponent not found");
            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                switch (act)
                {
                    case "collect": mill.GetType().GetMethod("CollectReadyItems")?.Invoke(mill, null); break;
                    case "deposit_all": mill.GetType().GetMethod("DepositAllToGrainMill")?.Invoke(mill, null); break;
                    case "withdraw_all": mill.GetType().GetMethod("WithdrawAllFromGrainMill")?.Invoke(mill, null); break;
                    case "start": mill.GetType().GetMethod("ToggleGrainMillTimer")?.Invoke(mill, new object[] { true }); break;
                    case "stop": mill.GetType().GetMethod("ToggleGrainMillTimer")?.Invoke(mill, new object[] { false }); break;
                    case "select":
                        var opt = FindOption(mill, Bridge.NormalizeId(recipeId));
                        if (opt == null) return Err($"GrainMill recipe not found: {recipeId}");
                        mill.GetType().GetMethod("SelectRecipe")?.Invoke(mill, new[] { opt });
                        break;
                    default: return Err($"unknown grain mill action: {act}");
                }
                return Ok("farming_grain_mill", act);
            });
        }

        private static Dictionary<string, object> OpRanchingMaintain(object game, JsonElement p)
        {
            bool pet = GetBool(p, "pet_all", true);
            bool repair = GetBool(p, "repair_all", true);
            bool cure = GetBool(p, "cure_all", true);
            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            if (ranch == null) return Err("RanchingPassiveComponent not found");
            int cured = (int)Bridge.RunOnMain(() =>
            {
                if (repair) ranch.GetType().GetMethod("RepairAllEnclosures")?.Invoke(ranch, null);
                if (pet) ranch.GetType().GetMethod("PetAllAnimals")?.Invoke(ranch, null);
                int c = 0;
                if (cure)
                {
                    foreach (var land in Bridge.EnumerateDictionaryValues(Bridge.Prop(ranch, "ActiveLand")))
                    {
                        var enc = Bridge.Prop(land, "ActiveEnclosure");
                        var animals = Bridge.Prop(enc, "ActiveAnimals") as IEnumerable;
                        if (animals == null) continue;
                        foreach (var ani in animals)
                        {
                            var isSick = Bridge.Prop(ani, "IsSick") ?? Bridge.Prop(ani, "HasIllness");
                            if (isSick is bool s && s)
                            {
                                ani.GetType().GetMethod("CureIllness")?.Invoke(ani, null);
                                c++;
                            }
                        }
                    }
                }
                return c;
            });
            return new Dictionary<string, object> { ["ok"] = true, ["pet"] = pet, ["repaired"] = repair, ["cured"] = cured };
        }

        private static object FindRanchingLand(object ranch, string landId)
        {
            if (ranch == null || string.IsNullOrWhiteSpace(landId)) return null;
            var normLand = Bridge.NormalizeId(landId);
            foreach (var al in Bridge.EnumerateDictionaryValues(Bridge.Prop(ranch, "ActiveLand")))
            {
                var id = Bridge.Prop(Bridge.Prop(al, "Land"), "Id")?.ToString();
                if (string.Equals(id, normLand, StringComparison.OrdinalIgnoreCase))
                    return al;
            }
            return null;
        }

        private static bool CanAffordRanchingCosts(object ranch, object costs)
        {
            if (costs == null) return true;
            var tx = ranch.GetType().GetMethod("GetBuildCostsTransaction")?.Invoke(ranch, new[] { costs });
            if (tx == null) return true;
            var res = tx.GetType().GetMethod("Validate")?.Invoke(tx, null);
            if (res == null) return false;
            // InventoryWalletTransaction.Validate() returns InventoryWalletTransactionResult enum (Success == 0), not bool.
            return res is bool b ? b : string.Equals(res.ToString(), "Success", StringComparison.OrdinalIgnoreCase);
        }

        private static bool AreRequirementsMet(object dataObj, string reqPropName = "Requirements")
        {
            var reqs = Bridge.Prop(dataObj, reqPropName);
            return reqs == null || (Bridge.Prop(reqs, "AreMet") is bool b && b);
        }

        private static Dictionary<string, object> OpRanchingBuyLand(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            if (string.IsNullOrWhiteSpace(landId)) return Err("missing 'land'");
            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            if (ranch == null) return Err("RanchingPassiveComponent not found");
            var normLand = Bridge.NormalizeId(landId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");
                if (Bridge.Prop(al, "IsPurchased") is bool isp && isp)
                    return new Dictionary<string, object> { ["ok"] = true, ["already_purchased"] = true, ["land"] = normLand };

                var landData = Bridge.Prop(al, "Land");
                if (!AreRequirementsMet(landData))
                    return Err($"requirements not met for land {normLand}");
                if (!CanAffordRanchingCosts(ranch, Bridge.Prop(landData, "Costs")))
                    return Err($"cannot afford land {normLand}");

                al.GetType().GetMethod("PurchaseLand")?.Invoke(al, null);
                bool bought = Bridge.Prop(al, "IsPurchased") is bool isp2 && isp2;
                return new Dictionary<string, object>
                {
                    ["ok"] = bought,
                    ["purchased"] = bought,
                    ["land"] = normLand
                };
            });
        }

        private static Dictionary<string, object> OpRanchingBuyEnclosure(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            string encId = GetStr(p, "enclosure");
            bool autoBuyLand = GetBool(p, "auto_buy_land", false);
            bool replace = GetBool(p, "replace", false);
            if (string.IsNullOrWhiteSpace(landId) || string.IsNullOrWhiteSpace(encId))
                return Err("requires 'land' and 'enclosure'");

            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            var enclosure = Bridge.LookupDataObject(game, "RanchingEnclosure", encId);
            if (ranch == null) return Err("RanchingPassiveComponent not found");
            if (enclosure == null) return Err($"RanchingEnclosure not found: {encId}");

            var normLand = Bridge.NormalizeId(landId);
            var normEnc = Bridge.Prop(enclosure, "Id")?.ToString() ?? Bridge.NormalizeId(encId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");

                if (!(Bridge.Prop(al, "IsPurchased") is bool isp && isp))
                {
                    if (!autoBuyLand)
                        return Err($"land {normLand} is not purchased yet (buy with ranching_buy_land or pass auto_buy_land=true)");
                    var landData = Bridge.Prop(al, "Land");
                    if (!AreRequirementsMet(landData))
                        return Err($"requirements not met to auto-buy land {normLand}");
                    if (!CanAffordRanchingCosts(ranch, Bridge.Prop(landData, "Costs")))
                        return Err($"cannot afford to auto-buy land {normLand}");
                    al.GetType().GetMethod("PurchaseLand")?.Invoke(al, null);
                    if (!(Bridge.Prop(al, "IsPurchased") is bool isp2 && isp2))
                        return Err($"failed to purchase land {normLand}");
                }

                var curEnc = Bridge.Prop(al, "ActiveEnclosure");
                if (curEnc != null)
                {
                    var curData = Bridge.Prop(curEnc, "CurrentEnclosure");
                    var curId = Bridge.Prop(curData, "Id")?.ToString();
                    if (ReferenceEquals(curData, enclosure) || string.Equals(curId, normEnc, StringComparison.OrdinalIgnoreCase))
                        return new Dictionary<string, object> { ["ok"] = true, ["already_built"] = true, ["land"] = normLand, ["enclosure"] = normEnc };

                    // If target is a higher tier of the current enclosure, upgrade in-place without wiping animals!
                    if (curEnc.GetType().GetMethod("IsUpgradeOfCurrent")?.Invoke(curEnc, new[] { enclosure }) is bool isUpg && isUpg)
                    {
                        if (!AreRequirementsMet(enclosure))
                            return Err($"requirements not met to upgrade to {normEnc}");
                        if (!CanAffordRanchingCosts(ranch, Bridge.Prop(enclosure, "Costs")))
                            return Err($"insufficient items/currency to upgrade to {normEnc}");
                        curEnc.GetType().GetMethod("UpgradeTo")?.Invoke(curEnc, new[] { enclosure });
                        var afterId = Bridge.Prop(Bridge.Prop(curEnc, "CurrentEnclosure"), "Id")?.ToString();
                        bool upgraded = string.Equals(afterId, normEnc, StringComparison.OrdinalIgnoreCase);
                        return new Dictionary<string, object> { ["ok"] = upgraded, ["upgraded"] = upgraded, ["land"] = normLand, ["enclosure"] = afterId ?? normEnc };
                    }

                    int animalCnt = 0;
                    if (Bridge.Prop(curEnc, "ActiveAnimals") is IEnumerable aniEnum)
                        foreach (var _ in aniEnum) animalCnt++;
                    if (animalCnt > 0 && !replace)
                        return Err($"land {normLand} already has {curId} with {animalCnt} animal(s); pass replace=true to replace it (removes animals)");
                }

                if (!AreRequirementsMet(enclosure))
                    return Err($"requirements not met for enclosure {normEnc}");
                if (!CanAffordRanchingCosts(ranch, Bridge.Prop(enclosure, "Costs")))
                    return Err($"insufficient items/currency to build enclosure {normEnc}");

                al.GetType().GetMethod("BuildEnclosure")?.Invoke(al, new[] { enclosure });
                var builtEnc = Bridge.Prop(al, "ActiveEnclosure");
                var builtId = Bridge.Prop(Bridge.Prop(builtEnc, "CurrentEnclosure"), "Id")?.ToString();
                bool ok = string.Equals(builtId, normEnc, StringComparison.OrdinalIgnoreCase);
                return new Dictionary<string, object>
                {
                    ["ok"] = ok,
                    ["built"] = ok,
                    ["land"] = normLand,
                    ["enclosure"] = builtId ?? normEnc,
                    ["animal_limit"] = Bridge.Prop(Bridge.Prop(builtEnc, "CurrentEnclosure"), "AnimalLimit")
                };
            });
        }

        private static Dictionary<string, object> OpRanchingUpgradeEnclosure(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            string encId = GetStr(p, "enclosure");
            if (string.IsNullOrWhiteSpace(landId)) return Err("missing 'land'");

            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            if (ranch == null) return Err("RanchingPassiveComponent not found");
            var normLand = Bridge.NormalizeId(landId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");
                var curEnc = Bridge.Prop(al, "ActiveEnclosure");
                if (curEnc == null) return Err($"no enclosure built on land {normLand}");

                object target = string.IsNullOrWhiteSpace(encId)
                    ? Bridge.Prop(curEnc, "NextEnclosure")
                    : Bridge.LookupDataObject(game, "RanchingEnclosure", encId);
                if (target == null)
                    return Err(string.IsNullOrWhiteSpace(encId) ? $"enclosure on {normLand} is already max tier" : $"RanchingEnclosure not found: {encId}");

                var targetId = Bridge.Prop(target, "Id")?.ToString();
                if (!(curEnc.GetType().GetMethod("IsUpgradeOfCurrent")?.Invoke(curEnc, new[] { target }) is bool isUpg && isUpg))
                    return Err($"{targetId} is not an upgrade of current enclosure {Bridge.Prop(Bridge.Prop(curEnc, "CurrentEnclosure"), "Id")}");

                if (!AreRequirementsMet(target))
                    return Err($"requirements not met for enclosure upgrade {targetId}");
                if (!CanAffordRanchingCosts(ranch, Bridge.Prop(target, "Costs")))
                    return Err($"insufficient items/currency to upgrade to {targetId}");

                curEnc.GetType().GetMethod("UpgradeTo")?.Invoke(curEnc, new[] { target });
                var afterId = Bridge.Prop(Bridge.Prop(curEnc, "CurrentEnclosure"), "Id")?.ToString();
                bool ok = string.Equals(afterId, targetId, StringComparison.OrdinalIgnoreCase);
                return new Dictionary<string, object>
                {
                    ["ok"] = ok,
                    ["upgraded"] = ok,
                    ["land"] = normLand,
                    ["enclosure"] = afterId,
                    ["animal_limit"] = Bridge.Prop(Bridge.Prop(curEnc, "CurrentEnclosure"), "AnimalLimit")
                };
            });
        }

        private static Dictionary<string, object> OpRanchingRemoveEnclosure(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            bool force = GetBool(p, "force", false);
            if (string.IsNullOrWhiteSpace(landId)) return Err("missing 'land'");

            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            if (ranch == null) return Err("RanchingPassiveComponent not found");
            var normLand = Bridge.NormalizeId(landId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");
                var curEnc = Bridge.Prop(al, "ActiveEnclosure");
                if (curEnc == null) return Err($"no enclosure built on land {normLand}");

                int animalCnt = 0;
                if (Bridge.Prop(curEnc, "ActiveAnimals") is IEnumerable aniEnum)
                    foreach (var _ in aniEnum) animalCnt++;
                if (animalCnt > 0 && !force)
                    return Err($"enclosure on {normLand} still has {animalCnt} animal(s); pass force=true to remove");

                if (animalCnt > 0)
                    curEnc.GetType().GetMethod("RemoveAllAnimals")?.Invoke(curEnc, null);
                al.GetType().GetMethod("RemoveEnclosure")?.Invoke(al, null);
                return new Dictionary<string, object> { ["ok"] = Bridge.Prop(al, "ActiveEnclosure") == null, ["land"] = normLand };
            });
        }

        private static Dictionary<string, object> OpRanchingBuyEnclosureUpgrade(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            string upgId = GetStr(p, "upgrade");
            if (string.IsNullOrWhiteSpace(landId) || string.IsNullOrWhiteSpace(upgId))
                return Err("requires 'land' and 'upgrade'");

            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            var upg = Bridge.LookupDataObject(game, "RanchingEnclosureUpgrade", upgId);
            if (ranch == null) return Err("RanchingPassiveComponent not found");
            if (upg == null) return Err($"RanchingEnclosureUpgrade not found: {upgId}");

            var normLand = Bridge.NormalizeId(landId);
            var normUpg = Bridge.Prop(upg, "Id")?.ToString() ?? Bridge.NormalizeId(upgId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");
                var enc = Bridge.Prop(al, "ActiveEnclosure");
                if (enc == null) return Err($"no enclosure built on land {normLand}");

                if (Bridge.Prop(enc, "ActiveUpgrades") is IEnumerable upgEnum)
                {
                    foreach (var u in upgEnum)
                    {
                        if (ReferenceEquals(u, upg) || string.Equals(Bridge.Prop(u, "Id")?.ToString(), normUpg, StringComparison.OrdinalIgnoreCase))
                            return new Dictionary<string, object> { ["ok"] = true, ["already_owned"] = true, ["land"] = normLand, ["upgrade"] = normUpg };
                    }
                }

                if (!AreRequirementsMet(upg) || !AreRequirementsMet(upg, "DisplayRequirements"))
                    return Err($"requirements not met for enclosure upgrade {normUpg}");
                if (!CanAffordRanchingCosts(ranch, Bridge.Prop(upg, "Costs")))
                    return Err($"insufficient items/currency to buy enclosure upgrade {normUpg}");

                enc.GetType().GetMethod("PurchaseEnclosureUpgrade")?.Invoke(enc, new[] { upg });
                bool owned = false;
                if (Bridge.Prop(enc, "ActiveUpgrades") is IEnumerable upgAfter)
                {
                    foreach (var u in upgAfter)
                        if (ReferenceEquals(u, upg) || string.Equals(Bridge.Prop(u, "Id")?.ToString(), normUpg, StringComparison.OrdinalIgnoreCase))
                        { owned = true; break; }
                }
                return new Dictionary<string, object> { ["ok"] = owned, ["purchased"] = owned, ["land"] = normLand, ["upgrade"] = normUpg };
            });
        }

        private static Dictionary<string, object> OpRanchingBuyAnimal(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            string animalId = GetStr(p, "animal");
            int qty = Math.Max(1, GetInt(p, "quantity", 1));
            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            var animal = Bridge.LookupDataObject(game, "RanchingAnimal", animalId);
            if (ranch == null || animal == null) return Err($"RanchingAnimal not found: {animalId}");
            var normLand = Bridge.NormalizeId(landId);
            var normAnimal = Bridge.Prop(animal, "Id")?.ToString() ?? Bridge.NormalizeId(animalId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");
                if (!(Bridge.Prop(al, "IsPurchased") is bool isp && isp))
                    return Err($"land {normLand} is not purchased yet");
                var enc = Bridge.Prop(al, "ActiveEnclosure");
                if (enc == null) return Err($"no enclosure built on land {normLand}");

                var curEnc = Bridge.Prop(enc, "CurrentEnclosure");
                var allowed = new List<string>();
                bool supportsAnimal = false;
                if (Bridge.Prop(curEnc, "Animals") is IEnumerable aEnum)
                {
                    foreach (var a in aEnum)
                    {
                        var aid = Bridge.Prop(a, "Id")?.ToString();
                        if (aid != null) allowed.Add(aid);
                        if (ReferenceEquals(a, animal) || string.Equals(aid, normAnimal, StringComparison.OrdinalIgnoreCase))
                            supportsAnimal = true;
                    }
                }
                if (!supportsAnimal)
                    return Err($"enclosure {Bridge.Prop(curEnc, "Id")} on {normLand} does not accept {normAnimal}; allowed=[{string.Join(", ", allowed)}]");
                if (!AreRequirementsMet(animal))
                    return Err($"requirements not met for animal {normAnimal}");

                int addedCount = 0;
                var canAddM = enc.GetType().GetMethod("CanAddNewAnimal");
                var addM = enc.GetType().GetMethod("AddNewAnimal");
                for (int i = 0; i < qty; i++)
                {
                    if (!(canAddM?.Invoke(enc, new[] { animal }) is bool can && can))
                    {
                        if (addedCount == 0) return Err($"enclosure on {normLand} is full or cannot add {normAnimal}");
                        break;
                    }
                    if (addM?.Invoke(enc, new[] { animal, (object)false }) is bool ok && ok)
                        addedCount++;
                    else
                    {
                        if (addedCount == 0) return Err($"cannot afford {normAnimal} on {normLand}");
                        break;
                    }
                }
                return new Dictionary<string, object>
                {
                    ["ok"] = addedCount > 0,
                    ["added"] = addedCount,
                    ["requested"] = qty,
                    ["land"] = normLand,
                    ["animal"] = normAnimal
                };
            });
        }

        private static Dictionary<string, object> OpRanchingSellAnimal(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            string animalId = GetStr(p, "animal");
            int count = Math.Max(1, GetInt(p, "count", 1));
            if (string.IsNullOrWhiteSpace(landId)) return Err("missing 'land'");

            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            if (ranch == null) return Err("RanchingPassiveComponent not found");
            var normLand = Bridge.NormalizeId(landId);
            var normAnimal = string.IsNullOrWhiteSpace(animalId) ? null : Bridge.NormalizeId(animalId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");
                var enc = Bridge.Prop(al, "ActiveEnclosure");
                if (enc == null) return Err($"no enclosure built on land {normLand}");

                var matches = new List<object>();
                if (Bridge.Prop(enc, "ActiveAnimals") is IEnumerable aniEnum)
                {
                    foreach (var ani in aniEnum)
                    {
                        var rid = Bridge.Prop(Bridge.Prop(ani, "Recipe"), "Id")?.ToString();
                        if (normAnimal == null || string.Equals(rid, normAnimal, StringComparison.OrdinalIgnoreCase))
                            matches.Add(ani);
                    }
                }
                int sold = 0;
                var sellM = enc.GetType().GetMethod("SellAnimal");
                foreach (var ani in matches)
                {
                    if (sold >= count) break;
                    sellM?.Invoke(enc, new[] { ani });
                    sold++;
                }
                return new Dictionary<string, object> { ["ok"] = sold > 0, ["sold"] = sold, ["land"] = normLand, ["animal"] = normAnimal };
            });
        }

        private static Dictionary<string, object> OpRanchingToggleAutobuy(object game, JsonElement p)
        {
            string landId = GetStr(p, "land");
            string animalId = GetStr(p, "animal");
            bool enabled = GetBool(p, "enabled", true);
            if (string.IsNullOrWhiteSpace(landId) || string.IsNullOrWhiteSpace(animalId))
                return Err("requires 'land' and 'animal'");

            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            var animal = Bridge.LookupDataObject(game, "RanchingAnimal", animalId);
            if (ranch == null || animal == null) return Err($"RanchingAnimal not found: {animalId}");
            var normLand = Bridge.NormalizeId(landId);

            return (Dictionary<string, object>)Bridge.RunOnMain(() =>
            {
                var al = FindRanchingLand(ranch, normLand);
                if (al == null) return Err($"RanchingLand not found: {normLand}");
                var enc = Bridge.Prop(al, "ActiveEnclosure");
                if (enc == null) return Err($"no enclosure built on land {normLand}");
                enc.GetType().GetMethod("ToggleAutoBuyForAnimal")?.Invoke(enc, new[] { animal, (object)enabled });
                return new Dictionary<string, object>
                {
                    ["ok"] = true,
                    ["land"] = normLand,
                    ["animal"] = Bridge.Prop(animal, "Id")?.ToString(),
                    ["auto_buy"] = enabled
                };
            });
        }

        private static Dictionary<string, object> OpRanchingToggleTreat(object game, JsonElement p)
        {
            string itemId = GetStr(p, "item");
            var ranch = Bridge.FindComponent(game, "MelvorBase:Ranching", "Passive");
            var item = Bridge.LookupDataObject(game, "Item", itemId);
            if (ranch == null || item == null) return Err($"Item not found: {itemId}");
            Bridge.RunOnMain(() => { ranch.GetType().GetMethod("ToggleTreat")?.Invoke(ranch, new[] { item }); return null; });
            return Ok("ranching_toggle_treat", Bridge.NormalizeId(itemId));
        }

        // ------------------------------------------------------------------
        // Helper lookup methods
        // ------------------------------------------------------------------

        private static bool MatchesFarmingCategory(object plot, string catFilter)
        {
            if (string.IsNullOrWhiteSpace(catFilter)) return true;
            var catId = Bridge.Prop(Bridge.Prop(Bridge.Prop(plot, "Plot"), "Category"), "Id")?.ToString() ?? "";
            return catId.IndexOf(catFilter.Split(':')[^1], StringComparison.OrdinalIgnoreCase) >= 0;
        }

        private static object AutoDetectEquipmentSlot(object game, object item)
        {
            // Look through Combat.Equipment.ActiveSlots to find a slot whose accepted type matches item's EquipmentCapability.Type
            var eq = Bridge.FindComponent(game, "MelvorBase:Combat", "Equipment");
            var caps = Bridge.Prop(item, "Capabilities");
            object eqCap = null;
            if (caps != null)
            {
                foreach (var c in Bridge.EnumerateDictionaryValues(caps))
                {
                    if (c.GetType().Name == "EquipmentCapability") { eqCap = c; break; }
                }
            }
            var eqType = Bridge.Prop(eqCap, "Type");
            var eqTypeId = Bridge.Prop(eqType, "Id")?.ToString();
            if (eqTypeId == null) return null;

            foreach (var activeSlot in Bridge.EnumerateDictionaryValues(Bridge.Prop(eq, "ActiveSlots") ?? Bridge.Field(eq, "_activeSlots")))
            {
                var slot = Bridge.Prop(activeSlot, "Slot");
                var slotTypeId = Bridge.Prop(Bridge.Prop(slot, "Type"), "Id")?.ToString()
                    ?? Bridge.Prop(slot, "Id")?.ToString();
                if (string.Equals(slotTypeId, eqTypeId, StringComparison.OrdinalIgnoreCase))
                    return slot;
            }
            // Fallback: try direct lookup by EquipmentSlot with same short name
            return Bridge.LookupDataObject(game, "EquipmentSlot", eqTypeId);
        }

        private static bool IsStackableEquipment(object item)
        {
            var caps = Bridge.Prop(item, "Capabilities");
            if (caps == null) return false;
            foreach (var c in Bridge.EnumerateDictionaryValues(caps))
            {
                if (c.GetType().Name == "EquipmentCapability")
                    return Bridge.Prop(c, "CanEquipQuantity") is bool b && b;
            }
            return false;
        }

        private static object AutoDetectToolbeltSlot(object toolbeltComp, object item)
        {
            var caps = Bridge.Prop(item, "Capabilities");
            object tbCap = null;
            if (caps != null)
            {
                foreach (var c in Bridge.EnumerateDictionaryValues(caps))
                {
                    if (c.GetType().Name == "ToolbeltCapability") { tbCap = c; break; }
                }
            }
            var slotTypeId = Bridge.Prop(
                Bridge.Prop(tbCap, "FitsInSlot") ?? Bridge.Prop(tbCap, "Type") ?? Bridge.Prop(tbCap, "SlotType"),
                "Id")?.ToString();
            foreach (var activeSlot in Bridge.EnumerateDictionaryValues(Bridge.Prop(toolbeltComp, "ActiveSlots") ?? Bridge.Field(toolbeltComp, "_activeSlots")))
            {
                var slot = Bridge.Prop(activeSlot, "Slot");
                var stId = Bridge.Prop(
                    Bridge.Prop(slot, "FitsType") ?? Bridge.Prop(slot, "Type") ?? Bridge.Prop(slot, "SlotType"),
                    "Id")?.ToString();
                if (slotTypeId != null && string.Equals(stId, slotTypeId, StringComparison.OrdinalIgnoreCase))
                    return slot;
            }
            return null;
        }

        internal static object FindOption(object comp, string recipeId)
        {
            if (comp == null || string.IsNullOrWhiteSpace(recipeId)) return null;
            var nid = Bridge.NormalizeId(recipeId);
            foreach (var propName in new[] { "ActiveRecipes", "Recipes", "Rocks", "Trees", "Animals", "ActiveCourses", "Courses", "Constellations", "ActiveConstellations", "ActiveCategories" })
            {
                var found = FindOptionInDict(Bridge.Prop(comp, propName), nid);
                if (found != null) return found;
            }
            foreach (var prop in comp.GetType().GetProperties(BindingFlags.Instance | BindingFlags.Public))
            {
                object dictObj;
                try
                {
                    if (!prop.CanRead || prop.GetIndexParameters().Length > 0) continue;
                    dictObj = prop.GetValue(comp);
                }
                catch { continue; }
                var found = FindOptionInDict(dictObj, nid);
                if (found != null) return found;
            }
            return null;
        }

        private static object FindOptionInDict(object dictObj, string normId)
        {
            if (dictObj == null || dictObj is string) return null;
            foreach (var val in Bridge.EnumerateDictionaryValues(dictObj))
            {
                var directId = Bridge.Prop(val, "Id")?.ToString();
                if (string.Equals(directId, normId, StringComparison.OrdinalIgnoreCase)) return val;
                var unwrapped = StateQueries.UnwrapEntry(val);
                var innerId = Bridge.Prop(unwrapped, "Id")?.ToString();
                if (string.Equals(innerId, normId, StringComparison.OrdinalIgnoreCase)) return val;
            }
            return null;
        }

        private static MethodInfo FindSelectMethod(object action, object option)
        {
            var optionType = option.GetType();
            var type = action.GetType();
            MethodInfo assignable = null;
            foreach (var m in type.GetMethods(BindingFlags.Instance | BindingFlags.Public))
            {
                if (!m.Name.StartsWith("Select")) continue;
                var ps = m.GetParameters();
                if (ps.Length != 1) continue;
                var pt = ps[0].ParameterType;
                if (pt == optionType) return m;
                if (pt.IsAssignableFrom(optionType) && assignable == null)
                    assignable = m;
            }
            return assignable;
        }

        private static string GetStr(JsonElement e, string name) =>
            e.ValueKind == JsonValueKind.Object && e.TryGetProperty(name, out var v) && v.ValueKind == JsonValueKind.String
                ? v.GetString() : null;

        private static int GetInt(JsonElement e, string name, int def)
        {
            if (e.ValueKind != JsonValueKind.Object || !e.TryGetProperty(name, out var v)) return def;
            if (v.ValueKind == JsonValueKind.Number && v.TryGetInt32(out var n)) return n;
            if (v.ValueKind == JsonValueKind.String && int.TryParse(v.GetString(), out var s)) return s;
            return def;
        }

        private static bool GetBool(JsonElement e, string name, bool def)
        {
            if (e.ValueKind != JsonValueKind.Object || !e.TryGetProperty(name, out var v)) return def;
            if (v.ValueKind == JsonValueKind.True) return true;
            if (v.ValueKind == JsonValueKind.False) return false;
            return def;
        }

        private static Dictionary<string, object> Ok(string op, string detail) =>
            new Dictionary<string, object> { ["ok"] = true, ["op"] = op, ["detail"] = detail };

        private static Dictionary<string, object> Err(string msg) =>
            new Dictionary<string, object> { ["ok"] = false, ["error"] = msg };
    }
}
