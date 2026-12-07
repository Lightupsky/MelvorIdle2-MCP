"""Offline knowledge search and Action Plan static validator.

Uses the offline-extracted MelvorBase.json + items_index.json + quests_index.json
to validate plans before sending them to the in-game scheduler, catching typos,
missing parameters, unknown IDs, or unsafe combat/thieving steps.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent / "knowledge"
DATA_DIR = KNOWLEDGE_DIR / "data"

KNOWN_OPS = {
    # Continuous
    "start_action", "combat_fight", "combat_dungeon", "wait",
    # Instant skill helpers
    "stop_action", "fishing_select_bait", "firemaking_bonfire_add",
    "firemaking_bonfire_upgrade", "astrology_unlock_node", "agility_create_shortcut",
    "hunting_select_trap", "hunting_toggle_bait", "hunting_toggle_trapless",
    # Combat / Equipment / Loadouts / Slayer
    "combat_stop", "select_food", "eat_food", "equip", "unequip",
    "equip_tool", "unequip_tool", "swap_loadout", "select_spell",
    "select_imbuement", "toggle_prayer", "set_stance", "slayer_task",
    # Bank & Shop
    "shop_buy", "bank_sell", "bank_open", "bank_bury", "bank_upgrade",
    # Quests
    "quest_start", "quest_submit", "quest_confirm", "quest_claim",
    # Passive
    "farming_harvest_all", "farming_plant_all", "farming_water_all",
    "farming_purchase_plots", "farming_grain_mill",
    "ranching_maintain", "ranching_buy_land", "ranching_buy_enclosure",
    "ranching_upgrade_enclosure", "ranching_remove_enclosure",
    "ranching_buy_enclosure_upgrade", "ranching_buy_animal",
    "ranching_sell_animal", "ranching_toggle_autobuy", "ranching_toggle_treat",
}

CONTINUOUS_OPS = {"start_action", "combat_fight", "combat_dungeon", "wait"}


def _norm_id(val: str | None) -> str:
    if not val:
        return ""
    return val if ":" in val else f"MelvorBase:{val}"


@lru_cache(maxsize=1)
def load_items_index() -> list[dict]:
    p = DATA_DIR / "items_index.json"
    if not p.is_file():
        return []
    return json.loads(p.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_quests_index() -> list[dict]:
    p = DATA_DIR / "quests_index.json"
    if not p.is_file():
        return []
    return json.loads(p.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_mastery_index() -> dict:
    p = DATA_DIR / "mastery_index.json"
    if not p.is_file():
        return {"categories": {}, "skills": {}}
    return json.loads(p.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_astrology_index() -> dict:
    p = DATA_DIR / "astrology_index.json"
    if not p.is_file():
        return {"constellations": {}, "nodes": {}}
    return json.loads(p.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_agility_index() -> dict:
    p = DATA_DIR / "agility_index.json"
    if not p.is_file():
        return {"techniques": [], "courses": {}}
    return json.loads(p.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_shop_index() -> dict:
    p = DATA_DIR / "shop_index.json"
    if not p.is_file():
        return {"active_count": 0, "total_definitions": 0, "deprecated_ids": [], "purchases": {}}
    return json.loads(p.read_text(encoding="utf-8"))


def compute_auto_eat_info(save_obj: Any) -> dict:
    """Estimate player Max HP and built-in Auto-Eat threshold from save data."""
    hp_lvl = 10
    if hasattr(save_obj, "skills"):
        for s in save_obj.skills():
            if s.get("id") == "MelvorBase:Hitpoints":
                hp_lvl = int(s.get("level") or 10)
                break
    base_max_hp = hp_lvl * 10
    shop = save_obj.shop_purchases() if hasattr(save_obj, "shop_purchases") else {}
    ae_thresh = 0.25
    ae_tier = 1
    if shop.get("MelvorBase:AutoEat2", 0) > 0:
        ae_thresh += 0.05
        ae_tier = 2
    if shop.get("MelvorBase:AutoEat3", 0) > 0:
        ae_thresh += 0.05
        ae_tier = 3
    ae_hp = int(round(ae_thresh * base_max_hp))
    return {
        "hitpoints_level": hp_lvl,
        "base_max_hp": base_max_hp,
        "auto_eat_tier": ae_tier,
        "auto_eat_threshold": round(ae_thresh, 2),
        "auto_eat_hp": ae_hp,
    }


def _parse_req_levels(req_str: str | None) -> list[tuple[str, int]]:
    if not req_str:
        return []
    return [(_norm_id(sk), int(lv)) for sk, lv in re.findall(r"([A-Za-z]+)\s*Lv\.(\d+)", str(req_str))]


@lru_cache(maxsize=1)
def load_recipe_display_reqs() -> dict[str, list[str]]:
    """Map recipe ID -> human-readable DisplayRequirements (e.g. QuestStepActive)."""
    p = DATA_DIR / "MelvorBase.json"
    if not p.is_file():
        return {}
    raw = json.loads(p.read_text(encoding="utf-8"))
    objs = raw.get("Objects", {})
    out: dict[str, list[str]] = {}
    for rk in ("ArtisanRecipe", "WoodcuttingRecipe", "MiningRecipe", "CookingRecipe", "HerbloreRecipe"):
        for r in objs.get(rk, []):
            dreqs = r.get("DisplayRequirements") or []
            if not dreqs:
                continue
            tags: list[str] = []
            for dr in dreqs:
                rt = str(dr.get("Type") or "").split(":")[-1]
                d = dr.get("Data") or {}
                if rt == "QuestStepActive":
                    q = d.get("Quest") or ""
                    st = d.get("Step")
                    tags.append(f"QuestStepActive:{q}#step{st}")
                elif rt:
                    tags.append(rt)
            if tags:
                out[_norm_id(r["Id"])] = tags
    return out


def compute_offline_astrology(save_obj: Any, constellation_filter: str | None = None) -> dict:
    """Combine decoded save Astrology progress with astrology_index.json."""
    idx = load_astrology_index()
    saved_astro = save_obj.astrology() if hasattr(save_obj, "astrology") else {}
    skill_levels = {s["id"]: int(s.get("level") or 1) for s in (save_obj.skills() if hasattr(save_obj, "skills") else [])}
    needle = constellation_filter.strip().lower().split(":")[-1] if constellation_filter else None

    out_cons: list[dict] = []
    total_minor_unlocked = 0
    total_major_unlocked = 0
    total_free_minor = 0
    total_free_major = 0

    for cid, meta in idx.get("constellations", {}).items():
        if needle and needle not in cid.lower() and needle not in meta["name"].lower():
            continue
        st = saved_astro.get(cid) or {}
        knowledge = float(st.get("knowledge") or 0.0)
        unlocked_minors = list(st.get("unlocked_minor_nodes") or [])
        unlocked_majors = list(st.get("unlocked_major_nodes") or [])
        unlocked_minor_set = set(unlocked_minors)
        unlocked_major_set = set(unlocked_majors)

        curve = meta.get("minor_node_unlock_knowledge") or []
        avail_minor = sum(1 for k in curve if knowledge >= k)
        per_major = int(meta.get("minor_nodes_per_major_node") or 4)
        avail_major = len(unlocked_minors) // per_major if per_major > 0 else 0

        free_minor = max(0, avail_minor - len(unlocked_minors))
        free_major = max(0, avail_major - len(unlocked_majors))
        next_cost = curve[avail_minor] if avail_minor < len(curve) else None
        to_next = round(max(0.0, next_cost - knowledge), 1) if next_cost is not None else None

        total_minor_unlocked += len(unlocked_minors)
        total_major_unlocked += len(unlocked_majors)
        total_free_minor += free_minor
        total_free_major += free_major

        unlockable_minors: list[str] = []
        blocked_minors: list[dict] = []
        for n in meta.get("minor_nodes") or []:
            if n["id"] in unlocked_minor_set:
                continue
            unmet = [
                f"{sk.split(':')[-1]} Lv.{lv} (have {skill_levels.get(sk, 1)})"
                for sk, lv in _parse_req_levels(n.get("unlock_requirements"))
                if skill_levels.get(sk, 1) < lv
            ]
            if free_minor > 0:
                if not unmet:
                    unlockable_minors.append(n["id"])
                else:
                    blocked_minors.append({"id": n["id"], "unmet_requirements": unmet})

        unlockable_majors: list[str] = []
        blocked_majors: list[dict] = []
        for n in meta.get("major_nodes") or []:
            if n["id"] in unlocked_major_set:
                continue
            unmet = [
                f"{sk.split(':')[-1]} Lv.{lv} (have {skill_levels.get(sk, 1)})"
                for sk, lv in _parse_req_levels(n.get("unlock_requirements"))
                if skill_levels.get(sk, 1) < lv
            ]
            if free_major > 0:
                if not unmet:
                    unlockable_majors.append(n["id"])
                else:
                    blocked_majors.append({"id": n["id"], "unmet_requirements": unmet})

        rec: dict[str, Any] = {
            "id": cid,
            "name": meta["name"],
            "level": meta["level"],
            "secondary_requirements": meta.get("secondary_requirements", ""),
            "knowledge": round(knowledge, 1),
            "unlocked_minor_count": len(unlocked_minors),
            "available_minor_slots": avail_minor,
            "free_minor_slots": free_minor,
            "next_minor_knowledge_cost": next_cost,
            "knowledge_to_next_minor": to_next,
            "unlocked_major_count": len(unlocked_majors),
            "available_major_slots": avail_major,
            "free_major_slots": free_major,
            "minor_nodes_per_major_node": per_major,
            "unlocked_minor_nodes": unlocked_minors,
            "unlocked_major_nodes": unlocked_majors,
            "unlockable_minor_nodes": unlockable_minors,
            "unlockable_major_nodes": unlockable_majors,
        }
        if blocked_minors:
            rec["blocked_minor_nodes"] = blocked_minors
        if blocked_majors:
            rec["blocked_major_nodes"] = blocked_majors
        if needle:
            # Detailed per-node view when filtering a specific constellation
            rec["minor_node_unlock_knowledge"] = curve
            rec["per_minor_node_bonuses"] = meta.get("per_minor_node_bonuses", "")
            rec["minor_nodes"] = [
                {
                    **n,
                    "unlocked": n["id"] in unlocked_minor_set,
                    "requirements_met": not any(
                        skill_levels.get(sk, 1) < lv for sk, lv in _parse_req_levels(n.get("unlock_requirements"))
                    ),
                }
                for n in meta.get("minor_nodes") or []
            ]
            rec["major_nodes"] = [
                {
                    **n,
                    "unlocked": n["id"] in unlocked_major_set,
                    "requirements_met": not any(
                        skill_levels.get(sk, 1) < lv for sk, lv in _parse_req_levels(n.get("unlock_requirements"))
                    ),
                }
                for n in meta.get("major_nodes") or []
            ]
        out_cons.append(rec)

    return {
        "source": "offline_save",
        "summary": {
            "constellations": len(out_cons),
            "total_minor_unlocked": total_minor_unlocked,
            "total_major_unlocked": total_major_unlocked,
            "total_free_minor_slots": total_free_minor,
            "total_free_major_slots": total_free_major,
        },
        "constellations": out_cons,
    }


def compute_offline_mastery(save_obj: Any, skill_filter: str | None = None) -> dict:
    """Combine decoded save MasteryGuild tasks with mastery_index.json.

    Evaluates Goal, Trigger, LinkedTask progress, and offline-decodable
    ConditionGoals (Level, PetUnlocked, ItemStatistic, ValueStatistic,
    Astrology node counts, Agility techniques/courses, Slayer/Ranching stats).
    """
    idx = load_mastery_index()
    saved_mg = save_obj.mastery_guild() if hasattr(save_obj, "mastery_guild") else {}
    skill_levels = {s["id"]: s["level"] for s in (save_obj.skills() if hasattr(save_obj, "skills") else [])}
    unlocked_pets = {pid for pid, pv in (save_obj.pets() if hasattr(save_obj, "pets") else {}).items() if pv.get("unlocked")}
    saved_astro = save_obj.astrology() if hasattr(save_obj, "astrology") else {}
    agil_techs = save_obj.agility_techniques() if hasattr(save_obj, "agility_techniques") else {}

    total_astro_minor = sum(len(c.get("unlocked_minor_nodes") or []) for c in saved_astro.values())
    total_astro_major = sum(len(c.get("unlocked_major_nodes") or []) for c in saved_astro.values())

    needle = skill_filter.strip().lower().split(":")[-1] if skill_filter else None
    skills_out: dict[str, dict] = {}

    for eid, meta in idx.get("skills", {}).items():
        sname = meta["skill"]
        if needle and needle not in sname.lower() and needle not in eid.lower():
            continue
        saved_tasks = (saved_mg.get(eid) or {}).get("tasks", {})
        cur_level = skill_levels.get(eid, 1)
        ent_stats = save_obj.statistics(eid) if hasattr(save_obj, "statistics") else {}
        stat_vals = ent_stats.get("values") or {}
        stat_maps = ent_stats.get("maps") or {}
        tasks_by_id = {t["id"]: t for t in meta.get("tasks", [])}

        def _linked_progress(task_obj: dict) -> float:
            best = 0.0
            cur = task_obj
            seen: set[str] = set()
            while cur and cur["id"] not in seen:
                seen.add(cur["id"])
                st_cur = saved_tasks.get(cur["id"]) or {}
                best = max(best, float(st_cur.get("progress") or 0.0))
                lt = cur.get("linked_task")
                cur = tasks_by_id.get(lt) if lt else None
            return best

        def _eval_condition(cmeta: dict | None) -> bool:
            if not cmeta:
                return False
            ct = cmeta.get("type")
            if ct == "Level":
                return cur_level >= int(cmeta.get("Level") or 0)
            if ct == "PetUnlocked":
                return cmeta.get("Pet") in unlocked_pets
            if ct == "AstrologyMinorNodeUnlockCount":
                cid = cmeta.get("Constellation")
                cnt = len((saved_astro.get(cid) or {}).get("unlocked_minor_nodes") or [])
                return cnt >= int(cmeta.get("Count") or 0)
            if ct == "AstrologyMajorNodeUnlockCount":
                cid = cmeta.get("Constellation")
                cnt = len((saved_astro.get(cid) or {}).get("unlocked_major_nodes") or [])
                return cnt >= int(cmeta.get("Count") or 0)
            if ct == "AgilityTechniqueLevel":
                tid = cmeta.get("Technique")
                return int((agil_techs.get(tid) or {}).get("level") or 1) >= int(cmeta.get("Level") or 0)
            if ct == "AgilityNumTechniquesLevel":
                req_lv = int(cmeta.get("Level") or 0)
                req_n = int(cmeta.get("NumTechniques") or 0)
                have = sum(1 for tv in agil_techs.values() if int(tv.get("level") or 1) >= req_lv)
                return have >= req_n
            if ct == "ValueStatistic":
                sname_stat = cmeta.get("Statistic")
                if sname_stat == "MelvorBase:AstrologyTotalMinorNodesUnlocked":
                    return total_astro_minor >= float(cmeta.get("Value") or 0)
                if sname_stat == "MelvorBase:AstrologyTotalMajorNodesUnlocked":
                    return total_astro_major >= float(cmeta.get("Value") or 0)
                return float(stat_vals.get(sname_stat) or 0.0) >= float(cmeta.get("Value") or 0)
            if ct in ("ItemStatistic", "AgilityCourseStatistic", "AstrologyEventStatistic", "SlayerMasterStatistic", "RanchingAnimalStatistic", "HuntingAnimalSpecies"):
                sname_stat = cmeta.get("Statistic")
                key = (
                    cmeta.get("Item")
                    or cmeta.get("Course")
                    or cmeta.get("Event")
                    or cmeta.get("Master")
                    or cmeta.get("Animal")
                    or cmeta.get("Species")
                )
                if sname_stat and key:
                    return float((stat_maps.get(sname_stat) or {}).get(key) or 0.0) >= float(cmeta.get("Value") or 0)
            return False

        completed_pts = 0
        completed_count = 0
        task_states = []
        for t in meta.get("tasks", []):
            tid = t["id"]
            st = saved_tasks.get(tid) or {}
            is_done = False
            prog = float(st.get("progress") or 0.0)
            if t.get("has_goal"):
                max_p = float(t.get("max_progress") or 0)
                lprog = _linked_progress(t)
                prog = max(prog, lprog)
                is_done = bool(st.get("goal_complete")) or (max_p > 0 and prog >= max_p)
            elif t.get("has_trigger"):
                is_done = bool(st.get("trigger_met"))
            elif t.get("has_condition"):
                is_done = _eval_condition(t.get("condition_meta"))

            if is_done:
                completed_pts += int(t.get("points") or 0)
                completed_count += 1

            clean_t = {k: v for k, v in t.items() if k not in ("condition_meta", "goal_id", "linked_task")}
            task_states.append({
                **clean_t,
                "progress": prog,
                "completed": is_done,
            })

        total_pts = int(meta.get("total_points") or 0)
        ranks = meta.get("ranks") or []
        cur_rank_idx = 0
        for ri, r in enumerate(ranks):
            if completed_pts >= int(r.get("points_required") or 0):
                cur_rank_idx = ri
        cur_rank = ranks[cur_rank_idx] if ranks else {"name": "Initiate", "points_required": 0, "bonus": ""}
        next_rank = ranks[cur_rank_idx + 1] if (cur_rank_idx + 1) < len(ranks) else None

        skills_out[sname] = {
            "entity": eid,
            "skill": sname,
            "rank_number": cur_rank_idx + 1,
            "rank_name": cur_rank.get("name"),
            "points": completed_pts,
            "total_points": total_pts,
            "percent": round((completed_pts / total_pts) * 100, 1) if total_pts else 0.0,
            "completed_tasks": completed_count,
            "total_tasks": len(task_states),
            "next_rank_name": next_rank.get("name") if next_rank else None,
            "next_rank_points": next_rank.get("points_required") if next_rank else None,
            "points_to_next_rank": max(0, int(next_rank["points_required"]) - completed_pts) if next_rank else 0,
            "next_rank_bonus": next_rank.get("bonus") if next_rank else None,
            "tasks": task_states,
        }

    return {"source": "offline_save", "skills": skills_out}


@lru_cache(maxsize=1)
def load_id_sets() -> dict[str, set[str]]:
    """Load valid ID sets from MelvorBase.json for fast plan validation."""
    p = DATA_DIR / "MelvorBase.json"
    if not p.is_file():
        return {}
    raw = json.loads(p.read_text(encoding="utf-8"))
    objs = raw.get("Objects", {})
    out: dict[str, set[str]] = {}
    for k, arr in objs.items():
        if isinstance(arr, list):
            out[k] = {_norm_id(o["Id"]) for o in arr if isinstance(o, dict) and "Id" in o}
    out["Entity"] = set(raw.get("EntityConfig", {}).keys())
    # Union of all selectable skill recipes/options
    recipe_union: set[str] = set()
    for rk in (
        "ArtisanRecipe", "CookingRecipe", "HerbloreRecipe", "FiremakingRecipe",
        "MiningRecipe", "WoodcuttingRecipe", "FishingRecipe", "HuntingAnimal",
        "ThievingRecipe", "AgilityCourse", "AstrologyConstellation",
        "FarmingRecipe", "GrainMillRecipe",
    ):
        recipe_union |= out.get(rk, set())
    out["AnyRecipe"] = recipe_union
    out["HuntingTrapItem"] = {
        _norm_id(o["Id"])
        for o in objs.get("Item", [])
        if isinstance(o, dict) and "MelvorBase:HuntingTrap" in (o.get("Capabilities") or {})
    }
    return out


def search_knowledge_data(query: str, kind: str | None = None, limit: int = 25) -> dict:
    """Search offline items, quests, shop purchases, enemies, and recipes."""
    q = query.strip().lower()
    if not q:
        return {"error": "empty query"}
    results: dict[str, list[dict]] = {}

    if kind in (None, "item", "items"):
        hits = []
        for it in load_items_index():
            if (
                q in it["id"].lower()
                or q in it["name"].lower()
                or q in (it.get("name_zh") or "").lower()
            ):
                hits.append(it)
                if len(hits) >= limit:
                    break
        if hits:
            results["items"] = hits

    if kind in (None, "quest", "quests"):
        hits = []
        for qr in load_quests_index():
            hay = " ".join([
                qr["id"], qr["name"], qr.get("name_zh") or "",
                qr.get("category") or "", qr.get("rewards") or "",
            ]).lower()
            if q in hay:
                hits.append({
                    "id": qr["id"],
                    "name": qr["name"],
                    "name_zh": qr.get("name_zh"),
                    "category": qr.get("category"),
                    "prereq_quests": qr.get("prereq_quests"),
                    "rewards": qr.get("rewards"),
                    "step_count": len(qr.get("steps") or []),
                })
                if len(hits) >= limit:
                    break
        if hits:
            results["quests"] = hits

    if kind in (None, "shop"):
        shop_idx = load_shop_index()
        shop_purchases = shop_idx.get("purchases") or {}
        if shop_purchases:
            hits = []
            deprecated_hits = []
            for sid, sp in shop_purchases.items():
                hay = " ".join([
                    sid,
                    sp.get("name") or "",
                    sp.get("name_zh") or "",
                    sp.get("subcategory") or "",
                    sp.get("provides_summary") or "",
                ]).lower()
                if q in hay:
                    rec = {
                        "id": sid,
                        "name": sp.get("name") or "",
                        "name_zh": sp.get("name_zh") or "",
                        "subcategory": sp.get("subcategory"),
                        "costs": sp.get("costs_summary") or sp.get("costs"),
                        "buy_limit": sp.get("buy_limit"),
                        "requirements": sp.get("req_summary") or "",
                        "provides": sp.get("provides_summary") or "",
                    }
                    if sp.get("active", True):
                        hits.append(rec)
                        if len(hits) >= limit:
                            break
                    else:
                        rec["deprecated"] = True
                        deprecated_hits.append(rec)
            if hits:
                results["shop"] = hits
            elif deprecated_hits:
                results["shop_deprecated"] = deprecated_hits[:limit]

    p = DATA_DIR / "MelvorBase.json"
    if p.is_file() and kind in (None, "shop", "enemy", "combat", "recipe"):
        raw = json.loads(p.read_text(encoding="utf-8"))
        objs = raw.get("Objects", {})
        if kind in (None, "shop") and "shop" not in results and not load_shop_index().get("purchases"):
            hits = []
            for sp in objs.get("ShopPurchase", []):
                sid = _norm_id(sp["Id"])
                nm = sp.get("DisplayName") or ""
                if q in sid.lower() or q in str(nm).lower():
                    hits.append({
                        "id": sid,
                        "name": nm,
                        "subcategory": sp.get("Subcategory"),
                        "costs": sp.get("Costs"),
                        "buy_limit": sp.get("DefaultBuyLimit"),
                    })
                    if len(hits) >= limit:
                        break
            if hits:
                results["shop"] = hits

        if kind in (None, "enemy", "combat"):
            hits = []
            for en in objs.get("Enemy", []):
                eid = _norm_id(en["Id"])
                nm = en.get("DisplayName") or ""
                if q in eid.lower() or q in str(nm).lower():
                    lvls = {x["Key"].split(":")[-1]: x["Value"] for x in (en.get("Levels") or [])}
                    hits.append({"id": eid, "name": nm, "levels": lvls})
                    if len(hits) >= limit:
                        break
            if hits:
                results["enemies"] = hits

    if kind in (None, "astrology", "astrology_node"):
        astro = load_astrology_index()
        hits = []
        for nid, node in astro.get("nodes", {}).items():
            hay = " ".join([
                nid, node.get("name") or "", node.get("constellation_name") or "",
                node.get("bonuses") or "", node.get("description") or "", node.get("node_type") or "",
            ]).lower()
            if q in hay:
                hits.append(node)
                if len(hits) >= limit:
                    break
        if hits:
            results["astrology_nodes"] = hits

    if kind in (None, "agility"):
        agil = load_agility_index()
        hits = []
        for cid, c in agil.get("courses", {}).items():
            hay = " ".join([cid, c.get("name") or "", c.get("location") or ""]).lower()
            if q in hay:
                hits.append({
                    "id": cid,
                    "name": c.get("name"),
                    "level": c.get("level"),
                    "max_damage": c.get("max_damage"),
                    "paths": [
                        {"id": pp["id"], "name": pp["name"], "max_damage": pp["max_damage"], "traps": pp["trap_count"]}
                        for pp in (c.get("paths") or [])
                    ],
                })
                if len(hits) >= limit:
                    break
        if hits:
            results["agility_courses"] = hits

    return {"query": query, "results": results}


def _suggest_active_shop_alternatives(deprecated_id: str, active_purchases: dict[str, dict]) -> list[str]:
    short = deprecated_id.split(":")[-1]
    tier_prefixes = ("Copper", "Iron", "Steel", "Mithril", "Adamant", "Rune", "Dawnsteel", "Dragon")
    tier = next((t for t in tier_prefixes if short.startswith(t)), "")
    suggestions: list[str] = []
    if short.endswith("Pickaxe"):
        if tier and f"MelvorBase:{tier}PickaxeHead" in active_purchases:
            suggestions.append(f"MelvorBase:{tier}PickaxeHead")
        suggestions.extend(["MelvorBase:YewPickaxeHandle", "MelvorBase:BasicPickaxeBinding"])
    elif short.endswith("Axe"):
        if tier and f"MelvorBase:{tier}AxeHead" in active_purchases:
            suggestions.append(f"MelvorBase:{tier}AxeHead")
        suggestions.extend(["MelvorBase:YewAxeHandle", "MelvorBase:BasicAxeBinding"])
    elif short.endswith("FishingRod"):
        suggestions.extend(["MelvorBase:MapleFishingPole", "MelvorBase:YewFishingPole", "MelvorBase:IronFishingHook", "MelvorBase:BasicFishingLine"])
    return [s for s in suggestions if s in active_purchases and active_purchases[s].get("active", True)][:4]


def _collect_shop_prereq_chain(
    sp_id: str,
    purchases: dict[str, dict],
    seen: set[str] | None = None,
    depth: int = 0,
) -> list[tuple[str, int]]:
    if depth > 12:
        return []
    if seen is None:
        seen = set()
    if sp_id in seen:
        return []
    seen.add(sp_id)
    meta = purchases.get(sp_id) or {}
    out: list[tuple[str, int]] = []
    for rp in meta.get("req_purchases") or []:
        rid = _norm_id(rp.get("purchase"))
        ramt = max(1, int(rp.get("amount") or 1))
        if rid:
            out.extend(_collect_shop_prereq_chain(rid, purchases, seen, depth + 1))
            out.append((rid, ramt))
    return out


def validate_plan_dict(
    plan: dict[str, Any],
    player_max_hp: int | None = None,
    auto_eat_threshold: float = 0.25,
    player_context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Statically validate an Action Plan against MelvorBase.json schemas,
    active shop catalogs, prerequisite/cost readiness, and death-risk safety."""
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(plan, dict):
        return {"valid": False, "errors": ["plan must be a JSON object"], "warnings": []}

    steps = plan.get("steps")
    if not isinstance(steps, list) or len(steps) == 0:
        return {"valid": False, "errors": ["plan.steps must be a non-empty list"], "warnings": []}

    ids = load_id_sets()
    items_set = ids.get("Item", set())
    entities_set = ids.get("Entity", set())
    recipes_set = ids.get("AnyRecipe", set())
    quests_set = ids.get("Quest", set())
    shop_set = ids.get("ShopPurchase", set())
    enemies_set = ids.get("Enemy", set())
    areas_set = ids.get("CombatArea", set())
    dungeons_set = ids.get("Dungeon", set())
    hunting_animals_set = ids.get("HuntingAnimal", set())
    hunting_traps_set = ids.get("HuntingTrapItem", set())
    ranch_lands_set = ids.get("RanchingLand", set())
    ranch_encs_set = ids.get("RanchingEnclosure", set())
    ranch_upgs_set = ids.get("RanchingEnclosureUpgrade", set())
    ranch_animals_set = ids.get("RanchingAnimal", set())
    agility_courses = load_agility_index().get("courses", {})
    astro_idx = load_astrology_index()
    shop_idx = load_shop_index()
    shop_meta_map: dict[str, dict] = shop_idx.get("purchases") or {}
    deprecated_shop_set: set[str] = set(shop_idx.get("deprecated_ids") or [])
    recipe_display_reqs = load_recipe_display_reqs()
    ae_hp = int(round(auto_eat_threshold * player_max_hp)) if player_max_hp else None

    has_ctx = isinstance(player_context, dict)
    sim_skills: dict[str, int] = dict(player_context.get("skills") or {}) if has_ctx else {}
    sim_purchased: dict[str, int] = dict(player_context.get("shop_purchased") or {}) if has_ctx else {}
    sim_bank: dict[str, int] = dict(player_context.get("bank") or {}) if has_ctx else {}
    sim_currencies: dict[str, int] = dict(player_context.get("currencies") or {}) if has_ctx else {}
    sim_astro: dict[str, dict[str, Any]] = {}
    if has_ctx and isinstance(player_context.get("astrology"), dict):
        for k, v in player_context["astrology"].items():
            if isinstance(v, dict):
                sim_astro[k] = {
                    "free_minor": int(v.get("free_minor_slots") or 0),
                    "free_major": int(v.get("free_major_slots") or 0),
                    "unlocked_minor": set(v.get("unlocked_minor_nodes") or []),
                    "unlocked_major": set(v.get("unlocked_major_nodes") or []),
                    "per_major": int(v.get("minor_nodes_per_major_node") or 4),
                    "avail_major": int(v.get("available_major_slots") or 0),
                }
    trained_skills: set[str] = set()
    income_step_seen = False
    produced_item_steps: dict[str, list[tuple[int, dict[str, Any]]]] = {}
    planned_shop_indices: dict[str, list[int]] = {}
    for s_i, s_obj in enumerate(steps):
        if isinstance(s_obj, dict) and str(s_obj.get("op") or "").strip().lower() == "shop_buy":
            sp_i = _norm_id((s_obj.get("params") or {}).get("purchase") or (s_obj.get("params") or {}).get("id"))
            if sp_i:
                planned_shop_indices.setdefault(sp_i, []).append(s_i)

    for idx, step in enumerate(steps):
        prefix = f"step[{idx}]"
        if not isinstance(step, dict):
            errors.append(f"{prefix}: must be an object")
            continue
        op = str(step.get("op") or "").strip().lower()
        if not op:
            errors.append(f"{prefix}: missing 'op'")
            continue
        if op not in KNOWN_OPS:
            errors.append(f"{prefix}: unknown op {op!r}")
            continue

        params = step.get("params") or {}
        if not isinstance(params, dict):
            errors.append(f"{prefix}: 'params' must be an object")
            continue

        safety = step.get("safety") if isinstance(step.get("safety"), dict) else None

        # Op-specific validation
        if op == "start_action":
            ent = _norm_id(params.get("entity"))
            if ent:
                trained_skills.add(ent)
                if ent in ("MelvorBase:Thieving", "MelvorBase:Mining", "MelvorBase:Woodcutting", "MelvorBase:Fishing", "MelvorBase:Cooking", "MelvorBase:Smithing"):
                    income_step_seen = True
                until_s = step.get("until") if isinstance(step.get("until"), dict) else {}
                iq = until_s.get("item_qty") if isinstance(until_s.get("item_qty"), dict) else None
                if iq and iq.get("item"):
                    produced_item_steps.setdefault(_norm_id(iq["item"]), []).append((idx, step))
                ig = until_s.get("item_gained") if isinstance(until_s.get("item_gained"), dict) else None
                if ig and ig.get("item"):
                    produced_item_steps.setdefault(_norm_id(ig["item"]), []).append((idx, step))
                rec_id = _norm_id(params.get("recipe"))
                if rec_id:
                    produced_item_steps.setdefault(rec_id, []).append((idx, step))
            if not ent:
                errors.append(f"{prefix}: start_action requires params.entity")
            elif entities_set and ent not in entities_set:
                errors.append(f"{prefix}: unknown entity {ent!r}")
            rec = _norm_id(params.get("recipe"))
            if rec and recipes_set and rec not in recipes_set:
                warnings.append(f"{prefix}: recipe {rec!r} not found in standard recipe registries (double-check ID)")
            if rec and rec in recipe_display_reqs:
                warnings.append(
                    f"{prefix}: recipe {rec!r} has DisplayRequirements ({', '.join(recipe_display_reqs[rec])}) — verify quest step is active when this step runs."
                )
            if ent == "MelvorBase:Thieving" and not safety:
                warnings.append(f"{prefix}: Thieving step has no safety guard (set min_food_qty / proactive_eat)")
            if ent == "MelvorBase:Hunting" and params.get("trap"):
                trap_id = _norm_id(params.get("trap"))
                if items_set and trap_id not in items_set:
                    errors.append(f"{prefix}: unknown Hunting trap Item {trap_id!r}")
                elif hunting_traps_set and trap_id not in hunting_traps_set:
                    warnings.append(f"{prefix}: item {trap_id!r} does not have HuntingTrap capability")
            if ent == "MelvorBase:Agility":
                course_meta = agility_courses.get(rec) if rec else None
                path_param = _norm_id(params.get("path")) if params.get("path") else ""
                max_dmg = 0
                if course_meta:
                    max_dmg = int(course_meta.get("max_damage") or 0)
                    if path_param:
                        for pp in course_meta.get("paths") or []:
                            if pp["id"].lower() == path_param.lower():
                                max_dmg = int(pp.get("max_damage") or 0)
                                break
                if max_dmg > 0:
                    if not safety:
                        warnings.append(
                            f"{prefix}: Agility course {rec} has Max Hit = {max_dmg} HP! "
                            f"Add safety.min_food_qty (and safety.proactive_eat=true if Max Hit >= Auto-Eat threshold)."
                        )
                    if player_max_hp is not None:
                        allow_lethal = bool(safety.get("allow_lethal")) if safety else False
                        proactive = bool(safety.get("proactive_eat")) if safety else False
                        custom_eat_hp = (safety.get("eat_below_hp") or 0) if safety else 0
                        custom_eat_pct = (safety.get("eat_below_hp_percent") or 0) if safety else 0
                        eff_eat_hp = max(
                            int(custom_eat_hp),
                            int(round(float(custom_eat_pct) * player_max_hp)) if custom_eat_pct else 0,
                        )
                        if max_dmg >= player_max_hp and not allow_lethal:
                            errors.append(
                                f"{prefix}: LETHAL Agility course {rec} (Max Hit {max_dmg} >= Max HP {player_max_hp})! "
                                f"One failed obstacle can kill you from 100% HP and destroy a toolbelt item."
                            )
                        elif ae_hp is not None and max_dmg >= ae_hp:
                            if not proactive and eff_eat_hp <= max_dmg:
                                warnings.append(
                                    f"{prefix}: UNSAFE Agility course {rec} — Max Hit ({max_dmg}) >= built-in Auto-Eat threshold ({ae_hp} HP = {int(round(auto_eat_threshold*100))}% of {player_max_hp} Max HP)! "
                                    f"Built-in Auto-Eat CANNOT guarantee survival. Either choose a safer course (Max Hit < {ae_hp}) OR enable safety.proactive_eat=true with min_food_qty."
                                )

        elif op == "astrology_unlock_node":
            con = _norm_id(params.get("constellation"))
            node = _norm_id(params.get("node"))
            if not con or not node:
                errors.append(f"{prefix}: astrology_unlock_node requires params.constellation and params.node")
            else:
                if astro_idx.get("constellations") and con not in astro_idx["constellations"]:
                    errors.append(f"{prefix}: unknown AstrologyConstellation {con!r}")
                if astro_idx.get("nodes") and node not in astro_idx["nodes"]:
                    errors.append(f"{prefix}: unknown AstrologyNode {node!r}")
                elif astro_idx.get("nodes"):
                    nmeta = astro_idx["nodes"][node]
                    if nmeta.get("constellation") and nmeta["constellation"] != con:
                        errors.append(
                            f"{prefix}: AstrologyNode {node!r} belongs to {nmeta['constellation']!r}, not {con!r}"
                        )
                    is_maj = bool(nmeta.get("major"))
                    if has_ctx:
                        for sk, req_lvl in _parse_req_levels(nmeta.get("unlock_requirements")):
                            if sim_skills.get(sk, 1) < req_lvl and sk not in trained_skills:
                                warnings.append(
                                    f"{prefix}: {node!r} requires {sk.split(':')[-1]} Lv.{req_lvl} "
                                    f"(currently Lv.{sim_skills.get(sk, 1)}, no earlier training step found)."
                                )
                        ast = sim_astro.get(con)
                        if ast:
                            if is_maj:
                                if node in ast["unlocked_major"]:
                                    warnings.append(f"{prefix}: Astrology node {node!r} already unlocked.")
                                elif ast["free_major"] <= 0:
                                    warnings.append(f"{prefix}: Constellation {con!r} currently has 0 free major slots.")
                                else:
                                    ast["free_major"] -= 1
                                    ast["unlocked_major"].add(node)
                            else:
                                if node in ast["unlocked_minor"]:
                                    warnings.append(f"{prefix}: Astrology node {node!r} already unlocked.")
                                elif ast["free_minor"] <= 0:
                                    warnings.append(f"{prefix}: Constellation {con!r} currently has 0 free minor slots.")
                                else:
                                    ast["free_minor"] -= 1
                                    ast["unlocked_minor"].add(node)
                                    per_m = max(1, ast["per_major"])
                                    new_avail_maj = len(ast["unlocked_minor"]) // per_m
                                    if new_avail_maj > ast["avail_major"]:
                                        ast["free_major"] += new_avail_maj - ast["avail_major"]
                                        ast["avail_major"] = new_avail_maj

        elif op == "combat_fight":
            income_step_seen = True
            area = _norm_id(params.get("area"))
            enemy = _norm_id(params.get("enemy"))
            if not area or not enemy:
                errors.append(f"{prefix}: combat_fight requires params.area and params.enemy")
            else:
                if areas_set and area not in areas_set:
                    errors.append(f"{prefix}: unknown CombatArea {area!r}")
                if enemies_set and enemy not in enemies_set:
                    errors.append(f"{prefix}: unknown Enemy {enemy!r}")
            if not safety:
                warnings.append(f"{prefix}: combat_fight has no safety.min_food_qty guard")

        elif op == "combat_dungeon":
            income_step_seen = True
            dung = _norm_id(params.get("dungeon"))
            if not dung:
                errors.append(f"{prefix}: combat_dungeon requires params.dungeon")
            elif dungeons_set and dung not in dungeons_set:
                errors.append(f"{prefix}: unknown Dungeon {dung!r}")
            if not safety:
                warnings.append(f"{prefix}: combat_dungeon has no safety.min_food_qty guard")

        elif op == "shop_buy":
            sp = _norm_id(params.get("purchase") or params.get("id"))
            qty = max(1, int(params.get("quantity") or 1))
            buy_prereqs = bool(params.get("buy_prereqs") or params.get("auto_prereqs"))
            allow_unlisted = bool(params.get("allow_unlisted"))
            skip_if_purchased = bool(params.get("skip_if_purchased", True))

            if not sp:
                errors.append(f"{prefix}: shop_buy requires params.purchase")
            elif shop_set and sp not in shop_set:
                errors.append(f"{prefix}: unknown ShopPurchase {sp!r}")
            elif (sp in deprecated_shop_set or (sp in shop_meta_map and not shop_meta_map[sp].get("active", True))) and not allow_unlisted:
                alts = _suggest_active_shop_alternatives(sp, shop_meta_map)
                alt_hint = f" Active replacements: {', '.join(alts)}." if alts else " Search active shop via search_knowledge(..., kind='shop')."
                errors.append(
                    f"{prefix}: ShopPurchase {sp!r} is deprecated/unlisted (not in active MelvorBase:Shop.Purchases).{alt_hint}"
                )
            elif sp in shop_meta_map:
                sp_meta = shop_meta_map[sp]
                buy_limit = int(sp_meta.get("buy_limit") or 0)
                cur_bought = sim_purchased.get(sp, 0)

                if buy_limit > 0 and cur_bought >= buy_limit:
                    if skip_if_purchased:
                        warnings.append(
                            f"{prefix}: shop_buy {sp!r} already purchased ({cur_bought}/{buy_limit}); bridge will skip as already_purchased."
                        )
                    else:
                        warnings.append(
                            f"{prefix}: shop_buy {sp!r} already at buy_limit ({cur_bought}/{buy_limit}) with skip_if_purchased=false -> will fail."
                        )
                else:
                    # Check ShopPurchase prerequisite chain
                    chain = _collect_shop_prereq_chain(sp, shop_meta_map)
                    if buy_prereqs:
                        eff_steps = [(rid, ramt) for rid, ramt in chain if sim_purchased.get(rid, 0) < ramt] + [(sp, qty)]
                    else:
                        eff_steps = [(sp, qty)]
                        for rp in sp_meta.get("req_purchases") or []:
                            rid = _norm_id(rp.get("purchase"))
                            ramt = max(1, int(rp.get("amount") or 1))
                            later_steps = [k for k in planned_shop_indices.get(rid, []) if k > idx]
                            if later_steps:
                                errors.append(
                                    f"{prefix}: shop_buy {sp!r} requires prerequisite {rid!r} which is scheduled LATER at step[{later_steps[0]}]!"
                                )
                            elif has_ctx and sim_purchased.get(rid, 0) < ramt:
                                warnings.append(
                                    f"{prefix}: shop_buy {sp!r} requires prerequisite {rid!r} ({sim_purchased.get(rid, 0)}/{ramt}) "
                                    f"which is not owned and not bought earlier in plan — add it before {prefix} or set params.buy_prereqs=true."
                                )

                    # Check skill level requirements & item/currency budgets across simulated steps
                    for target_id, target_qty in eff_steps:
                        tmeta = shop_meta_map.get(target_id) or {}
                        for rl in tmeta.get("req_levels") or []:
                            sk = _norm_id(rl.get("skill"))
                            req_lvl = int(rl.get("level") or 1)
                            if has_ctx and sim_skills.get(sk, 1) < req_lvl and sk not in trained_skills:
                                warnings.append(
                                    f"{prefix}: {target_id!r} requires {sk.split(':')[-1]} Lv.{req_lvl} "
                                    f"(currently Lv.{sim_skills.get(sk, 1)}, no earlier training step found)."
                                )

                        costs = tmeta.get("costs") or {}
                        for ci in costs.get("items") or []:
                            iid = _norm_id(ci.get("item"))
                            need = int(ci.get("quantity") or 0) * target_qty
                            have = sim_bank.get(iid, 0) if has_ctx else None
                            producers = produced_item_steps.get(iid, [])
                            if has_ctx and have is not None:
                                if have < need:
                                    if not producers:
                                        warnings.append(
                                            f"{prefix}: {target_id!r} needs {need}x {iid} (currently {have}, short {need - have}) "
                                            f"with no earlier gathering/crafting step in plan."
                                        )
                                    else:
                                        p_idx, p_step = producers[-1]
                                        p_until = p_step.get("until") or {}
                                        p_mode = str(p_step.get("until_mode") or "any").lower()
                                        if p_mode == "any" and p_until.get("duration_seconds") and p_until.get("item_qty"):
                                            warnings.append(
                                                f"{prefix}: {target_id!r} depends on step[{p_idx}] for {iid} (need {need}, have {have}), "
                                                f"but step[{p_idx}] uses until_mode='any' with duration_seconds={p_until['duration_seconds']} which may time out short!"
                                            )
                                sim_bank[iid] = max(0, have - need)

                        for cc in costs.get("currencies") or []:
                            cid = _norm_id(cc.get("currency"))
                            need = int(cc.get("quantity") or 0) * target_qty
                            if has_ctx:
                                have = sim_currencies.get(cid, 0)
                                if have < need and not income_step_seen:
                                    warnings.append(
                                        f"{prefix}: {target_id!r} needs {need:,} {cid.split(':')[-1]} (currently {have:,}, short {need - have:,}) "
                                        f"before any GP/currency-earning step."
                                    )
                                sim_currencies[cid] = have - need

                        sim_purchased[target_id] = sim_purchased.get(target_id, 0) + target_qty

        elif op in ("bank_sell", "bank_open", "bank_bury", "equip", "equip_tool", "select_food"):
            if op in ("bank_sell", "bank_open"):
                income_step_seen = True
            it = _norm_id(params.get("item"))
            if op != "select_food" and not it:
                errors.append(f"{prefix}: {op} requires params.item")
            elif it and items_set and it not in items_set:
                errors.append(f"{prefix}: unknown Item {it!r}")

        elif op in ("quest_start", "quest_submit", "quest_confirm", "quest_claim"):
            qid = _norm_id(params.get("quest"))
            if not qid:
                errors.append(f"{prefix}: {op} requires params.quest")
            elif quests_set and qid not in quests_set:
                errors.append(f"{prefix}: unknown Quest {qid!r}")

        elif op == "farming_plant_all":
            rec = _norm_id(params.get("recipe"))
            if not rec:
                errors.append(f"{prefix}: farming_plant_all requires params.recipe (e.g. 'MelvorBase:Onion')")
            elif recipes_set and rec not in recipes_set:
                warnings.append(f"{prefix}: farming_plant_all recipe {rec!r} not found in standard recipe registries")

        elif op == "hunting_select_trap":
            if params.get("animal"):
                ani = _norm_id(params.get("animal"))
                if hunting_animals_set and ani not in hunting_animals_set:
                    errors.append(f"{prefix}: unknown HuntingAnimal {ani!r}")
            has_setting = any(k in params for k in ("trap", "trapless", "auto_swap"))
            if not has_setting:
                errors.append(f"{prefix}: hunting_select_trap requires params.trap, params.trapless, or params.auto_swap")
            if params.get("trap"):
                tr = _norm_id(params.get("trap"))
                if items_set and tr not in items_set:
                    errors.append(f"{prefix}: unknown trap Item {tr!r}")
                elif hunting_traps_set and tr not in hunting_traps_set:
                    warnings.append(f"{prefix}: item {tr!r} does not have HuntingTrap capability")

        elif op in ("hunting_toggle_bait", "hunting_toggle_trapless"):
            if params.get("animal"):
                ani = _norm_id(params.get("animal"))
                if hunting_animals_set and ani not in hunting_animals_set:
                    errors.append(f"{prefix}: unknown HuntingAnimal {ani!r}")

        elif op in ("ranching_buy_land", "ranching_remove_enclosure"):
            land = _norm_id(params.get("land"))
            if not land:
                errors.append(f"{prefix}: {op} requires params.land (e.g. 'MelvorBase:Land1')")
            elif ranch_lands_set and land not in ranch_lands_set:
                errors.append(f"{prefix}: unknown RanchingLand {land!r}")

        elif op == "ranching_buy_enclosure":
            land = _norm_id(params.get("land"))
            enc = _norm_id(params.get("enclosure"))
            if not land or not enc:
                errors.append(f"{prefix}: ranching_buy_enclosure requires params.land and params.enclosure")
            else:
                if ranch_lands_set and land not in ranch_lands_set:
                    errors.append(f"{prefix}: unknown RanchingLand {land!r}")
                if ranch_encs_set and enc not in ranch_encs_set:
                    errors.append(f"{prefix}: unknown RanchingEnclosure {enc!r}")

        elif op == "ranching_upgrade_enclosure":
            land = _norm_id(params.get("land"))
            if not land:
                errors.append(f"{prefix}: ranching_upgrade_enclosure requires params.land")
            elif ranch_lands_set and land not in ranch_lands_set:
                errors.append(f"{prefix}: unknown RanchingLand {land!r}")
            if params.get("enclosure"):
                enc = _norm_id(params.get("enclosure"))
                if ranch_encs_set and enc not in ranch_encs_set:
                    errors.append(f"{prefix}: unknown RanchingEnclosure {enc!r}")

        elif op == "ranching_buy_enclosure_upgrade":
            land = _norm_id(params.get("land"))
            upg = _norm_id(params.get("upgrade"))
            if not land or not upg:
                errors.append(f"{prefix}: ranching_buy_enclosure_upgrade requires params.land and params.upgrade")
            else:
                if ranch_lands_set and land not in ranch_lands_set:
                    errors.append(f"{prefix}: unknown RanchingLand {land!r}")
                if ranch_upgs_set and upg not in ranch_upgs_set:
                    errors.append(f"{prefix}: unknown RanchingEnclosureUpgrade {upg!r}")

        elif op in ("ranching_buy_animal", "ranching_toggle_autobuy"):
            land = _norm_id(params.get("land"))
            ani = _norm_id(params.get("animal"))
            if not land or not ani:
                errors.append(f"{prefix}: {op} requires params.land and params.animal")
            else:
                if ranch_lands_set and land not in ranch_lands_set:
                    errors.append(f"{prefix}: unknown RanchingLand {land!r}")
                if ranch_animals_set and ani not in ranch_animals_set:
                    errors.append(f"{prefix}: unknown RanchingAnimal {ani!r}")

        elif op == "ranching_sell_animal":
            land = _norm_id(params.get("land"))
            if not land:
                errors.append(f"{prefix}: ranching_sell_animal requires params.land")
            elif ranch_lands_set and land not in ranch_lands_set:
                errors.append(f"{prefix}: unknown RanchingLand {land!r}")
            if params.get("animal"):
                ani = _norm_id(params.get("animal"))
                if ranch_animals_set and ani not in ranch_animals_set:
                    errors.append(f"{prefix}: unknown RanchingAnimal {ani!r}")

        # Validate `until` on continuous steps
        until = step.get("until")
        if op in CONTINUOUS_OPS:
            if not until and idx < len(steps) - 1:
                warnings.append(
                    f"{prefix} ({op}): no 'until' condition; step will execute as fire-and-forget and immediately move to step[{idx+1}]!"
                )
            elif isinstance(until, dict):
                iq = until.get("item_qty")
                if isinstance(iq, dict) and iq.get("item") and items_set and _norm_id(iq["item"]) not in items_set:
                    errors.append(f"{prefix}: until.item_qty unknown item {iq['item']!r}")
                ig = until.get("item_gained")
                if isinstance(ig, dict) and ig.get("item") and items_set and _norm_id(ig["item"]) not in items_set:
                    errors.append(f"{prefix}: until.item_gained unknown item {ig['item']!r}")
                qs = until.get("quest_step_done")
                if isinstance(qs, dict) and qs.get("quest") and quests_set and _norm_id(qs["quest"]) not in quests_set:
                    errors.append(f"{prefix}: until.quest_step_done unknown quest {qs['quest']!r}")

    return {
        "valid": len(errors) == 0,
        "step_count": len(steps),
        "errors": errors,
        "warnings": warnings,
    }
