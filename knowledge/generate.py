#!/usr/bin/env python3
"""Generate the comprehensive Melvor Idle 2 knowledge base completely OFFLINE.

Input : data/MelvorBase.json + data/zh_CN.po (extracted from Melvor2.exe via
        extract_offline.py — no need to launch the game!)
Output:
  - README.md
  - quests.md                  (All 37 quests: Act 1/2, MainQuests, SideQuests,
                                prerequisites, steps, tasks, goals, hand-in costs, rewards)
  - interlinks.md              (Cross-skill + combat drops + quest demands item graph)
  - skills/*.md                (All skills, Combat areas/dungeons/enemies/spells/prayers/slayer,
                                Shop with exact prices & buy limits, Upgrades/Toolbelt/Pets)
  - data/items_index.json      (Fast lookup index for MCP search_knowledge & plan validation)
  - data/quests_index.json     (Structured quest guide for MCP & planning)

Run:
    python extract_offline.py && python generate.py
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
DATA_DIR = HERE / "data"
BASE_JSON = DATA_DIR / "MelvorBase.json"
ZH_PO = DATA_DIR / "zh_CN.po"
META_JSON = DATA_DIR / "extract_meta.json"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def short_id(oid: str | None) -> str:
    if not oid:
        return ""
    return oid.split(":", 1)[1] if ":" in oid else oid


def full_id(oid: str | None, ns: str = "MelvorBase") -> str:
    if not oid:
        return ""
    return oid if ":" in oid else f"{ns}:{oid}"


# Official Simplified Chinese map (English msgid -> zh_CN msgstr), populated in main().
_ZH_MAP: dict[str, str] = {}


def zh_term(term: str) -> str:
    """Translate an arbitrary English game term via zh_CN.po, else return as-is."""
    return _ZH_MAP.get(term, term)


def _is_placeholder(s: str) -> bool:
    return s.startswith("{{") and s.endswith("}}")


def _raw_display_name(obj: dict | None) -> str:
    if not obj:
        return ""
    dn = obj.get("DisplayName")
    if isinstance(dn, dict):
        return dn.get("Singular") or dn.get("Plural") or obj.get("Id", "")
    if isinstance(dn, str) and dn:
        return dn
    return obj.get("Id", "")


def display_name_en(obj: dict | None) -> str:
    """English display name; resolves {{...}} placeholder DisplayNames via Id."""
    en = _raw_display_name(obj)
    if _is_placeholder(en) and obj:
        return short_id(obj.get("Id", "")) or en
    return en


def display_name(obj: dict | None) -> str:
    """Official Simplified Chinese display name from zh_CN.po, falling back to English."""
    en = display_name_en(obj)
    return _ZH_MAP.get(en) or en


def parse_po(path: pathlib.Path) -> dict[str, str]:
    """Minimal GNU gettext .po parser mapping English msgid -> translated msgstr."""
    if not path.is_file():
        return {}
    mapping: dict[str, str] = {}
    msgid_parts: list[str] | None = None
    msgstr_parts: list[str] | None = None
    mode = None

    def flush():
        nonlocal msgid_parts, msgstr_parts
        if msgid_parts is not None and msgstr_parts is not None:
            k = "".join(msgid_parts)
            v = "".join(msgstr_parts)
            if k and v:
                mapping[k] = v
        msgid_parts = None
        msgstr_parts = None

    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            if not line:
                flush()
                mode = None
            continue
        if line.startswith("msgid "):
            flush()
            mode = "id"
            msgid_parts = [json.loads(line[6:])]
            msgstr_parts = None
        elif line.startswith("msgid_plural "):
            mode = "ignore"
        elif line.startswith("msgstr "):
            mode = "str"
            msgstr_parts = [json.loads(line[7:])]
        elif line.startswith("msgstr[0] "):
            mode = "str"
            msgstr_parts = [json.loads(line[10:])]
        elif line.startswith("msgstr["):
            mode = "ignore"
        elif line.startswith('"') and mode in ("id", "str"):
            s = json.loads(line)
            if mode == "id" and msgid_parts is not None:
                msgid_parts.append(s)
            elif mode == "str" and msgstr_parts is not None:
                msgstr_parts.append(s)
    flush()
    return mapping


def strip_bbcode(s: str | None) -> str:
    if not s:
        return ""
    return re.sub(r"\[/?[a-zA-Z0-9_=#]+\]", "", s).replace("\n", " ").strip()


def md_escape(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ").strip()


class GameDB:
    def __init__(self, data: dict, zh_map: dict[str, str]):
        self.raw = data
        self.ns = data.get("Namespace", "MelvorBase")
        self.objs = data["Objects"]
        self.ec = data["EntityConfig"]
        self.zh = zh_map

        # Build fast ID -> object lookup per registry
        self.by_type: dict[str, dict[str, dict]] = {}
        for rtype, arr in self.objs.items():
            if not isinstance(arr, list):
                continue
            tbl: dict[str, dict] = {}
            for o in arr:
                if isinstance(o, dict) and "Id" in o:
                    fid = full_id(o["Id"], self.ns)
                    tbl[fid] = o
                    tbl[o["Id"]] = o
            self.by_type[rtype] = tbl

        # Global full-id -> object fallback lookup (prefer type-aware lookup via name_of_id)
        self.id_to_obj: dict[str, dict] = {}
        for tbl in self.by_type.values():
            for k, o in tbl.items():
                if isinstance(k, str) and ":" in k:
                    self.id_to_obj.setdefault(k, o)

        self.items = self.by_type.get("Item", {})
        self.currencies = self.by_type.get("Currency", {})
        self.enemies = self.by_type.get("Enemy", {})
        self.quests = self.by_type.get("Quest", {})
        self.shop_purchases = self.by_type.get("ShopPurchase", {})
        shop_ec = self.ec.get("MelvorBase:Shop", {}) or self.ec.get("Shop", {})
        self.active_shop_purchase_ids: set[str] = {
            full_id(e["Id"], self.ns)
            for e in (shop_ec.get("Purchases") or [])
            if isinstance(e, dict) and e.get("Id")
        }

    def zh_of(self, en: str) -> str:
        return self.zh.get(en, "")

    def label(self, en: str, include_zh: bool = False) -> str:
        if include_zh and en in self.zh and self.zh[en] != en:
            return f"{en} ({self.zh[en]})"
        return en

    def name_of_id(self, oid: str | None, preferred_types: tuple[str, ...] | None = None) -> str:
        """Resolve an object id to its official Chinese display name.

        Checks ``preferred_types`` registries first to avoid cross-type ID collisions
        (e.g. MelvorBase:Topaz is both an Item and a MiningRecipe).
        """
        if not oid:
            return ""
        fid = full_id(oid, self.ns)
        if preferred_types:
            for rtype in preferred_types:
                obj = self.by_type.get(rtype, {}).get(fid)
                if obj is not None:
                    return display_name(obj)
        obj = self.id_to_obj.get(fid)
        return display_name(obj) if obj else short_id(oid)

    def item_name(self, iid: str | None) -> str:
        if not iid:
            return ""
        obj = self.items.get(iid)
        return display_name(obj) if obj else short_id(iid)

    def item_sell(self, iid: str | None) -> int:
        obj = self.items.get(iid or "")
        if not obj:
            return 0
        sf = obj.get("SellsFor") or {}
        return int(sf.get("Quantity") or 0)

    def currency_name(self, cid: str | None) -> str:
        if not cid:
            return ""
        obj = self.currencies.get(cid)
        return display_name(obj) if obj else short_id(cid)

    def enemy_name(self, eid: str | None) -> str:
        if not eid:
            return ""
        obj = self.enemies.get(eid)
        return display_name(obj) if obj else short_id(eid)

    def quest_name(self, qid: str | None) -> str:
        if not qid:
            return ""
        obj = self.quests.get(qid)
        return display_name(obj) if obj else short_id(qid)

    def fmt_req(self, req: dict) -> str:
        rtype = short_id(req.get("Type"))
        d = req.get("Data") or {}
        if rtype == "Level":
            ent = short_id((d.get("Component") or {}).get("Entity"))
            return f"{zh_term(ent)} Lv.{d.get('Level')}"
        if rtype == "QuestComplete":
            qid = d.get("Quest")
            return f"Quest:{self.quest_name(qid)}({short_id(qid)})"
        if rtype == "QuestStepActive":
            qid = d.get("Quest")
            return f"QuestStep:{self.quest_name(qid)}#{d.get('Step')}"
        if rtype == "ShopPurchase":
            sp = d.get("ShopPurchase")
            sp_obj = self.shop_purchases.get(sp or "")
            nm = display_name(sp_obj) if sp_obj else short_id(sp)
            amt = d.get("Amount")
            return f"Shop:{nm}" + (f"×{amt}" if amt and amt > 1 else "")
        if rtype == "EnemyStatistic":
            en = self.enemy_name(d.get("Enemy"))
            return f"击杀 {d.get('Value')}× {en}"
        if rtype == "DungeonStatistic":
            return f"通关 {d.get('Value')}× {self.name_of_id(d.get('Dungeon'), ('Dungeon',))}"
        if rtype == "ItemFound":
            return f"发现物品:{self.item_name(d.get('Item'))}"
        if rtype == "ItemOwned":
            return f"持有 {d.get('Quantity', 1)}× {self.item_name(d.get('Item'))}"
        if rtype == "ItemStatistic":
            item_s = self.item_name(d.get("Item"))
            stat_s = short_id(d.get("Statistic"))
            return f"{stat_s}: {int(d.get('Value') or 0):,}× {item_s}"
        if rtype == "ValueStatistic":
            return f"{short_id(d.get('Statistic'))} ≥ {int(d.get('Value') or 0):,}"
        if rtype == "AgilityTechniqueLevel":
            return f"灵巧技巧 {self.name_of_id(d.get('Technique'), ('AgilityTechnique',))} Lv.{d.get('Level')}"
        if rtype == "AgilityNumTechniquesLevel":
            return f"任意 {d.get('NumTechniques')} 项灵巧技巧达到 Lv.{d.get('Level')}"
        if rtype == "AgilityCourseStatistic":
            return f"完成灵巧赛道 {self.name_of_id(d.get('Course'), ('AgilityCourse',))} {int(d.get('Value') or 0):,} 次"
        if rtype == "AgilityShortcutsCreated":
            return f"建造灵巧捷径 ≥ {d.get('Count')} 个"
        if rtype == "AstrologyMajorNodeUnlockCount":
            con = self.name_of_id(d.get("Constellation"), ("AstrologyConstellation",))
            cnt = d.get("Count") or d.get("Value")
            return f"星象学 {con} 解锁主节点 ≥ {cnt}" if d.get("Constellation") else f"星象学解锁主节点 ≥ {cnt}"
        if rtype == "AstrologyMinorNodeUnlockCount":
            con = self.name_of_id(d.get("Constellation"), ("AstrologyConstellation",))
            cnt = d.get("Count") or d.get("Value")
            return f"星象学 {con} 解锁次节点 ≥ {cnt}" if d.get("Constellation") else f"星象学解锁次节点 ≥ {cnt}"
        if rtype == "AstrologyMajorNodeUnlocked":
            return f"星象学主节点:{self.name_of_id(d.get('MajorNode'), ('AstrologyNode',))}"
        if rtype == "AstrologyEventStatistic":
            return f"星象学观测 {self.name_of_id(d.get('Event'), ('AstrologyItemEvent', 'AstrologyBonusEvent', 'AstrologyEvent'))} {int(d.get('Value') or 0):,} 次"
        if rtype == "SlayerMasterStatistic":
            return f"屠杀者大师 {self.name_of_id(d.get('Master'), ('SlayerMaster',))} 完成任务 ≥ {d.get('Value')}"
        if rtype == "PetUnlocked":
            pet_id = d.get("Pet")
            pet_obj = self.by_type.get("Pet", {}).get(pet_id or "")
            pnm = display_name(pet_obj) if pet_obj else short_id(pet_id)
            return f"解锁宠物 {pnm} ({short_id(pet_id)})"
        if rtype == "RanchingAnimalStatistic":
            return f"畜牧 {self.name_of_id(d.get('Animal'), ('RanchingAnimal',))} {short_id(d.get('Statistic'))} ≥ {int(d.get('Value') or 0):,}"
        if rtype == "HuntingMaxLevelAnimals":
            return f"狩猎图鉴 {d.get('Count')} 种动物达到 Lv.{d.get('Level')}"
        if rtype == "HuntingUniqueRareSpeciesFound":
            return f"狩猎发现 {d.get('Count')} 种稀有物种"
        if rtype == "HuntingUniqueCollectablesFound":
            return f"狩猎发现 {d.get('Count')} 种收集品"
        if rtype == "HuntingAnimalSpecies":
            return f"狩猎捕获物种 {self.name_of_id(d.get('Species'), ('HuntingSpecies', 'HuntingAnimalSpecies'))} ≥ {int(d.get('Value') or 0):,}"
        if rtype == "MasteryGuildRank":
            return f"MasteryRank:{short_id(d.get('Rank'))}"
        if rtype == "Completion":
            return f"Completion:{d}"
        # Fallback compact format
        compact = {k: short_id(v) if isinstance(v, str) else v for k, v in d.items() if k not in ("IsOr", "Component")}
        return f"{rtype}({compact})" if compact else rtype

    def req_level(self, reqs: list | None, skill_hint: str | None = None) -> int | None:
        if not reqs:
            return None
        fallback = None
        for r in reqs:
            if short_id(r.get("Type")) == "Level":
                d = r.get("Data") or {}
                ent = short_id((d.get("Component") or {}).get("Entity"))
                lvl = d.get("Level")
                if lvl is None:
                    continue
                if skill_hint and ent.lower() == skill_hint.lower():
                    return int(lvl)
                if fallback is None:
                    fallback = int(lvl)
        return fallback

    def fmt_reqs(self, reqs: list | None, skip_skill_level: str | None = None) -> str:
        if not reqs:
            return ""
        parts = []
        for r in reqs:
            if skip_skill_level and short_id(r.get("Type")) == "Level":
                ent = short_id(((r.get("Data") or {}).get("Component") or {}).get("Entity"))
                if ent.lower() == skip_skill_level.lower():
                    continue
            parts.append(self.fmt_req(r))
        return ", ".join(parts)

    def fmt_costs(self, costs: dict | None) -> str:
        if not costs:
            return ""
        parts = []
        for c in costs.get("Currencies") or []:
            qty = c.get("Quantity", 0)
            parts.append(f"{qty:,} {self.currency_name(c.get('Currency'))}")
        for c in costs.get("Currency") or []:
            qty = c.get("Quantity", 0)
            parts.append(f"{qty:,} {self.currency_name(c.get('Currency'))}")
        for it in costs.get("Items") or []:
            qty = it.get("Quantity", 1)
            nm = self.item_name(it.get("Item"))
            parts.append(f"{qty}× {nm}" if qty != 1 else nm)
        return ", ".join(parts)

    def fmt_item_list(self, items: list | None) -> str:
        if not items:
            return ""
        parts = []
        for it in items:
            if not isinstance(it, dict):
                continue
            iid = it.get("Item")
            nm = self.item_name(iid)
            qty = it.get("Quantity")
            mn, mx = it.get("MinQuantity"), it.get("MaxQuantity")
            chance = it.get("Chance")
            s = nm
            if qty is not None and qty != 1:
                s = f"{qty}× {s}"
            elif mn is not None and mx is not None and (mn != 1 or mx != 1):
                s = f"{mn}-{mx}× {s}"
            if chance is not None and chance < 1:
                pct = round(float(chance) * 100, 2)
                s = f"{s} ({pct:g}%)"
            parts.append(s)
        return ", ".join(parts)

    def parse_goal_conditions(self, conds: list | None) -> tuple[list[dict], list[str], dict]:
        """Parse Goal.Data.Conditions into (structured_list, text_parts, flat_fields)."""
        structured: list[dict] = []
        texts: list[str] = []
        flat: dict = {}
        for c in conds or []:
            ctype = short_id(c.get("Type"))
            cd = c.get("Data") or {}
            comp_side = short_id((cd.get("Component") or {}).get("Component"))
            if ctype == "EnemyCombatLevelCondition":
                mn = cd.get("MinCombatLevel")
                mx = cd.get("MaxCombatLevel")
                structured.append({
                    "type": ctype,
                    "min_combat_level": mn,
                    "max_combat_level": mx,
                })
                if mn is not None:
                    flat["enemy_combat_level_min"] = mn
                if mx is not None:
                    flat["enemy_combat_level_max"] = mx
                if mn is not None and mx is not None:
                    texts.append(f"战斗等级 {mn}–{mx} 的敌人")
                elif mn is not None:
                    texts.append(f"战斗等级 ≥ {mn} 的敌人")
                elif mx is not None:
                    texts.append(f"战斗等级 ≤ {mx} 的敌人")
            elif ctype == "CharacterUsingCombatStyle":
                style = short_id(cd.get("Style"))
                target = comp_side or "Player"
                structured.append({
                    "type": ctype,
                    "character": target,
                    "style": cd.get("Style"),
                })
                if target == "Enemy":
                    flat["enemy_combat_style"] = style
                    texts.append(f"敌人使用 {zh_term(style)}")
                else:
                    flat["combat_style"] = style
                    texts.append(f"使用 {zh_term(style)}")
            elif ctype == "CharacterUsingStance":
                stance = short_id(cd.get("Stance"))
                target = comp_side or "Player"
                structured.append({
                    "type": ctype,
                    "character": target,
                    "stance": cd.get("Stance"),
                })
                if target == "Enemy":
                    flat["enemy_stance"] = stance
                    texts.append(f"敌人架势 {zh_term(stance)}")
                else:
                    flat["stance"] = stance
                    texts.append(f"架势 {zh_term(stance)}")
            elif ctype == "FightingSlayerTask":
                structured.append({"type": ctype})
                flat["slayer_task_only"] = True
                texts.append("屠杀者任务目标")
            elif ctype == "TotalPrayerCostActive":
                min_cost = cd.get("MinBaseTotalCost")
                cur = short_id(cd.get("PrayerCurrency"))
                structured.append({
                    "type": ctype,
                    "min_base_total_cost": min_cost,
                    "currency": cd.get("PrayerCurrency"),
                })
                flat["min_prayer_cost_active"] = min_cost
                texts.append(f"激活祝祭基础消耗 ≥ {min_cost} {cur}".strip())
            elif ctype == "CharacterHasArmour":
                mn = cd.get("MinArmour")
                mx = cd.get("MaxArmour")
                target = comp_side or "Enemy"
                structured.append({
                    "type": ctype,
                    "character": target,
                    "min_armour": mn,
                    "max_armour": mx,
                })
                who = "敌人" if target == "Enemy" else "玩家"
                if mn is not None and mx is not None:
                    texts.append(f"{who}护甲 {mn}–{mx}")
                elif mn is not None:
                    texts.append(f"{who}护甲 ≥ {mn}")
                elif mx is not None:
                    texts.append(f"{who}护甲 ≤ {mx}")
            elif ctype == "CharacterHasWard":
                mn = cd.get("MinWard")
                mx = cd.get("MaxWard")
                target = comp_side or "Enemy"
                structured.append({
                    "type": ctype,
                    "character": target,
                    "min_ward": mn,
                    "max_ward": mx,
                })
                who = "敌人" if target == "Enemy" else "玩家"
                if mn is not None and mx is not None:
                    texts.append(f"{who}护盾 {mn}–{mx}")
                elif mn is not None:
                    texts.append(f"{who}护盾 ≥ {mn}")
                elif mx is not None:
                    texts.append(f"{who}护盾 ≤ {mx}")
            else:
                compact = {k: short_id(v) if isinstance(v, str) else v for k, v in cd.items() if k not in ("IsOr", "Component")}
                structured.append({"type": ctype, "data": compact})
                texts.append(f"{ctype}({compact})" if compact else ctype)
        return structured, texts, flat

    def fmt_trigger_goal(self, tg: dict) -> tuple[str, str, str]:
        """Format TriggerGoal -> (description, target_id, target_desc)."""
        ttype = short_id(tg.get("Type"))
        d = tg.get("Data") or {}
        if ttype == "EquipmentItemEquipped":
            iid = d.get("Item") or ""
            nm = self.item_name(iid)
            return f"装备物品 {nm} (`{short_id(iid)}`)", iid, nm
        if ttype == "ToolbeltItemEquipped":
            iid = d.get("Item") or ""
            sc = d.get("SlotCategory") or ""
            if iid:
                nm = self.item_name(iid)
                return f"工具带装备 {nm} (`{short_id(iid)}`)", iid, nm
            return f"工具带装备 {short_id(sc)}", sc, short_id(sc)
        if ttype == "RanchingSameAnimalCount":
            aid = d.get("Animal") or ""
            cnt = d.get("MinimumCount", 1)
            same = "（同围栏）" if d.get("SameEnclosure") else ""
            anm = self.name_of_id(aid, ("RanchingAnimal",))
            return f"畜牧同时饲养 ≥ {cnt} 只 {anm}{same}", aid, anm
        compact = {k: short_id(v) if isinstance(v, str) else v for k, v in d.items() if k not in ("Component", "Chance", "Conditions")}
        return f"触发:{ttype}({compact})" if compact else f"触发:{ttype}", "", ttype

    def _recipe_or_cat_label(self, d: dict, preferred_types: tuple[str, ...] | None = None) -> tuple[str, str]:
        """Return (display_label, target_id) for recipe/subcategory/category goals."""
        if d.get("Recipe"):
            rid = d["Recipe"]
            return self.name_of_id(rid, preferred_types), rid
        if d.get("Subcategory"):
            sid = d["Subcategory"]
            obj = self.by_type.get("RecipeSubcategory", {}).get(sid)
            nm = display_name(obj) if obj else short_id(sid)
            return f"[{nm}]", sid
        if d.get("Category"):
            cid = d["Category"]
            obj = self.by_type.get("RecipeCategory", {}).get(cid)
            nm = display_name(obj) if obj else short_id(cid)
            return f"[{nm}]", cid
        return "任意配方", ""

    def fmt_goal(self, g: dict) -> str:
        gtype = short_id(g.get("Type"))
        d = g.get("Data") or {}
        mx = d.get("MaxProgress", 1)
        mx_s = f"{int(mx):,}" if isinstance(mx, (int, float)) and mx == int(mx) else str(mx)
        _, cond_texts, cond_flat = self.parse_goal_conditions(d.get("Conditions"))

        def _append_conds(base: str, skip_style: str | None = None, skip_stance: str | None = None) -> str:
            extras = []
            for ct in cond_texts:
                if skip_style and ct == f"使用 {skip_style}":
                    continue
                if skip_stance and ct == f"架势 {skip_stance}":
                    continue
                extras.append(ct)
            return f"{base}（{'，'.join(extras)}）" if extras else base

        if gtype == "CombatKillEnemy":
            style = short_id(d.get("PlayerCombatStyle")) or cond_flat.get("combat_style") or ""
            stance = short_id(d.get("PlayerStance")) or cond_flat.get("stance") or ""
            en = self.enemy_name(d.get("Enemy")) if d.get("Enemy") else ""
            # Promote combat-level / enemy-style condition into target text when Enemy is null
            rem_conds = list(cond_texts)
            if not en:
                lvl_parts = [c for c in rem_conds if c.startswith("战斗等级")]
                if lvl_parts:
                    en = lvl_parts[0]
                    rem_conds.remove(lvl_parts[0])
                elif "屠杀者任务目标" in rem_conds:
                    en = "屠杀者任务目标"
                    rem_conds.remove("屠杀者任务目标")
                else:
                    en = "任意敌人"
            rem_conds = [c for c in rem_conds if c != f"使用 {zh_term(style)}" and c != f"架势 {zh_term(stance)}"]
            tags = [zh_term(x) for x in (style, stance) if x]
            tag_s = f" [{'/'.join(tags)}]" if tags else ""
            cond_s = f"（{'，'.join(rem_conds)}）" if rem_conds else ""
            return f"击杀 {mx_s}× {en}{cond_s}{tag_s}"
        if gtype == "CombatKillEnemyTime":
            sec = round(float(d.get("TimeMS") or 0) / 1000, 1)
            en = self.enemy_name(d.get("Enemy")) if d.get("Enemy") else "敌人"
            return _append_conds(f"{sec:g}s 内击杀 {mx_s}× {en}")
        if gtype == "CompleteDungeon":
            return _append_conds(f"通关 {mx_s}× {self.name_of_id(d.get('Dungeon'), ('Dungeon',))}")
        if gtype == "ActionGainItem":
            ent = zh_term(short_id((d.get("Component") or {}).get("Entity")))
            it = self.item_name(d.get("Item")) if d.get("Item") else "任意物品"
            return _append_conds(f"通过 {ent} 获取 {mx_s}× {it}")
        if gtype == "ArtisanCreateRecipe":
            ent = zh_term(short_id((d.get("Component") or {}).get("Entity")))
            lbl, _ = self._recipe_or_cat_label(d, ("ArtisanRecipe",))
            return _append_conds(f"{ent} 制作 {mx_s}× {lbl}")
        if gtype == "ArtisanCreateRecipeGoalCategory":
            ent = zh_term(short_id((d.get("Component") or {}).get("Entity")))
            return _append_conds(f"{ent} 制作 {mx_s}× [{short_id(d.get('GoalCategory'))}]")
        if gtype == "MiningMineRock":
            lbl, _ = self._recipe_or_cat_label(d, ("MiningRecipe",))
            if lbl == "任意配方" and d.get("Rock"):
                lbl = self.name_of_id(d.get("Rock"), ("MiningRecipe",))
            return _append_conds(f"采矿 {mx_s}× {lbl}")
        if gtype == "MiningEarlyBreak":
            lbl = self.name_of_id(d.get("Recipe"), ("MiningRecipe",)) if d.get("Recipe") else "矿石"
            return _append_conds(f"采矿触发提前破岩 {mx_s} 次 ({lbl})")
        if gtype == "WoodcuttingCutTree":
            lbl = self.name_of_id(d.get("Recipe") or d.get("Tree"), ("WoodcuttingRecipe",)) or "任意树木"
            return _append_conds(f"伐木 {mx_s}× {lbl}")
        if gtype == "WoodcuttingDamageTree":
            lbl = self.name_of_id(d.get("Recipe"), ("WoodcuttingRecipe",)) if d.get("Recipe") else "树木"
            return _append_conds(f"伐木对 {lbl} 造成总伤害 {mx_s}")
        if gtype == "WoodcuttingInstantCut":
            lbl = self.name_of_id(d.get("Recipe"), ("WoodcuttingRecipe",)) if d.get("Recipe") else "树木"
            return _append_conds(f"伐木触发瞬间砍倒 {mx_s} 次 ({lbl})")
        if gtype == "FishingFishRecipe":
            lbl = self.name_of_id(d.get("Recipe"), ("FishingRecipe",)) if d.get("Recipe") else "任意钓点"
            return _append_conds(f"钓鱼 {mx_s}× {lbl}")
        if gtype == "FiremakingBurnRecipe":
            lbl = self.name_of_id(d.get("Recipe"), ("FiremakingRecipe",)) if d.get("Recipe") else "任意木材"
            return _append_conds(f"生火燃烧 {mx_s}× {lbl}")
        if gtype == "FarmingPlantRecipe":
            lbl, _ = self._recipe_or_cat_label(d, ("FarmingRecipe",))
            return _append_conds(f"农务种植 {mx_s}× {lbl}")
        if gtype == "FarmingHarvestRecipe":
            lbl, _ = self._recipe_or_cat_label(d, ("FarmingRecipe",))
            return _append_conds(f"农务收获 {mx_s}× {lbl}")
        if gtype == "HuntingTrapAnimal":
            tgt = self.name_of_id(d.get("Species") or d.get("Animal") or d.get("Recipe"), ("HuntingSpecies", "HuntingAnimalSpecies", "HuntingRecipe")) or "任意猎物"
            flags = []
            if d.get("UsingBait"):
                flags.append("使用诱饵")
            if d.get("WithoutFail"):
                flags.append("零失败")
            fl = f" [{','.join(flags)}]" if flags else ""
            return _append_conds(f"狩猎捕获 {mx_s}× {tgt}{fl}")
        if gtype == "HuntingTrapAnimalLocation":
            return _append_conds(f"在 {self.name_of_id(d.get('Location'), ('HuntingLocation',))} 狩猎捕获 {mx_s} 次")
        if gtype == "ThievingPickpocketTarget":
            target = self.name_of_id(d.get("Recipe") or d.get("Target") or d.get("Location"), ("ThievingRecipe", "ThievingLocation")) or "目标"
            return _append_conds(f"扒窃 {mx_s}× {target}")
        if gtype == "ThievingPickpocketTargetType":
            loc = self.name_of_id(d.get("Location"), ("ThievingLocation",)) or "任意地点"
            tt = short_id(d.get("TargetType")) or "目标"
            return _append_conds(f"在 {loc} 扒窃 {mx_s}× [{tt}]")
        if gtype == "AgilityCompleteCourse":
            return _append_conds(f"灵巧完成 {mx_s}× {self.name_of_id(d.get('Course'), ('AgilityCourse',))}")
        if gtype == "AstrologyObserveEvent":
            return _append_conds(f"星象学观测 {mx_s}× {self.name_of_id(d.get('Constellation') or d.get('Event'), ('AstrologyConstellation', 'AstrologyItemEvent', 'AstrologyBonusEvent')) or '事件'}")
        if gtype == "CookRecipe":
            lbl, _ = self._recipe_or_cat_label(d, ("CookingRecipe",))
            return _append_conds(f"烹饪 {mx_s}× {lbl}")
        if gtype == "ActionGainItemValue":
            ent = zh_term(short_id((d.get("Component") or {}).get("Entity")))
            it = self.item_name(d.get("Item")) if d.get("Item") else ""
            it_s = f"({it})" if it else ""
            return _append_conds(f"{ent} 产出总价值{it_s} ≥ {mx_s} GP")
        if gtype == "CombatDamageEnemy":
            en = f"对 {self.enemy_name(d.get('Enemy'))} " if d.get("Enemy") else ""
            return _append_conds(f"{en}造成总伤害 {mx_s}")
        if gtype == "CombatEvadeAttacks":
            en = f"（来自 {self.enemy_name(d.get('Enemy'))}）" if d.get("Enemy") else ""
            return _append_conds(f"闪避攻击 {mx_s} 次{en}")
        if gtype == "CombatSingleHitDamage":
            min_dmg = d.get("MinDamage")
            if min_dmg:
                return _append_conds(f"单次命中伤害 ≥ {int(min_dmg):,} 共 {mx_s} 次")
            return _append_conds(f"单次命中伤害 ≥ {mx_s}")
        if gtype == "CombatHealFromAutoEat":
            return _append_conds(f"自动进食回复 {mx_s}")
        if gtype == "CombatStealHitpoints":
            return _append_conds(f"生命偷取回复 {mx_s}")
        if gtype == "CombatDamageDealtByEffect":
            return _append_conds(f"通过状态 {zh_term(short_id(d.get('CombatEffect')))} 造成伤害 {mx_s}")
        if gtype == "CombatApplyEffect":
            return _append_conds(f"施加状态 {zh_term(short_id(d.get('Effect')))} {mx_s} 次")
        if gtype == "CombatDamageNegatedByWard":
            return _append_conds(f"护盾(Ward)抵挡伤害 {mx_s}")
        if gtype == "SpendPrayerCurrency":
            cur = short_id(d.get("Currency")) or "PrayerPoints"
            return _append_conds(f"消耗 {mx_s} {cur}")
        if gtype in ("ArtisanPreserveItem", "PreserveHerbloreItem", "PreserveCookingItem"):
            ent = zh_term(short_id((d.get("Component") or {}).get("Entity"))) or gtype.replace("Preserve", "").replace("Item", "")
            it = self.item_name(d.get("Item")) if d.get("Item") else "材料"
            return _append_conds(f"{ent} 触发保留 {mx_s}× {it}")
        if gtype == "ArtisanSkipStep":
            ent = zh_term(short_id((d.get("Component") or {}).get("Entity")))
            return _append_conds(f"{ent} 跳过步骤 {mx_s} 次")
        if gtype == "ArtisanCompleteStep":
            ent = zh_term(short_id((d.get("Component") or {}).get("Entity")))
            lbl = f" ({self.name_of_id(d.get('Recipe'), ('ArtisanRecipe',))})" if d.get("Recipe") else ""
            return _append_conds(f"{ent} 完成步骤 {mx_s} 次{lbl}")
        if gtype == "HerbloreBrewPotionGroup":
            pot = short_id(d.get("Potency"))
            pg = short_id(d.get("PotionGroup"))
            pot_s = f" [{pot}]" if pot else ""
            return _append_conds(f"草药学酿造 {mx_s}× {pg}{pot_s}")
        if gtype == "HerbloreBrewPotionCategory":
            pot = short_id(d.get("Potency"))
            cat = short_id(d.get("Category") or d.get("PotionClass") or "药水")
            pot_s = f" [{pot}]" if pot else ""
            return _append_conds(f"草药学酿造 {mx_s}× {cat}{pot_s}")
        if gtype == "RanchingPetAnimal":
            tgt = self.name_of_id(d.get("Variant") or d.get("Animal"), ("RanchingAnimalVariant", "RanchingAnimal")) or "任意畜牧动物"
            return _append_conds(f"抚摸 {mx_s} 次 {tgt}")
        return _append_conds(f"{gtype} (×{mx_s}) { {k: short_id(v) if isinstance(v, str) else v for k, v in d.items() if k not in ('Id', 'MaxProgress', 'Component', 'Conditions')} }")

    def fmt_bonus_dict(self, bonuses: dict | None) -> str:
        if not bonuses:
            return ""
        parts = []
        for scope, key in (("", "Component"), ("Global.", "Global")):
            for b in bonuses.get(key) or []:
                st = (b.get("Stat") or {}).get("Name", "") or b.get("StatGroup", "")
                val = b.get("Value")
                lc = b.get("LocalContext") or {}
                ent = short_id((lc.get("Component") or {}).get("Entity"))
                ctx_extras = [
                    short_id(lc.get(ck))
                    for ck in ("Recipe", "Category", "Subcategory", "CombatStat", "CombatStyle", "DamageType", "Element", "Constellation", "Technique", "Effect", "Item")
                    if lc.get(ck) and lc.get(ck) != "Placeholder:Placeholder"
                ]
                prefix = scope
                if not scope and ent:
                    prefix = f"{ent}."
                ctx_s = f"({','.join(ctx_extras)})" if ctx_extras else ""
                if isinstance(val, float) and abs(val) < 2.5 and (
                    "Chance" in st or "Percent" in st or "Multiplier" in st or "Preservation" in st
                    or "Threshold" in st or "Efficiency" in st or "Lifesteal" in st
                ):
                    parts.append(f"{prefix}{st}{ctx_s} {val*100:+.1f}%")
                else:
                    parts.append(f"{prefix}{st}{ctx_s} {val:+g}" if isinstance(val, (int, float)) else f"{prefix}{st}{ctx_s}={val}")
        for ce in bonuses.get("CombatEffect") or []:
            mod = ce.get("Modifier") or ce
            eff = short_id(((mod.get("Effect") or {}).get("Data") or {}).get("Effect"))
            ch = ce.get("Chance")
            trig = short_id((mod.get("Trigger") or {}).get("Type"))
            if eff:
                ch_s = f"{round(float(ch)*100, 1):g}% " if ch is not None and float(ch) < 1.0 else ""
                parts.append(f"Effect:{ch_s}{eff}" + (f"@{trig}" if trig else ""))
        return ", ".join(parts)


# ---------------------------------------------------------------------------
# Generators
# ---------------------------------------------------------------------------

def generate_quests(db: GameDB) -> tuple[str, list[dict]]:
    cats = {full_id(c["Id"]): display_name(c) for c in db.objs.get("QuestCategory", [])}
    cat_order = ["MelvorBase:Act1", "MelvorBase:Act2", "MelvorBase:Act3", "MelvorBase:Act4", "MelvorBase:MainQuests", "MelvorBase:SideQuests", "MelvorBase:OtherQuests"]

    grouped: dict[str, list[dict]] = defaultdict(list)
    for q in db.objs.get("Quest", []):
        grouped[q.get("Category", "MelvorBase:OtherQuests")].append(q)

    lines = [
        "# Melvor Idle 2 任务系统（Quests）全览",
        "",
        f"> 离线提取自 `MelvorBase.json`，共 **{len(db.objs.get('Quest', []))}** 个任务（含 Act 1 / Act 2 主线、后续主线占位、支线任务）。",
        "> 主线任务按 Act 1 (`MQ1`→`MQ8`) → Act 2 (`MQ9`→`MQ17`) 串行推进；支线任务 (`SideQuests`) 多无前置任务，可与技能练级并行推进。",
        "> **计划调度避坑**：任务制作/破墙步（如 `CanyonSupport` 10 步、`FortressWall1/2` 50 HP、`ReinforcedWoodcuttersAxe` 25 步）**严禁用 `action_count` 判停**；请用 `{\"quest_step_done\": {\"quest\": \"MelvorBase:MQ5\", \"step\": \"2\"}}`（**`step` 必须为字符串**）、`item_gained` 或 `item_qty`（注意任务制造目标只计活跃期新增量）。",
        "",
    ]

    index_list: list[dict] = []

    for cid in cat_order:
        qs = grouped.get(cid, [])
        if not qs:
            continue
        cname = cats.get(cid, short_id(cid))
        lines.append(f"## {cname}（{len(qs)} 个）")
        lines.append("")

        for q in qs:
            qid = full_id(q["Id"])
            name_en = display_name_en(q)
            zh = db.zh_of(name_en)
            title = zh or name_en
            reqs = db.fmt_reqs(q.get("Requirements"))
            vis_reqs = []
            for vr_key in ("VisualOnlyRequiredRequirements", "VisualOnlyRecommendedRequirements"):
                vr = q.get(vr_key) or {}
                for cc in vr.get("CustomConditions") or []:
                    vis_reqs.append(strip_bbcode(cc))
                for c in vr.get("Conditions") or []:
                    vis_reqs.append(db.fmt_req(c))
            rewards_str = db.fmt_costs(q.get("Rewards"))
            custom_rew = (q.get("Rewards") or {}).get("CustomRewards")
            if custom_rew:
                if isinstance(custom_rew, str):
                    cr_txt = strip_bbcode(custom_rew)
                else:
                    cr_txt = ", ".join(strip_bbcode(str(x)) for x in custom_rew)
                rewards_str = f"{rewards_str}; {cr_txt}" if rewards_str else cr_txt

            lines.append(f"### `{qid}` — {title}")
            if reqs:
                lines.append(f"- **前置条件**：{reqs}")
            if vis_reqs:
                lines.append(f"- **提示/推荐要求**：{'; '.join(vis_reqs)}")
            if rewards_str:
                lines.append(f"- **奖励**：{rewards_str}")

            step_records = []
            for idx, step in enumerate(q.get("Steps") or []):
                s_desc = strip_bbcode(step.get("Description"))
                tasks_out = []
                for t in step.get("TasksInOrder") or []:
                    t_parts = []
                    for g in t.get("Goals") or []:
                        t_parts.append(db.fmt_goal(g))
                    for cg in t.get("ConditionGoals") or []:
                        t_parts.append("条件:" + db.fmt_req(cg))
                    cost_s = db.fmt_costs(t.get("Costs"))
                    if cost_s:
                        t_parts.append(f"提交材料/费用: {cost_s}")
                    tasks_out.append(" | ".join(t_parts) if t_parts else "对话/自动完成")
                lines.append(f"  - **Step {idx}** (`{step.get('Id')}`): {' → '.join(tasks_out)}" + (f" *(说明: {s_desc})*" if s_desc else ""))
                step_records.append({
                    "id": step.get("Id"),
                    "description": s_desc,
                    "tasks": [
                        {
                            "id": t.get("Id"),
                            "goals": [db.fmt_goal(g) for g in (t.get("Goals") or [])],
                            "condition_goals": [db.fmt_req(cg) for cg in (t.get("ConditionGoals") or [])],
                            "costs_items": [{"item": it.get("Item"), "name": db.item_name(it.get("Item")), "qty": it.get("Quantity", 1)} for it in ((t.get("Costs") or {}).get("Items") or [])],
                            "costs_currencies": [{"currency": c.get("Currency"), "qty": c.get("Quantity", 0)} for c in ((t.get("Costs") or {}).get("Currencies") or [])],
                        }
                        for t in (step.get("TasksInOrder") or [])
                    ],
                })
            lines.append("")

            index_list.append({
                "id": qid,
                "name": name_en,
                "name_zh": zh,
                "category": cid,
                "requirements": [db.fmt_req(r) for r in (q.get("Requirements") or [])],
                "prereq_quests": [
                    (r.get("Data") or {}).get("Quest")
                    for r in (q.get("Requirements") or [])
                    if short_id(r.get("Type")) == "QuestComplete"
                ],
                "rewards": rewards_str,
                "steps": step_records,
            })

    return "\n".join(lines), index_list


def generate_artisan_skill(db: GameDB, entity_id: str, skill_name: str, registry_key: str) -> str:
    cfg = db.ec.get(entity_id, {})
    recipe_refs = [r["Id"] if isinstance(r, dict) else r for r in cfg.get("Recipes", [])]
    reg = db.by_type.get(registry_key, {})
    recipes = [reg[rid] for rid in recipe_refs if rid in reg]

    lines = [
        f"# {zh_term(skill_name)}（{skill_name}）",
        "",
        f"> 实体 ID：`{entity_id}` | 组件：`Action` | 配方数：{len(recipes)}",
        "",
    ]

    groups: dict[str, list[dict]] = defaultdict(list)
    for r in recipes:
        key = r.get("Subcategory") or r.get("Category") or "Other"
        groups[key].append(r)

    for key in sorted(groups):
        rows = groups[key]
        rows.sort(key=lambda x: (db.req_level(x.get("Requirements"), skill_name) or 999, display_name(x)))
        lines.append(f"## {short_id(key)}")
        lines.append("")
        lines.append("| ID | 名称 | 等级 | 经验 | 间隔(s) | 步骤 | 材料 | 产物 | 需求 |")
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            rid = full_id(r["Id"])
            nm = display_name(r)
            lvl = db.req_level(r.get("Requirements"), skill_name)
            xp = r.get("BaseExperience", "")
            iv = r.get("BaseInterval")
            if iv is None and (r.get("BasePreparingInterval") or r.get("BaseBrewingInterval")):
                iv = (
                    (r.get("BasePreparingInterval") or 0)
                    + (r.get("BaseHeatingInterval") or 0)
                    + (r.get("BaseBrewingInterval") or 0)
                    + (r.get("BaseStirringInterval") or 0)
                    + (r.get("BaseBottlingInterval") or 0)
                )
            iv_s = round(iv / 1000, 2) if iv else ""
            steps = r.get("Steps") or ""
            ing = db.fmt_costs(r.get("Ingredients"))
            prods_parts = [db.fmt_item_list(r.get("Products") or ([r["Product"]] if r.get("Product") else []))]
            cr = r.get("CurrencyReward")
            if isinstance(cr, dict) and cr.get("Currency"):
                prods_parts.append(f"{cr.get('Quantity', 0):,} {db.currency_name(cr['Currency'])}")
            prods = ", ".join(filter(None, prods_parts))
            reqs = db.fmt_reqs(r.get("Requirements"), skip_skill_level=skill_name)
            lines.append(f"| `{rid}` | {md_escape(nm)} | {lvl or ''} | {xp} | {iv_s} | {steps} | {md_escape(ing)} | {md_escape(prods)} | {md_escape(reqs)} |")
        lines.append("")

    # Firemaking bonfires
    if entity_id == "MelvorBase:Firemaking" and db.objs.get("FiremakingBonfire"):
        lines.append("## 篝火（Bonfires）")
        lines.append("")
        lines.append("| ID | 名称 | 需求 | 成本 | 加成 |")
        lines.append("|---|---|---|---|---|")
        for bf in db.objs["FiremakingBonfire"]:
            lines.append(f"| `{full_id(bf['Id'])}` | {md_escape(display_name(bf))} | {md_escape(db.fmt_reqs(bf.get('Requirements')))} | {md_escape(db.fmt_costs(bf.get('PurchaseCosts') or bf.get('Costs')))} | {md_escape(db.fmt_bonus_dict(bf.get('Bonuses')))} |")
        lines.append("")

    # Smithing Sacrificial Anvil Reward Mode
    if entity_id == "MelvorBase:Smithing" and db.objs.get("SacrificialAnvilRewardMode"):
        lines.append("## 献祭铁砧奖励模式（Sacrificial Anvil）")
        lines.append("")
        for m in db.objs["SacrificialAnvilRewardMode"]:
            cats = ", ".join(short_id(c) for c in (m.get("AllowedCategories") or []))
            colls = ", ".join(f"{db.item_name(c.get('Item'))}(w={c.get('Weight',1)})" for c in (m.get("Collectables") or []))
            lines.append(f"- **ID**：`{full_id(m['Id'])}` | **解锁要求**：{db.fmt_reqs(m.get('UnlockRequirements'))}")
            lines.append(f"- **适用分类**：{cats}")
            lines.append(f"- **效果**：额外 XP ×{m.get('BonusXpMultiplier')} (权重 {m.get('BonusXpWeight')}) · 额外售价 ×{m.get('BonusSaleValueMultiplier')} (权重 {m.get('BonusSaleValueWeight')}) · 收集品 (权重 {m.get('CollectableWeight')}): {colls}")
        lines.append("")

    # Beastcrafting Astral Offerings Reward Mode
    if entity_id == "MelvorBase:Beastcrafting" and db.objs.get("AstralOfferingsRewardMode"):
        lines.append("## 星界供奉奖励模式（Astral Offerings）")
        lines.append("")
        for m in db.objs["AstralOfferingsRewardMode"]:
            cats = ", ".join(short_id(c) for c in (m.get("AllowedCategories") or []))
            rews = ", ".join(f"{r.get('Quantity',1)}× {db.item_name(r.get('Item'))} (Lv.{r.get('MinLevel')}-{r.get('MaxLevel')})" for r in (m.get("Rewards") or []))
            lines.append(f"- **ID**：`{full_id(m['Id'])}` | **解锁要求**：{db.fmt_reqs(m.get('UnlockRequirements'))}")
            lines.append(f"- **适用分类**：{cats}")
            lines.append(f"- **等级段奖励**：{rews}")
        lines.append("")

    return "\n".join(lines)


def generate_mining(db: GameDB) -> str:
    recs = list(db.objs.get("MiningRecipe", []))
    recs.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Mining") or 999, display_name(r)))
    lines = [
        "# 采矿（Mining）",
        "",
        f"> 实体 ID：`MelvorBase:Mining` | 组件：`Action` | 矿点：{len(recs)}",
        "> **重要机制**：采矿每次挥镐耗时 `BaseInterval`，但**只有 `BaseProductChance` 的概率敲出矿石**（期望单矿耗时 ≈ `interval / chance`，实际受工具与全局加成提升）。",
        "",
        "| ID | 名称 | 分类 | 等级 | 经验 | 挥镐间隔(s) | 破岩率 | 期望单矿(s) | 产物 | 额外/稀有掉落 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        rid = full_id(r["Id"])
        lvl = db.req_level(r.get("Requirements"), "Mining") or ""
        iv_s = round((r.get("BaseInterval") or 0) / 1000, 2)
        ch = float(r.get("BaseProductChance") or 1.0)
        exp_s = round(iv_s / ch, 1) if ch > 0 else ""
        prod = db.fmt_item_list([r["Product"]] if r.get("Product") else [])
        rare = db.fmt_item_list(r.get("RandomProductsPerHit"))
        lines.append(f"| `{rid}` | {md_escape(display_name(r))} | {short_id(r.get('Category'))} | {lvl} | {r.get('BaseExperience','')} | {iv_s} | {round(ch*100,1)}% | {exp_s} | {md_escape(prod)} | {md_escape(rare)} |")
    lines.append("")
    return "\n".join(lines)


def generate_woodcutting(db: GameDB) -> str:
    recs = list(db.objs.get("WoodcuttingRecipe", []))
    recs.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Woodcutting") or r.get("Level") or 999, display_name(r)))
    lines = [
        "# 伐木（Woodcutting）",
        "",
        f"> 实体 ID：`MelvorBase:Woodcutting` | 组件：`Action` | 树木：{len(recs)}",
        "> 树木拥有 `BaseMaxHealth`（需挥斧次数）；每次挥斧耗时 `BaseInterval`。",
        "",
        "| ID | 名称 | 分类 | 等级 | 经验 | 挥斧(s) | 血量 | 产物 | 每次挥斧/砍倒掉落 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        rid = full_id(r["Id"])
        lvl = db.req_level(r.get("Requirements"), "Woodcutting") or r.get("Level") or ""
        iv_s = round((r.get("BaseInterval") or 0) / 1000, 2)
        hp = r.get("BaseMaxHealth", "")
        prod = db.fmt_item_list([r["Product"]] if r.get("Product") else [])
        rares = db.fmt_item_list((r.get("RandomProductsPerHit") or []) + (r.get("RandomProductsPerCut") or []))
        lines.append(f"| `{rid}` | {md_escape(display_name(r))} | {short_id(r.get('Category'))} | {lvl} | {r.get('BaseExperience','')} | {iv_s} | {hp} | {md_escape(prod)} | {md_escape(rares)} |")
    lines.append("")
    return "\n".join(lines)


def generate_fishing(db: GameDB) -> str:
    recs = list(db.objs.get("FishingRecipe", []))
    recs.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Fishing") or 999, display_name(r)))
    lines = [
        "# 钓鱼（Fishing）",
        "",
        f"> 实体 ID：`MelvorBase:Fishing` | 组件：`Action` | 钓点：{len(recs)}",
        "",
        "| ID | 名称 | 区域 | 等级 | 经验 | 间隔(s) | 鱼率 | 鱼获池 | 特殊掉落 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        rid = full_id(r["Id"])
        lvl = db.req_level(r.get("Requirements"), "Fishing") or ""
        mn = round((r.get("BaseMinInterval") or 0) / 1000, 1)
        mx = round((r.get("BaseMaxInterval") or 0) / 1000, 1)
        fc = round(float(r.get("FishChance") or 0) * 100)
        fish = ", ".join(f"{db.item_name(p.get('Item'))}(w={p.get('Weight',1)})" for p in (r.get("RandomProducts") or []))
        spec = db.fmt_item_list(r.get("SpecialProducts"))
        lines.append(f"| `{rid}` | {md_escape(display_name(r))} | {short_id(r.get('Location'))} | {lvl} | {r.get('BaseExperience','')} | {mn}-{mx} | {fc}% | {md_escape(fish)} | {md_escape(spec)} |")
    lines.append("")
    return "\n".join(lines)


def generate_hunting(db: GameDB) -> str:
    recs = list(db.objs.get("HuntingAnimal", []))
    recs.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Hunting") or 999, display_name(r)))
    locs = db.objs.get("HuntingLocation", [])
    species = db.objs.get("HuntingAnimalSpecies", [])
    traps = []
    for it in db.objs.get("Item", []):
        cap = (it.get("Capabilities") or {}).get("MelvorBase:HuntingTrap")
        if cap:
            traps.append((it, cap))

    lines = [
        "# 狩猎（Hunting）",
        "",
        f"> 实体 ID：`MelvorBase:Hunting` | 组件：`Action` | 猎物：{len(recs)} | 狩猎地：{len(locs)} | 陷阱：{len(traps)} | 物种变体：{len(species)}",
        "> 操控提示：选择/切换陷阱请用 `hunting_select_trap`（或在 `start_action` 中传 `trap` / `trapless` / `use_bait` / `auto_swap`）；查询可用陷阱与当前选择请用 `list_available_actions('Hunting')`。",
        "",
        "## 狩猎区域（Hunting Locations）",
        "",
        "| ID | 名称 | 勘察间隔(s) | 勘察经验 | 洞察率 | 需求 |",
        "|---|---|---|---|---|---|",
    ]
    for loc in locs:
        iv = round((loc.get("BaseSurveyInterval") or 0) / 1000, 1)
        ic = round(float(loc.get("BaseInsightsChance") or 0) * 100, 1)
        lines.append(f"| `{full_id(loc['Id'])}` | {md_escape(display_name(loc))} | {iv} | {loc.get('BaseSurveyingExperience','')} | {ic:g}% | {md_escape(db.fmt_reqs(loc.get('Requirements')))} |")
    lines.append("")

    lines.append("## 猎物（Hunting Animals）")
    lines.append("")
    lines.append("| ID | 名称 | 区域 | 等级 | 经验 | 工具 / 陷阱 / 诱饵 | 追踪/捕陷阱率 | 无陷阱 | 产物 |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for r in recs:
        rid = full_id(r["Id"])
        lvl = db.req_level(r.get("Requirements"), "Hunting") or ""
        gear = f"{short_id(r.get('Tool'))} / {short_id(r.get('TrapType'))} / {db.item_name(r.get('PreferredBait'))}"
        ch = f"{round(float(r.get('BaseTrackSuccessChance') or 0)*100)}% / {round(float(r.get('BaseTrapSuccessChance') or 0)*100)}%"
        trapless = "✓" if r.get("EnableTrapless") else ""
        prods = db.fmt_item_list(r.get("Products"))
        lines.append(f"| `{rid}` | {md_escape(display_name(r))} | {short_id(r.get('Location'))} | {lvl} | {r.get('BaseExperience','')} | {md_escape(gear)} | {ch} | {trapless} | {md_escape(prods)} |")
    lines.append("")

    if traps:
        lines.append("## 陷阱（Hunting Traps）")
        lines.append("")
        lines.append("| 陷阱物品 ID | 名称 | 陷阱类型 (TrapType) | 成功加成 | 失败保底加成 |")
        lines.append("|---|---|---|---|---|")
        for it, cap in traps:
            tt = short_id(cap.get("TrapType"))
            tb = db.fmt_bonus_dict({"Component": cap.get("TrapBonuses") or []})
            fb = db.fmt_bonus_dict({"Component": cap.get("FailBonuses") or []})
            lines.append(f"| `{full_id(it['Id'])}` | {md_escape(display_name(it))} | `{tt}` | {md_escape(tb)} | {md_escape(fb)} |")
        lines.append("")

    if species:
        lines.append("## 稀有/特殊物种与收集品（Hunting Species）")
        lines.append("")
        lines.append("| ID | 名称 | 额外掉落 / 收集品 | 需求 |")
        lines.append("|---|---|---|---|")
        for sp in species:
            ex = db.fmt_item_list(sp.get("ExtraProducts"))
            lines.append(f"| `{full_id(sp['Id'])}` | {md_escape(display_name(sp))} | {md_escape(ex)} | {md_escape(db.fmt_reqs(sp.get('Requirements')))} |")
        lines.append("")
    return "\n".join(lines)


def generate_thieving(db: GameDB) -> str:
    recs = list(db.objs.get("ThievingRecipe", []))
    recs.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Thieving") or 999, display_name(r)))
    dists = db.objs.get("ThievingDistraction", [])
    lines = [
        "# 扒窃（Thieving）",
        "",
        f"> 实体 ID：`MelvorBase:Thieving` | 组件：`Action` | 目标：{len(recs)} | 干扰装置：{len(dists)}",
        "> **死亡风险提醒**：扒窃失败会承受 `Damage` 伤害（Max Hit）并进入眩晕！规划时务必对比当前 Max HP 与 Auto-Eat 阈值，必要时开启 `safety.proactive_eat: true`。",
        "",
        "## 扒窃目标（Targets）",
        "",
        "| ID | 名称 | 类型 | 地点 | 等级 | 经验 | 间隔(s) | 阶段 | 警觉/最大伤害 | 金币 | 战利品 |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        rid = full_id(r["Id"])
        lvl = db.req_level(r.get("Requirements"), "Thieving") or ""
        iv_s = round((r.get("BaseInterval") or 0) / 1000, 2)
        cr = r.get("CurrencyReward") or {}
        gp = f"{cr.get('MinQuantity',0)}-{cr.get('MaxQuantity',0)}" if cr else ""
        loot_parts = []
        for tag, lk in (("C", "CommonDropTable"), ("R", "RareDropTable"), ("Fin", "CompletionDropTable")):
            tbl = r.get(lk) or []
            if isinstance(tbl, list) and tbl:
                names = [db.item_name(x.get("Item")) for x in tbl[:4] if isinstance(x, dict)]
                if names:
                    loot_parts.append(f"{tag}:{','.join(names)}" + ("…" if len(tbl) > 4 else ""))
        lines.append(f"| `{rid}` | {md_escape(display_name(r))} | {short_id(r.get('RecipeType'))} | {short_id(r.get('Location') or r.get('Category'))} | {lvl} | {r.get('BaseExperience','')} | {iv_s} | {r.get('Stages','')} | {r.get('Perception','')}/{r.get('Damage','')} | {gp} | {md_escape(' '.join(loot_parts))} |")
    lines.append("")

    if dists:
        lines.append("## 干扰装置（Thieving Distractions）")
        lines.append("")
        lines.append("| ID | 名称 | 加成 | 需求 |")
        lines.append("|---|---|---|---|")
        for dt in dists:
            mods = db.fmt_bonus_dict({"Component": dt.get("Bonuses") or []})
            lines.append(f"| `{full_id(dt['Id'])}` | {md_escape(display_name(dt))} | {md_escape(mods)} | {md_escape(db.fmt_reqs(dt.get('Requirements')))} |")
        lines.append("")
    return "\n".join(lines)


def generate_farming(db: GameDB) -> str:
    recs = list(db.objs.get("FarmingRecipe", []))
    recs.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Farming") or 999, display_name(r)))
    plots = db.objs.get("FarmingPlot", [])
    lines = [
        "# 农务（Farming，被动技能）",
        "",
        f"> 实体 ID：`MelvorBase:Farming` | 作物：{len(recs)} | 地块：{len(plots)} | 磨坊配方：{len(db.objs.get('GrainMillRecipe', []))}",
        "",
        "## 作物",
        "",
        "| ID | 名称 | 分类 | 等级 | 经验 | 生长(min) | 复收 | 种子 | 自动化消耗 | 产物 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        rid = full_id(r["Id"])
        lvl = db.req_level(r.get("Requirements"), "Farming") or ""
        mins = round((r.get("BaseInterval") or 0) / 60000, 1)
        ing = db.fmt_costs(r.get("Ingredients"))
        auto_cost = db.fmt_costs(r.get("AutomationCosts"))
        prod = db.fmt_item_list([r["Product"]] if r.get("Product") else [])
        lines.append(f"| `{rid}` | {md_escape(display_name(r))} | {short_id(r.get('Category'))} | {lvl} | {r.get('BaseExperience','')} | {mins} | {r.get('Regrows',0)} | {md_escape(ing)} | {md_escape(auto_cost)} | {md_escape(prod)} |")
    lines.append("")

    if plots:
        lines.append("## 地块（Farming Plots）")
        lines.append("")
        lines.append("| ID | 名称 | 分类 | 解锁费用 | 解锁需求 |")
        lines.append("|---|---|---|---|---|")
        for pl in plots:
            lines.append(f"| `{full_id(pl['Id'])}` | {md_escape(display_name(pl))} | {short_id(pl.get('Category'))} | {md_escape(db.fmt_costs(pl.get('Costs')))} | {md_escape(db.fmt_reqs(pl.get('Requirements')))} |")
        lines.append("")

    if db.objs.get("GrainMillRecipe"):
        lines.append("## 磨坊（Grain Mill）")
        lines.append("")
        lines.append("| ID | 名称 | 间隔(s) | 经验 | 材料 | 产物 |")
        lines.append("|---|---|---|---|---|---|")
        for g in db.objs["GrainMillRecipe"]:
            iv = round((g.get("BaseInterval") or 300000) / 1000, 1)
            lines.append(f"| `{full_id(g['Id'])}` | {md_escape(display_name(g))} | {iv} | {g.get('BaseExperience','')} | {md_escape(db.fmt_costs(g.get('Ingredients')))} | {md_escape(db.fmt_item_list(g.get('Products') or ([g['Product']] if g.get('Product') else [])))} |")
        lines.append("")
    return "\n".join(lines)


def generate_ranching(db: GameDB) -> str:
    recs = list(db.objs.get("RanchingAnimal", []))
    recs.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Ranching") or 999, display_name(r)))
    lands = db.objs.get("RanchingLand", [])
    encs = db.objs.get("RanchingEnclosure", [])
    upgs = db.objs.get("RanchingEnclosureUpgrade", [])
    lines = [
        "# 畜牧（Ranching，被动技能）",
        "",
        f"> 实体 ID：`MelvorBase:Ranching` | 动物：{len(recs)} | 牧地：{len(lands)} | 围栏：{len(encs)} | 围栏升级：{len(upgs)} | 变体：{len(db.objs.get('RanchingAnimalVariant', []))}",
        "> 操控提示：购买牧地 `ranching_buy_land` → 建造/升级围栏 `ranching_buy_enclosure` / `ranching_upgrade_enclosure` → 购买围栏升级 `ranching_buy_enclosure_upgrade` → 购入动物 `ranching_buy_animal` → 日常照料 `ranching_maintain`。",
        "",
        "## 畜牧动物（Animals）",
        "",
        "| ID | 名称 | 等级 | 经验 | 购入费用 | 饲料 | 产出周期(min) | 产物 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in recs:
        rid = full_id(r["Id"])
        lvl = db.req_level(r.get("Requirements"), "Ranching") or ""
        mins = round((r.get("ProductInterval") or 0) / 60000, 1)
        cost = db.fmt_costs(r.get("PurchaseCosts"))
        eats = db.fmt_item_list(r.get("Eats"))
        prods = db.fmt_item_list(r.get("Products") or ([r["Product"]] if r.get("Product") else []))
        lines.append(f"| `{rid}` | {md_escape(display_name(r))} | {lvl} | {r.get('BaseExperience','')} | {md_escape(cost)} | {md_escape(eats)} | {mins} | {md_escape(prods)} |")
    lines.append("")

    if lands:
        lines.append("## 牧地（Ranching Lands）")
        lines.append("")
        lines.append("| ID | 名称 | 解锁费用 | 需求 |")
        lines.append("|---|---|---|---|")
        for ld in lands:
            lines.append(f"| `{full_id(ld['Id'])}` | {md_escape(display_name(ld))} | {md_escape(db.fmt_costs(ld.get('Costs')))} | {md_escape(db.fmt_reqs(ld.get('Requirements')))} |")
        lines.append("")

    if encs:
        lines.append("## 围栏（Enclosures）")
        lines.append("")
        lines.append("| ID | 名称 | 容量 | 适配动物 | 建造费用 | 需求 |")
        lines.append("|---|---|---|---|---|---|")
        for ec_obj in encs:
            ans = ", ".join(short_id(a) for a in (ec_obj.get("Animals") or []))
            lines.append(f"| `{full_id(ec_obj['Id'])}` | {md_escape(display_name(ec_obj))} | {ec_obj.get('AnimalLimit','')} | {md_escape(ans)} | {md_escape(db.fmt_costs(ec_obj.get('Costs')))} | {md_escape(db.fmt_reqs(ec_obj.get('Requirements')))} |")
        lines.append("")

    if upgs:
        lines.append("## 围栏升级（Enclosure Upgrades）")
        lines.append("")
        lines.append("| ID | 名称 | 费用 | 加成 |")
        lines.append("|---|---|---|---|")
        for up in upgs:
            mods = db.fmt_bonus_dict({"Component": up.get("Bonuses") or []})
            lines.append(f"| `{full_id(up['Id'])}` | {md_escape(display_name(up))} | {md_escape(db.fmt_costs(up.get('Costs')))} | {md_escape(mods)} |")
        lines.append("")
    return "\n".join(lines)


def generate_agility(db: GameDB) -> tuple[str, dict]:
    courses = list(db.objs.get("AgilityCourse", []))
    courses.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Agility") or 999, display_name(r)))
    paths_map = {full_id(p["Id"]): p for p in db.objs.get("AgilityCoursePath", [])}
    obs_map = {full_id(o["Id"]): o for o in db.objs.get("AgilityObstacle", [])}
    techs = db.objs.get("AgilityTechnique", [])

    agility_index: dict[str, dict] = {"techniques": [], "courses": {}}

    lines = [
        "# 灵巧（Agility，含障碍 Max Hit 与捷径）",
        "",
        f"> 实体 ID：`MelvorBase:Agility` | 赛道：{len(courses)} | 路线：{len(paths_map)} | 障碍：{len(obs_map)} | 技巧：{len(techs)}",
        "> **死亡风险警示**：灵巧障碍失败会受到 `1 ~ Damage` 点随机伤害（`Damage` 即该障碍的 **Max Hit**）。若灵巧中 HP 归零死亡，会**随机销毁一件已装备的灵巧工具带物品**（或 10% 堆叠道具）！",
        "> 游戏自带 Auto-Eat 默认仅在 **25% Max HP**（Auto Eat 2 = 30%，Auto Eat 3 = 35%）触发。当赛道 **Max Hit ≥ Auto-Eat 阈值血量** 时，自带 Auto-Eat **无法保证存活**，规划时必须选择更安全赛道或启用调度器 `safety.proactive_eat: true`！",
        "",
        "## 技巧（Techniques）",
        "",
        "| ID | 名称 | 上限 | 难度达标加成（DifficultyMetBonuses） |",
        "|---|---|---|---|",
    ]
    for t in techs:
        tid = full_id(t["Id"])
        bon = db.fmt_bonus_dict({"Component": t.get("DifficultyMetBonuses") or []})
        lines.append(f"| `{tid}` | {md_escape(display_name(t))} | Lv.{t.get('LevelCap', 40)} | {md_escape(bon)} |")
        agility_index["techniques"].append({
            "id": tid,
            "name": display_name_en(t),
            "name_zh": display_name(t),
            "level_cap": int(t.get("LevelCap") or 40),
            "bonuses": bon,
        })
    lines.append("")

    lines.append("## 赛道与路线总览（含障碍 Max Hit）")
    lines.append("")
    lines.append("| 赛道 ID | 名称 | 路线 ID | 地点 | 等级 | 经验/技巧XP | 障碍数(陷阱) | **Max Hit** | 路线总伤害 | 难度范围 | 涉及技巧 | 入场费 / 需求 |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|")

    shortcut_rows: list[str] = []

    for c in courses:
        cid = full_id(c["Id"])
        cname = display_name(c)
        lvl = db.req_level(c.get("Requirements"), "Agility") or 1
        loc = db.name_of_id(c.get("Location"), ("AgilityLocation",))
        reqs = db.fmt_reqs(c.get("Requirements"), "Agility")
        entry_cost = db.fmt_costs(c.get("EntryCost"))
        cost_req = "; ".join(filter(None, [entry_cost, reqs]))

        course_paths = []
        course_max_hit = 0
        for pid in c.get("Paths") or []:
            p = paths_map.get(full_id(pid))
            if not p:
                continue
            obs_list = []
            for oid in p.get("Obstacles") or []:
                o = obs_map.get(full_id(oid))
                if not o:
                    continue
                dmg = int(o.get("Damage") or 0)
                diff = int(o.get("Difficulty") or 0)
                tech = short_id(o.get("Technique"))
                is_trap = bool(o.get("IsTrap"))
                sc_cost = db.fmt_costs(o.get("ShortcutCosts"))
                sc_req = db.fmt_reqs(o.get("ShortcutRequirements"))
                obs_list.append({
                    "id": full_id(o["Id"]),
                    "name": display_name_en(o),
                    "name_zh": display_name(o),
                    "interval_ms": int(o.get("BaseInterval") or 0),
                    "technique": o.get("Technique"),
                    "difficulty": diff,
                    "damage": dmg,
                    "is_trap": is_trap,
                    "has_shortcut": bool(o.get("ShortcutCosts")),
                })
                if o.get("ShortcutCosts"):
                    shortcut_rows.append(
                        f"| `{cid}` | `{full_id(o['Id'])}` | {md_escape(display_name(o))} | {dmg} | {md_escape(sc_cost)} | {md_escape(sc_req)} |"
                    )

            max_hit = max((o["damage"] for o in obs_list), default=0)
            tot_dmg = sum(o["damage"] for o in obs_list)
            course_max_hit = max(course_max_hit, max_hit)
            diffs = [o["difficulty"] for o in obs_list]
            diff_s = f"{min(diffs)}-{max(diffs)}" if diffs else ""
            traps = sum(1 for o in obs_list if o["is_trap"])
            tech_set = sorted({short_id(o["technique"]) for o in obs_list if o["technique"]})
            xp_s = f"{p.get('BaseExperience','')}/{p.get('BaseTechniqueExperience','')}"
            obs_cnt_s = f"{len(obs_list)}" + (f" ({traps}陷阱)" if traps else "")

            lines.append(
                f"| `{cid}` | {md_escape(cname)} | `{short_id(p['Id'])}` | {loc} | {lvl} | {xp_s} | {obs_cnt_s} | **{max_hit}** | {tot_dmg} | {diff_s} | {md_escape(', '.join(tech_set))} | {md_escape(cost_req)} |"
            )
            course_paths.append({
                "id": full_id(p["Id"]),
                "name": display_name_en(p),
                "name_zh": display_name(p),
                "base_xp": p.get("BaseExperience") or 0,
                "base_tech_xp": p.get("BaseTechniqueExperience") or 0,
                "max_damage": max_hit,
                "total_damage": tot_dmg,
                "trap_count": traps,
                "min_difficulty": min(diffs) if diffs else 0,
                "max_difficulty": max(diffs) if diffs else 0,
                "techniques": tech_set,
                "obstacles": obs_list,
            })

        agility_index["courses"][cid] = {
            "id": cid,
            "name": display_name_en(c),
            "name_zh": cname,
            "location": c.get("Location"),
            "level": lvl,
            "max_damage": course_max_hit,
            "entry_cost": entry_cost,
            "requirements": reqs,
            "paths": course_paths,
        }

    lines.append("")
    if shortcut_rows:
        lines.append("## 可建造捷径障碍（Shortcuts）")
        lines.append("")
        lines.append("| 赛道 ID | 障碍 ID | 障碍名称 | 原伤害 | 捷径材料/费用 | 建造需求 |")
        lines.append("|---|---|---|---|---|---|")
        lines.extend(shortcut_rows)
        lines.append("")
    return "\n".join(lines), agility_index


def generate_astrology(db: GameDB) -> tuple[str, dict]:
    cons = list(db.objs.get("AstrologyConstellation", []))
    cons.sort(key=lambda r: (db.req_level(r.get("Requirements"), "Astrology") or 999, display_name(r)))
    nodes_map = {full_id(n["Id"]): n for n in db.objs.get("AstrologyNode", [])}
    item_events = db.objs.get("AstrologyItemEvent", [])
    bonus_events = db.objs.get("AstrologyBonusesEvent", [])

    astro_index: dict[str, dict] = {
        "constellations": {},
        "nodes": {},
    }

    lines = [
        "# 星象学（Astrology，含完整节点 ID、知识花费与加成）",
        "",
        f"> 实体 ID：`MelvorBase:Astrology` | 星座：{len(cons)} | 节点：{len(nodes_map)} | 物品观测事件：{len(item_events)} | 稀有天象：{len(bonus_events)}",
        "> **节点解锁机制（经反编译源码验证）**：",
        "> - 每个星座共有 **16 个次节点（Minor Nodes）** 与 **4 个主节点（Major Nodes）**。",
        "> - 次节点解锁**不消耗知识值**，而是按星座累计知识（`Knowledge`）达到 `MinorNodeUnlockKnowledge[k]` 阈值获得解锁槽位（每解 1 个次节点还额外叠加 `PerMinorNodeBonuses` 如 +2% 知识获取）。",
        "> - 每解锁 **`MinorNodesPerMajorNode`（默认 4）个次节点**，自动获得 **1 个主节点（Major Node）** 解锁名额（免费解锁任意满足等级要求的主节点）。",
        "> - 调度器解锁操作：`op: \"astrology_unlock_node\"`, `params: { \"constellation\": \"MelvorBase:Deedree\", \"node\": \"MelvorBase:DeedreeA1\", \"skip_if_unlocked\": true }`（自动识别主/次节点）。",
        "> - **解锁避坑**：`free_minor_slots > 0` **不等于**可解锁——每个主/次节点均有独立技能等级 `UnlockRequirements`！编排计划前务必通过 `get_astrology()` 核实 `unlockable_minor_nodes` / `unlockable_major_nodes`。",
        "",
        "## 星座总览（Constellations）",
        "",
        "| ID | 名称 | 星象学等级 | 关联技能要求 | 经验 | 间隔(s) | 基础知识 | 次节点知识阈值（第1/2/3/4/8/12/16个） | 每解次节点加成 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]

    detail_sections: list[str] = []

    for c in cons:
        cid = full_id(c["Id"])
        cname = display_name(c)
        lvl = db.req_level(c.get("Requirements"), "Astrology") or 1
        sec = db.fmt_reqs(c.get("SecondaryRequirements"))
        iv = round((c.get("BaseInterval") or 0) / 1000, 2)
        base_k = c.get("BaseKnowledge", 1)
        kn_curve = [int(x) for x in (c.get("MinorNodeUnlockKnowledge") or [])]
        per_major = int(c.get("MinorNodesPerMajorNode") or 4)
        per_minor_bon = db.fmt_bonus_dict(c.get("PerMinorNodeBonuses"))
        sample_idxs = [0, 1, 2, 3, 7, 11, 15]
        curve_s = " / ".join(f"{kn_curve[i]:,}" for i in sample_idxs if i < len(kn_curve))

        lines.append(
            f"| `{cid}` | {md_escape(cname)} | {lvl} | {md_escape(sec)} | {c.get('BaseExperience','')} | {iv} | {base_k} | {curve_s} | {md_escape(per_minor_bon)} |"
        )

        minor_objs = []
        major_objs = []

        sec_lines = [
            f"### `{cid}` — {cname}（Lv.{lvl}，关联：{', '.join(short_id(e) for e in (c.get('Entities') or []))}）",
            "",
            f"- **次节点累计知识阈值（1–16）**：`{', '.join(f'#{i+1}:{v:,}' for i, v in enumerate(kn_curve))}`",
            f"- **主节点解锁规则**：每解锁 **{per_major}** 个次节点可免费解锁 1 个主节点（共 {len(c.get('MajorNodes') or [])} 个主节点）。",
            "",
            "| 节点 ID | 类型 | 名称 | 解锁需求 | 加成效果 | 说明 |",
            "|---|---|---|---|---|---|",
        ]

        for ntype_label, key, out_list in (("Minor", "MinorNodes", minor_objs), ("Major", "MajorNodes", major_objs)):
            for nid_raw in c.get(key) or []:
                nid = full_id(nid_raw)
                n = nodes_map.get(nid)
                if not n:
                    continue
                n_name = display_name(n)
                n_reqs_raw = n.get("UnlockRequirements") or []
                n_reqs = db.fmt_reqs(n_reqs_raw)
                n_req_levels = []
                for rr in n_reqs_raw:
                    if short_id(rr.get("Type")) == "Level":
                        rd = rr.get("Data") or {}
                        ent = (rd.get("Component") or {}).get("Entity")
                        lv = rd.get("Level")
                        if ent and lv is not None:
                            n_req_levels.append({"skill": full_id(ent, db.ns), "level": int(lv)})
                n_bon = db.fmt_bonus_dict(n.get("Bonuses"))
                n_desc = strip_bbcode(n.get("Description"))
                sec_lines.append(
                    f"| `{nid}` | **{ntype_label}** | {md_escape(n_name)} | {md_escape(n_reqs)} | {md_escape(n_bon)} | {md_escape(n_desc)} |"
                )
                node_rec = {
                    "id": nid,
                    "constellation": cid,
                    "constellation_name": display_name_en(c),
                    "constellation_name_zh": cname,
                    "name": display_name_en(n),
                    "name_zh": n_name,
                    "node_type": ntype_label,
                    "major": ntype_label == "Major",
                    "req_levels": n_req_levels,
                    "unlock_requirements": n_reqs,
                    "bonuses": n_bon,
                    "description": n_desc,
                }
                out_list.append(node_rec)
                astro_index["nodes"][nid] = node_rec

        sec_lines.append("")
        detail_sections.append("\n".join(sec_lines))

        astro_index["constellations"][cid] = {
            "id": cid,
            "name": display_name_en(c),
            "name_zh": cname,
            "level": lvl,
            "secondary_requirements": sec,
            "entities": c.get("Entities") or [],
            "base_xp": c.get("BaseExperience") or 0,
            "base_interval_ms": c.get("BaseInterval") or 3000,
            "base_knowledge": base_k,
            "minor_node_unlock_knowledge": kn_curve,
            "minor_nodes_per_major_node": per_major,
            "per_minor_node_bonuses": per_minor_bon,
            "minor_nodes": minor_objs,
            "major_nodes": major_objs,
        }

    lines.append("")
    if item_events or bonus_events:
        lines.append("## 星象学特殊事件与稀有天象（Astrology Events）")
        lines.append("")
        lines.append("| ID | 名称 | 类型 | 基础概率 | 奖励 / 加成 | 需求 |")
        lines.append("|---|---|---|---|---|---|")
        for ev in item_events:
            rew = f"{ev.get('BaseQuantity',0)} (+{ev.get('LevelScalingQuantity',0)}/lv)× {db.item_name(ev.get('Item'))}"
            lines.append(f"| `{full_id(ev['Id'])}` | {md_escape(display_name(ev))} | ItemEvent | {round(float(ev.get('Chance') or 0)*100, 4):g}% | {md_escape(rew)} | {md_escape(db.fmt_reqs(ev.get('Requirements')))} |")
        for ev in bonus_events:
            bon = db.fmt_bonus_dict(ev.get("Bonuses"))
            lines.append(f"| `{full_id(ev['Id'])}` | {md_escape(display_name(ev))} | RareEvent | {round(float(ev.get('Chance') or 0)*100, 4):g}% | {md_escape(bon)} | {md_escape(db.fmt_reqs(ev.get('Requirements')))} |")
        lines.append("")

    lines.append("## 各星座节点明细（全部 12 星座 × 20 节点）")
    lines.append("")
    lines.extend(detail_sections)
    return "\n".join(lines), astro_index


def generate_combat(db: GameDB) -> str:
    areas = db.objs.get("CombatArea", [])
    dungeons = db.objs.get("Dungeon", [])
    enemies = db.objs.get("Enemy", [])
    spells = db.objs.get("MagicSpell", [])
    imbuements = db.objs.get("Imbuement", [])
    prayers = db.objs.get("Prayer", [])
    slayers = db.objs.get("SlayerMaster", [])
    passives = db.objs.get("CombatPassive", [])
    triangles = db.objs.get("CombatTriangleBonus", [])
    elem_bonuses = db.objs.get("ElementalBonus", [])

    lines = [
        "# 战斗 / 魔法 / 祝祭 / 屠杀者（战斗体系）",
        "",
        f"> 实体 ID：`MelvorBase:Combat` | 区域：{len(areas)} | 地下城：{len(dungeons)} | 敌人：{len(enemies)} | 法术：{len(spells)} | 附魔：{len(imbuements)} | 祝祭：{len(prayers)} | 被动：{len(passives)} | 屠杀者大师：{len(slayers)}",
        "",
        "## 战斗三角与元素克制（Combat Triangle & Elemental Bonuses）",
        "",
        "| 关系 | 类型 | 加成 |",
        "|---|---|---|",
    ]
    for tb in triangles:
        lines.append(f"| {md_escape(display_name(tb))} | Triangle | {md_escape(db.fmt_bonus_dict(tb.get('Bonuses')))} |")
    for eb in elem_bonuses:
        lines.append(f"| {md_escape(display_name(eb))} | Element | {md_escape(db.fmt_bonus_dict(eb.get('Bonuses')))} |")
    lines.append("")

    lines.append("## 战斗区域（Combat Areas）")
    lines.append("")
    lines.append("| ID | 名称 | 分类 | 难度 | 黑暗度 | 敌人列表 | 解锁要求 |")
    lines.append("|---|---|---|---|---|---|---|")
    for a in areas:
        en_names = ", ".join(f"{db.enemy_name(e)} (`{short_id(e)}`)" for e in (a.get("Enemies") or []))
        dark = a.get("Darkness") or 0
        lines.append(f"| `{full_id(a['Id'])}` | {md_escape(display_name(a))} | {short_id(a.get('Category'))} | {short_id(a.get('Difficulty'))} | {dark or ''} | {md_escape(en_names)} | {md_escape(db.fmt_reqs(a.get('UnlockRequirements')))} |")
    lines.append("")

    lines.append("## 地下城（Dungeons）")
    lines.append("")
    lines.append("| ID | 名称 | 难度 | 黑暗度 | 解锁要求 | 通关奖励 |")
    lines.append("|---|---|---|---|---|---|")
    for d in dungeons:
        rew = d.get("Rewards") or {}
        fixed = db.fmt_item_list(rew.get("FixedItems"))
        cur = db.fmt_costs({"Currencies": rew.get("FixedCurrencies") or []})
        rew_s = ", ".join(filter(None, [fixed, cur]))
        dark = d.get("Darkness") or 0
        lines.append(f"| `{full_id(d['Id'])}` | {md_escape(display_name(d))} | {short_id(d.get('Difficulty'))} | {dark or ''} | {md_escape(db.fmt_reqs(d.get('UnlockRequirements')))} | {md_escape(rew_s)} |")
    lines.append("")

    lines.append("## 敌人与掉落表（Enemies，按 HP 等级排序）")
    lines.append("")
    lines.append("| ID | 名称 | 元素/架势 | HP/Atk/Str/Def/Rng/Mag | 攻速(s) | 被动 | 必掉 | 概率掉落表 |")
    lines.append("|---|---|---|---|---|---|---|---|")

    def enemy_lvls(e: dict) -> dict[str, int]:
        return {short_id(x.get("Key")): int(x.get("Value", 1)) for x in (e.get("Levels") or [])}

    for e in sorted(enemies, key=lambda x: (enemy_lvls(x).get("Hitpoints", 1), display_name(x))):
        lv = enemy_lvls(e)
        lv_s = f"{lv.get('Hitpoints',1)}/{lv.get('Attack',1)}/{lv.get('Strength',1)}/{lv.get('Defence',1)}/{lv.get('Ranged',1)}/{lv.get('Magic',1)}"
        elem = zh_term(short_id(e.get("Element")))
        stances = "/".join(zh_term(short_id(s.get("Stance"))) for s in (e.get("Stances") or [])[:2])
        el_st = f"{elem} / {stances}" if stances else elem
        pass_s = ", ".join(short_id(p) for p in (e.get("Passives") or []))
        atk_iv = ""
        for st in ((e.get("Stats") or {}).get("Stats") or []):
            if short_id(st.get("Stat")) == "AttackInterval":
                atk_iv = str(round(float(st.get("Value", 0)) / 1000, 2))
        drops = e.get("Drops") or {}
        fixed = db.fmt_item_list(drops.get("FixedItems"))
        tbls = []
        for t in drops.get("ItemTables") or []:
            ch = round(float(t.get("Chance", 0)) * 100, 1)
            its = ", ".join(db.item_name(x.get("Item")) for x in (t.get("Table") or [])[:5])
            if len(t.get("Table") or []) > 5:
                its += "…"
            tbls.append(f"{ch:g}%:[{its}]")
        lines.append(f"| `{full_id(e['Id'])}` | {md_escape(display_name(e))} | {md_escape(el_st)} | {lv_s} | {atk_iv} | {md_escape(pass_s)} | {md_escape(fixed)} | {md_escape('; '.join(tbls))} |")
    lines.append("")

    lines.append("## 法术（Magic Spells）")
    lines.append("")
    lines.append("| ID | 名称 | 法术书 | 元素 | 等级 | 符文消耗 | 效果/属性 |")
    lines.append("|---|---|---|---|---|---|---|")
    for sp in sorted(spells, key=lambda x: (db.req_level(x.get("UnlockRequirements"), "Magic") or 999, display_name(x))):
        lvl = db.req_level(sp.get("UnlockRequirements"), "Magic") or ""
        runes = db.fmt_item_list(sp.get("RuneCosts"))
        st_parts = [f"{short_id(s.get('Stat'))}:{s.get('Value')}" for s in ((sp.get("Stats") or {}).get("Stats") or [])]
        eff_s = "; ".join(filter(None, [", ".join(st_parts), db.fmt_bonus_dict(sp.get("Bonuses"))]))
        lines.append(f"| `{full_id(sp['Id'])}` | {md_escape(display_name(sp))} | {short_id(sp.get('Book'))} | {short_id(sp.get('Element'))} | {lvl} | {md_escape(runes)} | {md_escape(eff_s)} |")
    lines.append("")

    if imbuements:
        lines.append("## 魔法附魔（Imbuements）")
        lines.append("")
        lines.append("| ID | 名称 | 元素 | 等级 | 符文消耗 | 附魔效果 |")
        lines.append("|---|---|---|---|---|---|")
        for imb in sorted(imbuements, key=lambda x: (db.req_level(x.get("UnlockRequirements"), "Magic") or 999, display_name(x))):
            lvl = db.req_level(imb.get("UnlockRequirements"), "Magic") or ""
            runes = db.fmt_item_list(imb.get("RuneCosts"))
            eff = db.fmt_bonus_dict(imb.get("Bonuses"))
            lines.append(f"| `{full_id(imb['Id'])}` | {md_escape(display_name(imb))} | {short_id(imb.get('Element'))} | {lvl} | {md_escape(runes)} | {md_escape(eff)} |")
        lines.append("")

    lines.append("## 祝祭（Prayers）")
    lines.append("")
    lines.append("| ID | 名称 | 槽位 | 消耗 | 需求 | 加成 |")
    lines.append("|---|---|---|---|---|---|")
    for pr in sorted(prayers, key=lambda x: (db.req_level(x.get("UnlockRequirements") or x.get("Requirements"), "Prayer") or 999, display_name(x))):
        pcost = pr.get("Cost") or {}
        pc_s = f"{pcost.get('Quantity',0)} {short_id(pcost.get('Currency'))}" if pcost else ""
        lines.append(f"| `{full_id(pr['Id'])}` | {md_escape(display_name(pr))} | {short_id(pr.get('FitsInSlot'))} | {md_escape(pc_s)} | {md_escape(db.fmt_reqs(pr.get('UnlockRequirements') or pr.get('Requirements')))} | {md_escape(db.fmt_bonus_dict(pr.get('Bonuses')))} |")
    lines.append("")

    if passives:
        lines.append("## 战斗被动（Combat Passives）")
        lines.append("")
        lines.append("| ID | 名称 | 效果 |")
        lines.append("|---|---|---|")
        for pv in passives:
            lines.append(f"| `{full_id(pv['Id'])}` | {md_escape(display_name(pv))} | {md_escape(db.fmt_bonus_dict(pv.get('Modifiers')))} |")
        lines.append("")

    lines.append("## 屠杀者大师（Slayer Masters）")
    lines.append("")
    lines.append("| ID | 名称 | 基础任务数 | 刷新费用 | 区域 | 解锁需求 |")
    lines.append("|---|---|---|---|---|---|")
    for sm in slayers:
        rc = sm.get("RerollCost") or {}
        rc_s = f"{rc.get('Quantity',0)} {db.currency_name(rc.get('Currency'))}" if rc else ""
        ars = ", ".join(short_id(a) for a in (sm.get("Areas") or []))
        lines.append(f"| `{full_id(sm['Id'])}` | {md_escape(display_name(sm))} | {sm.get('BaseTaskLength','')} | {md_escape(rc_s)} | {md_escape(ars)} | {md_escape(db.fmt_reqs(sm.get('UnlockRequirements')))} |")
    lines.append("")
    return "\n".join(lines)


def _extract_shop_purchase_entry(db: GameDB, sp: dict) -> dict:
    sid = full_id(sp["Id"], db.ns)
    nm = display_name_en(sp)
    costs_raw = sp.get("Costs") or {}
    cost_items = [
        {"item": full_id(it["Item"], db.ns), "quantity": int(it.get("Quantity") or 0)}
        for it in (costs_raw.get("Items") or [])
        if it.get("Item")
    ]
    cost_currencies = [
        {"currency": full_id(c["Currency"], db.ns), "quantity": int(c.get("Quantity") or 0)}
        for c in (costs_raw.get("Currencies") or [])
        if c.get("Currency")
    ]
    req_levels: list[dict] = []
    req_purchases: list[dict] = []
    for r in (sp.get("Requirements") or []):
        if not isinstance(r, dict):
            continue
        rt = short_id(r.get("Type"))
        d = r.get("Data") or {}
        if rt == "Level":
            ent = ((d.get("Component") or {}).get("Entity")) or ""
            if ent:
                req_levels.append({"skill": full_id(ent, db.ns), "level": int(d.get("Level") or 1)})
        elif rt == "ShopPurchase":
            req_sp = d.get("ShopPurchase")
            if req_sp:
                req_purchases.append({"purchase": full_id(req_sp, db.ns), "amount": int(d.get("Amount") or 1)})

    prov = sp.get("Provides") or {}
    prov_parts = []
    if prov.get("Items"):
        prov_parts.append(db.fmt_item_list(prov["Items"]))
    bonuses = prov.get("Bonuses") or {}
    for b in (bonuses.get("Component") or [])[:3]:
        st = (b.get("Stat") or {}).get("Name", "")
        val = b.get("Value")
        prov_parts.append(f"{st}:{val}")
    for b in (bonuses.get("Global") or [])[:2]:
        st = (b.get("Stat") or {}).get("Name", "")
        val = b.get("Value")
        prov_parts.append(f"Global.{st}:{val}")

    lim = sp.get("DefaultBuyLimit")
    active = (not db.active_shop_purchase_ids) or (sid in db.active_shop_purchase_ids)
    return {
        "id": sid,
        "name": nm,
        "name_zh": db.zh_of(nm),
        "subcategory": full_id(sp.get("Subcategory"), db.ns) if sp.get("Subcategory") else "Other",
        "active": active,
        "buy_limit": int(lim) if lim is not None else 0,
        "costs": {"items": cost_items, "currencies": cost_currencies},
        "costs_summary": db.fmt_costs(costs_raw),
        "req_levels": req_levels,
        "req_purchases": req_purchases,
        "req_summary": db.fmt_reqs(sp.get("Requirements")),
        "provides_summary": "; ".join(filter(None, prov_parts)),
    }


def generate_shop(db: GameDB) -> tuple[str, dict]:
    subcats = {full_id(s["Id"]): s for s in db.objs.get("ShopSubcategory", [])}
    all_purchases = db.objs.get("ShopPurchase", [])

    purchases_idx: dict[str, dict] = {}
    active_purchases: list[dict] = []
    deprecated_ids: list[str] = []
    for sp in all_purchases:
        sid = full_id(sp["Id"], db.ns)
        entry = _extract_shop_purchase_entry(db, sp)
        purchases_idx[sid] = entry
        if entry["active"]:
            active_purchases.append(sp)
        else:
            deprecated_ids.append(sid)

    groups: dict[str, list[dict]] = defaultdict(list)
    for sp in active_purchases:
        sc = sp.get("Subcategory") or "Other"
        groups[sc].append(sp)

    lines = [
        "# Shop（商店，含完整价格与购买条件）",
        "",
        f"> 实体 ID：`MelvorBase:Shop` | 组件：`Shop` | 当前在售 **{len(active_purchases)}** 件商品（另已剔除 **{len(deprecated_ids)}** 件旧版已下架/隐藏 `ShopPurchase` 定义，如旧版一体式 `CopperPickaxe` 等，已被新工具配件 `*Head`/`*Handle`/`*Pole`/`*Binding` 替代）。",
        "",
    ]

    for sc_id in sorted(groups):
        sc_obj = subcats.get(sc_id)
        sc_label = display_name(sc_obj) if sc_obj else short_id(sc_id)
        rows = groups[sc_id]
        rows.sort(key=lambda x: (db.req_level(x.get("Requirements")) or 0, display_name(x)))
        lines.append(f"## {sc_label} (`{short_id(sc_id)}`)")
        lines.append("")
        lines.append("| ID | 名称 | 价格 | 限购 | 获得物品/加成 | 购买条件 |")
        lines.append("|---|---|---|---|---|---|")
        for sp in rows:
            sid = full_id(sp["Id"])
            meta = purchases_idx[sid]
            lim = meta["buy_limit"]
            lim_s = "∞" if lim <= 0 else str(lim)
            lines.append(
                f"| `{sid}` | {md_escape(meta['name'])} | {md_escape(meta['costs_summary'])} | {lim_s} | {md_escape(meta['provides_summary'])} | {md_escape(meta['req_summary'])} |"
            )
        lines.append("")

    shop_idx = {
        "active_count": len(active_purchases),
        "total_definitions": len(all_purchases),
        "deprecated_ids": sorted(deprecated_ids),
        "purchases": purchases_idx,
    }
    return "\n".join(lines), shop_idx


def generate_upgrades_and_misc(db: GameDB) -> str:
    ups = db.objs.get("ItemUpgrade", [])
    pets = db.objs.get("Pet", [])
    sets = db.objs.get("EquipmentSetBonus", [])
    hjb = db.objs.get("HuntingJournalBonus", [])
    thb = db.objs.get("ThievingHeistBonus", [])
    lines = [
        "# 物品升级 / 装备套装 / 宠物 / 图鉴与劫案加成总览",
        "",
        f"> 物品升级：{len(ups)} | 装备套装：{len(sets)} | 宠物：{len(pets)} | 狩猎图鉴加成：{len(hjb)} | 扒窃劫案加成：{len(thb)} | 工具带槽位：{len(db.objs.get('ToolbeltSlot', []))} | Mastery Guild 加成：{len(db.objs.get('MasteryGuildBonus', []))}",
        "",
        "## 装备套装加成（Equipment Set Bonuses）",
        "",
        "| ID | 套装名 | 组成件 | 套装效果 |",
        "|---|---|---|---|",
    ]
    for sb in sorted(sets, key=lambda x: display_name(x)):
        items_s = ", ".join(db.item_name(it) for it in (sb.get("Items") or []))
        b_parts = []
        for b in sb.get("Bonuses") or []:
            cnt = b.get("ItemCount", 0)
            mods = db.fmt_bonus_dict(b.get("Modifiers"))
            if mods:
                b_parts.append(f"({cnt}件) {mods}")
        lines.append(f"| `{full_id(sb['Id'])}` | {md_escape(display_name(sb))} | {md_escape(items_s)} | {md_escape('; '.join(b_parts))} |")
    lines.append("")

    lines.append("## 物品升级（Item Upgrades）")
    lines.append("")
    lines.append("| ID | 成品 | 消耗材料/费用 | 需求 |")
    lines.append("|---|---|---|---|")
    for u in sorted(ups, key=lambda x: display_name(db.items.get(x.get("UpgradedItem") or "")) or x["Id"]):
        uid = full_id(u["Id"])
        out_item = db.item_name(u.get("UpgradedItem"))
        qty = u.get("QuantityPerUpgrade", 1)
        out_s = f"{qty}× {out_item}" if qty != 1 else out_item
        lines.append(f"| `{uid}` | {md_escape(out_s)} | {md_escape(db.fmt_costs(u.get('Costs')))} | {md_escape(db.fmt_reqs(u.get('Requirements')))} |")
    lines.append("")

    lines.append("## 宠物（Pets）")
    lines.append("")
    lines.append("| ID | 名称 | 说明 |")
    lines.append("|---|---|---|")
    for p in pets:
        lines.append(f"| `{full_id(p['Id'])}` | {md_escape(display_name(p))} | {md_escape(strip_bbcode(p.get('Description')))} |")
    lines.append("")

    if hjb:
        lines.append("## 狩猎图鉴等级加成（Hunting Journal Bonuses）")
        lines.append("")
        lines.append("| ID | 名称 | 加成 |")
        lines.append("|---|---|---|")
        for b in hjb:
            mods = db.fmt_bonus_dict(b.get("Modifiers") or (b.get("Rewards") or {}).get("Bonuses"))
            lines.append(f"| `{full_id(b['Id'])}` | {md_escape(display_name(b))} | {md_escape(mods or strip_bbcode(b.get('CustomDescription')))} |")
        lines.append("")

    if thb:
        lines.append("## 扒窃劫案加成（Thieving Heist Bonuses）")
        lines.append("")
        lines.append("| ID | 名称 | 需求 | 加成 |")
        lines.append("|---|---|---|")
        for b in thb:
            mods = db.fmt_bonus_dict(b.get("Modifiers") or (b.get("Rewards") or {}).get("Bonuses"))
            lines.append(f"| `{full_id(b['Id'])}` | {md_escape(display_name(b))} | {md_escape(db.fmt_reqs(b.get('Requirements')))} | {md_escape(mods or strip_bbcode(b.get('CustomDescription')))} |")
        lines.append("")

    tb_slots_map = {full_id(s["Id"]): s for s in db.objs.get("ToolbeltSlot", [])}
    if tb_slots_map:
        lines.append("## 工具带槽位（Toolbelt Slots，按技能实体分组）")
        lines.append("")
        lines.append("> `equip_tool` / `unequip_tool` 可显式传入以下精确 `slot` ID（如 `MelvorBase:FishingHelmet`）。")
        lines.append("")
        lines.append("| 技能实体 | 槽位 ID | 名称 | 适配类型 (FitsType) | 解锁需求 |")
        lines.append("|---|---|---|---|---|")
        for eid in sorted(db.ec.keys()):
            refs = db.ec[eid].get("ToolbeltSlots") or []
            for ref in refs:
                sid = full_id(ref["Id"] if isinstance(ref, dict) else ref)
                sobj = tb_slots_map.get(sid)
                if not sobj:
                    continue
                lines.append(
                    f"| `{eid}` | `{sid}` | {md_escape(display_name(sobj))} | `{short_id(sobj.get('FitsType'))}` | {md_escape(db.fmt_reqs(sobj.get('UnlockRequirements')))} |"
                )
        lines.append("")
    return "\n".join(lines)


def generate_mastery_guild(db: GameDB) -> tuple[str, dict]:
    """Generate mastery.md and structured data/mastery_index.json across all 25 skills."""
    cats = {full_id(c["Id"]): c for c in db.objs.get("MasteryGuildCategory", [])}
    ranks_map = {full_id(r["Id"]): r for r in db.objs.get("MasteryGuildRank", [])}
    bonuses_map = {full_id(b["Id"]): b for b in db.objs.get("MasteryGuildBonus", [])}
    tasks_map = {full_id(t["Id"]): t for t in db.objs.get("MasteryGuildTask", [])}

    cat_order = [
        "MelvorBase:Novice",
        "MelvorBase:Easy",
        "MelvorBase:Adept",
        "MelvorBase:Intermediate",
        "MelvorBase:Hard",
        "MelvorBase:Expert",
    ]
    cat_rank = {c: i for i, c in enumerate(cat_order)}

    index_out: dict[str, dict] = {
        "categories": {
            cid: {
                "name": display_name_en(c),
                "name_zh": display_name(c),
                "points": int(c.get("BasePoints") or 0),
                "order": cat_rank.get(cid, 99),
            }
            for cid, c in cats.items()
        },
        "skills": {},
    }

    lines = [
        "# Melvor Idle 2 技能专精公会（Mastery Guild）与专精任务总览",
        "",
        f"> 离线提取自 `MelvorBase.json`：覆盖全部 **25 项技能**、**{len(tasks_map):,} 个专精任务**、**{len(ranks_map)} 个专精段位**与 **{len(bonuses_map)} 项永久段位加成**。",
        "> **核心规划价值**：",
        "> - 难度与点数：`Novice` (1pt) · `Easy` (2pt) · `Adept` (3pt) · `Intermediate` (5pt) · `Hard` (8pt) · `Expert` (12pt)",
        "> - 段位阈值：Rank 1 (0%) → **Rank 2 (5%：几乎所有技能永久 +10% XP!)** → **Rank 3 (10%：核心效率质变，如采矿+5%双倍/烹饪+30熟练度/伐木+10%双倍伤害)** → **Rank 4 (20%：关键解锁)** → **Rank 5 (40%：额外工具带槽位 + 10% XP)** → Rank 6 (65%) → Rank 7 (100%)",
        "> - **黄金法则**：在安排某技能长期挂机冲级前，先花 5–15 分钟顺手清掉该技能的 `Novice` / `Easy` 低门槛专精任务，即可白嫖 **Rank 2 (+10% XP)** 甚至 **Rank 3 效率加成**！",
        "",
        "## 25 技能段位加成速查表",
        "",
        "| 技能 | 任务数 | 总点数 | Rank 2 (5%) | Rank 3 (10%) | Rank 4 (20%) | Rank 5 (40%) |",
        "|---|---|---|---|---|---|---|",
    ]

    skill_sections: list[str] = []

    for eid in sorted(db.ec.keys()):
        cfg = db.ec[eid]
        if "MasteryGuildTasks" not in cfg:
            continue
        sname = short_id(eid)
        sname_zh = _ZH_MAP.get(sname, sname)
        rank_objs = []
        for ref in cfg.get("MasteryGuildRanks") or []:
            rid = ref["Id"] if isinstance(ref, dict) else ref
            r = ranks_map.get(full_id(rid))
            if r:
                rank_objs.append({
                    "id": full_id(r["Id"]),
                    "name": display_name_en(r),
                    "name_zh": display_name(r),
                    "pct": float(r.get("PointPercentRequired") or 0.0),
                })
        rank_objs.sort(key=lambda x: x["pct"])

        bonus_objs = []
        for ref in cfg.get("MasteryGuildBonuses") or []:
            bid = ref["Id"] if isinstance(ref, dict) else ref
            b = bonuses_map.get(full_id(bid))
            if not b:
                continue
            rew = b.get("Rewards") or {}
            mod_s = db.fmt_bonus_dict(rew.get("Bonuses"))
            cust = strip_bbcode(b.get("CustomDescription"))
            desc = "; ".join(filter(None, [mod_s, cust])) or "—"
            req_rank = ""
            for req in b.get("Requirements") or []:
                if short_id(req.get("Type")) == "MasteryGuildRank":
                    req_rank = full_id((req.get("Data") or {}).get("Rank"))
            bonus_objs.append({
                "id": full_id(b["Id"]),
                "name": display_name_en(b),
                "name_zh": display_name(b),
                "rank_id": req_rank,
                "effect": desc,
            })

        task_objs = []
        total_pts = 0
        for ref in cfg.get("MasteryGuildTasks") or []:
            tid = full_id(ref["Id"] if isinstance(ref, dict) else ref)
            t = tasks_map.get(tid)
            if not t:
                continue
            cat_id = full_id(t.get("Category"))
            pts = int((cats.get(cat_id) or {}).get("BasePoints") or 0)
            total_pts += pts
            goal = t.get("Goal")
            cond = t.get("ConditionGoal")
            trig = t.get("TriggerGoal")
            desc_parts = []
            max_prog = 0
            goal_type = ""
            goal_id = ""
            target_id = ""
            target_desc = ""
            conditions_list: list[dict] = []
            extra_fields: dict = {}
            cond_meta: dict | None = None

            if goal:
                desc_parts.append(db.fmt_goal(goal))
                goal_type = short_id(goal.get("Type"))
                gd = goal.get("Data") or {}
                goal_id = str(gd.get("Id") or "")
                max_prog = gd.get("MaxProgress") or 0
                conditions_list, cond_texts, cond_flat = db.parse_goal_conditions(gd.get("Conditions"))
                extra_fields.update(cond_flat)
                if gd.get("PlayerCombatStyle") and "combat_style" not in extra_fields:
                    extra_fields["combat_style"] = short_id(gd.get("PlayerCombatStyle"))
                if gd.get("PlayerStance") and "stance" not in extra_fields:
                    extra_fields["stance"] = short_id(gd.get("PlayerStance"))
                if gd.get("Subcategory"):
                    extra_fields["subcategory"] = gd["Subcategory"]
                if gd.get("Category"):
                    extra_fields["category"] = gd["Category"]
                if gd.get("Location"):
                    extra_fields["location"] = gd["Location"]

                target_id = (
                    gd.get("Recipe")
                    or gd.get("Enemy")
                    or gd.get("Item")
                    or gd.get("Subcategory")
                    or gd.get("Category")
                    or gd.get("GoalCategory")
                    or gd.get("PotionGroup")
                    or gd.get("Species")
                    or gd.get("Animal")
                    or gd.get("Location")
                    or gd.get("Course")
                    or gd.get("Dungeon")
                    or gd.get("CombatEffect")
                    or gd.get("Effect")
                    or gd.get("Currency")
                    or ""
                )
                if target_id:
                    if gd.get("Enemy"):
                        target_desc = db.enemy_name(target_id)
                    elif gd.get("Item"):
                        target_desc = db.item_name(target_id)
                    elif gd.get("Dungeon"):
                        target_desc = db.name_of_id(target_id, ("Dungeon",))
                    elif gd.get("Course"):
                        target_desc = db.name_of_id(target_id, ("AgilityCourse",))
                    elif gd.get("Constellation"):
                        target_desc = db.name_of_id(target_id, ("AstrologyConstellation",))
                    else:
                        target_desc = db.name_of_id(target_id)
                elif cond_texts:
                    target_desc = "；".join(cond_texts)

            if cond:
                desc_parts.append("条件:" + db.fmt_req(cond))
                ctype = short_id(cond.get("Type"))
                cd = cond.get("Data") or {}
                if not goal_type:
                    goal_type = "Cond:" + ctype
                cond_target = (
                    cd.get("Item")
                    or cd.get("Constellation")
                    or cd.get("Course")
                    or cd.get("Animal")
                    or cd.get("Species")
                    or cd.get("Event")
                    or cd.get("Master")
                    or cd.get("Pet")
                    or cd.get("Technique")
                    or cd.get("Statistic")
                    or ""
                )
                if not target_id and cond_target:
                    target_id = cond_target
                if not target_desc:
                    target_desc = db.fmt_req(cond)
                cond_meta = {
                    "type": ctype,
                    **{k: v for k, v in cd.items() if k not in ("IsOr", "Component")},
                }

            if trig:
                tdesc, t_tid, t_tdesc = db.fmt_trigger_goal(trig)
                desc_parts.append(tdesc)
                if not goal_type:
                    goal_type = "Trig:" + short_id(trig.get("Type"))
                if not target_id and t_tid:
                    target_id = t_tid
                if not target_desc and t_tdesc:
                    target_desc = t_tdesc

            cust = strip_bbcode(t.get("CustomDescription"))
            if cust and cust != "This is a custom description for a custom task":
                desc_parts.append(cust)

            task_rec: dict = {
                "id": tid,
                "category": short_id(cat_id),
                "category_order": cat_rank.get(cat_id, 99),
                "points": pts,
                "goal_type": goal_type,
                "target": target_id,
                "target_description": target_desc or (short_id(target_id) if target_id else ""),
                "max_progress": max_prog,
                "has_goal": goal is not None,
                "has_condition": cond is not None,
                "has_trigger": trig is not None,
                "description": " | ".join(desc_parts) or tid,
            }
            if goal_id:
                task_rec["goal_id"] = goal_id
            if t.get("LinkedTask"):
                task_rec["linked_task"] = full_id(t["LinkedTask"])
            if conditions_list:
                task_rec["conditions"] = conditions_list
            if extra_fields:
                task_rec.update(extra_fields)
            if cond_meta:
                task_rec["condition_meta"] = cond_meta
            task_objs.append(task_rec)

        task_objs.sort(key=lambda x: (x["category_order"], x["max_progress"] if isinstance(x["max_progress"], (int, float)) else 0, x["id"]))

        # Map rank index -> effect
        b_by_rank = {b["rank_id"]: b["effect"] for b in bonus_objs}
        r_eff = []
        for idx in (1, 2, 3, 4):
            if idx < len(rank_objs):
                rid = rank_objs[idx]["id"]
                req_pts = int(round(rank_objs[idx]["pct"] * total_pts))
                eff = b_by_rank.get(rid, "—")
                r_eff.append(f"({req_pts}pt) {eff}")
            else:
                r_eff.append("—")
        lines.append(f"| **{sname_zh}** | {len(task_objs)} | {total_pts} | {md_escape(r_eff[0])} | {md_escape(r_eff[1])} | {md_escape(r_eff[2])} | {md_escape(r_eff[3])} |")

        # Add Novice/Easy quick-win sample for each skill
        quick_tasks = [t for t in task_objs if t["category"] in ("Novice", "Easy")][:10]
        sec = [f"### {sname_zh}（{sname}，共 {len(task_objs)} 任务 / {total_pts} 点，Rank 2 需 {int(round(0.05*total_pts))} 点，Rank 3 需 {int(round(0.10*total_pts))} 点）", ""]
        for qt in quick_tasks:
            sec.append(f"- `[{qt['category']} +{qt['points']}pt]` {qt['description']} (`{short_id(qt['id'])}`)")
        sec.append("")
        skill_sections.append("\n".join(sec))

        index_out["skills"][eid] = {
            "skill": sname,
            "skill_zh": sname_zh,
            "total_tasks": len(task_objs),
            "total_points": total_pts,
            "ranks": [
                {
                    **r,
                    "points_required": int(round(r["pct"] * total_pts)),
                    "bonus": b_by_rank.get(r["id"], ""),
                }
                for r in rank_objs
            ],
            "tasks": task_objs,
        }

    lines.append("")
    lines.append(f"## 各技能速刷专精任务示例（Novice / Easy，完整 {len(tasks_map):,} 项请调用 `get_mastery_tasks`）")
    lines.append("")
    lines.extend(skill_sections)
    return "\n".join(lines), index_out


def generate_interlinks(db: GameDB) -> tuple[str, int]:
    """Cross-skill + Combat + Quest + Shop item producer/consumer graph."""
    producers: dict[str, set[str]] = defaultdict(set)
    consumers: dict[str, set[str]] = defaultdict(set)

    # Gathering & Artisan recipes
    skill_regs = [
        ("Mining", "MiningRecipe"),
        ("Woodcutting", "WoodcuttingRecipe"),
        ("Fishing", "FishingRecipe"),
        ("Hunting", "HuntingAnimal"),
        ("Thieving", "ThievingRecipe"),
        ("Cooking", "CookingRecipe"),
        ("Herblore", "HerbloreRecipe"),
        ("Firemaking", "FiremakingRecipe"),
        ("Farming", "FarmingRecipe"),
        ("Farming(Mill)", "GrainMillRecipe"),
        ("Ranching", "RanchingAnimal"),
    ]
    for sname, rkey in skill_regs:
        for r in db.objs.get(rkey, []):
            for pk in ("Products", "RandomProductsPerHit", "RandomProductsPerCut", "RandomProducts", "SpecialProducts"):
                for p in r.get(pk) or []:
                    if isinstance(p, dict) and p.get("Item"):
                        producers[p["Item"]].add(sname)
            if isinstance(r.get("Product"), dict) and r["Product"].get("Item"):
                producers[r["Product"]["Item"]].add(sname)
            for lk in ("CommonDropTable", "RareDropTable", "CompletionDropTable", "CommonLoot", "RareLoot", "UniqueLoot"):
                for p in r.get(lk) or []:
                    if isinstance(p, dict) and p.get("Item"):
                        producers[p["Item"]].add(sname)
            ing = r.get("Ingredients") or {}
            for it in ing.get("Items") or []:
                if it.get("Item"):
                    consumers[it["Item"]].add(sname)

    # Artisan skills via EntityConfig
    for eid, sname in [
        ("MelvorBase:Smithing", "Smithing"),
        ("MelvorBase:Crafting", "Crafting"),
        ("MelvorBase:Fletching", "Fletching"),
        ("MelvorBase:Runecrafting", "Runecrafting"),
        ("MelvorBase:Beastcrafting", "Beastcrafting"),
    ]:
        reg = db.by_type.get("ArtisanRecipe", {})
        for ref in db.ec.get(eid, {}).get("Recipes", []):
            rid = ref["Id"] if isinstance(ref, dict) else ref
            r = reg.get(rid)
            if not r:
                continue
            for p in r.get("Products") or []:
                if p.get("Item"):
                    producers[p["Item"]].add(sname)
            for it in (r.get("Ingredients") or {}).get("Items") or []:
                if it.get("Item"):
                    consumers[it["Item"]].add(sname)

    # Combat enemy drops
    for e in db.objs.get("Enemy", []):
        drops = e.get("Drops") or {}
        for p in drops.get("FixedItems") or []:
            if p.get("Item"):
                producers[p["Item"]].add("Combat")
        for tbl in drops.get("ItemTables") or []:
            for p in tbl.get("Table") or []:
                if p.get("Item"):
                    producers[p["Item"]].add("Combat")

    # Shop items & costs (active store listings only)
    for sp in db.objs.get("ShopPurchase", []):
        if db.active_shop_purchase_ids and full_id(sp["Id"], db.ns) not in db.active_shop_purchase_ids:
            continue
        for p in (sp.get("Provides") or {}).get("Items") or []:
            if p.get("Item"):
                producers[p["Item"]].add("Shop")
        for it in (sp.get("Costs") or {}).get("Items") or []:
            if it.get("Item"):
                consumers[it["Item"]].add("Shop")

    # Quest hand-ins & rewards
    for q in db.objs.get("Quest", []):
        for s in q.get("Steps") or []:
            for t in s.get("TasksInOrder") or []:
                for it in (t.get("Costs") or {}).get("Items") or []:
                    if it.get("Item"):
                        consumers[it["Item"]].add(f"Quest({q['Id']})")

    # Item Upgrades
    for u in db.objs.get("ItemUpgrade", []):
        if u.get("UpgradedItem"):
            producers[u["UpgradedItem"]].add("ItemUpgrade")
        for it in (u.get("Costs") or {}).get("Items") or []:
            if it.get("Item"):
                consumers[it["Item"]].add("ItemUpgrade")

    edges = []
    all_items = set(producers.keys()) | set(consumers.keys())
    for iid in all_items:
        p = producers.get(iid, set())
        c = consumers.get(iid, set())
        if len(p | c) >= 2 and (p and c):
            edges.append((iid, sorted(p), sorted(c)))
    edges.sort(key=lambda x: db.item_name(x[0]))

    lines = [
        "# 跨技能 / 战斗 / 任务 / 商店物品联动",
        "",
        f"> 由 `MelvorBase.json` 自动推导，共 **{len(edges)}** 个跨系统流转物品。",
        "",
        "| 物品 ID | 名称 | 售价(GP) | 产出方 | 消耗方 |",
        "|---|---|---|---|---|",
    ]
    for iid, p, c in edges:
        p_zh = ", ".join(zh_term(x) for x in p)
        c_zh = ", ".join(zh_term(x) for x in c)
        lines.append(f"| `{iid}` | {md_escape(db.item_name(iid))} | {db.item_sell(iid)} | {md_escape(p_zh)} | {md_escape(c_zh)} |")
    lines.append("")
    return "\n".join(lines), len(edges)


def build_items_index(db: GameDB) -> list[dict]:
    out = []
    for it in db.objs.get("Item", []):
        fid = full_id(it["Id"])
        nm = display_name_en(it)
        caps = it.get("Capabilities") or {}
        cap_names = [short_id(k) for k in caps.keys()]
        rec = {
            "id": fid,
            "name": nm,
            "name_zh": db.zh_of(nm),
            "sells_for": int((it.get("SellsFor") or {}).get("Quantity") or 0),
            "capabilities": cap_names,
        }
        if "MelvorBase:Equipment" in caps:
            eq = caps["MelvorBase:Equipment"]
            rec["equip_type"] = short_id(eq.get("Type"))
            rec["equip_reqs"] = [db.fmt_req(r) for r in (eq.get("Requirements") or [])]
        if "MelvorBase:Food" in caps:
            rec["heal"] = caps["MelvorBase:Food"].get("HealValue") or caps["MelvorBase:Food"].get("HealsFor")
        if "MelvorBase:Toolbelt" in caps:
            rec["toolbelt_slot"] = short_id(caps["MelvorBase:Toolbelt"].get("SlotType") or caps["MelvorBase:Toolbelt"].get("Type"))
        out.append(rec)
    return out


def write_readme(db: GameDB, skill_files: list[str], n_edges: int) -> str:
    meta = {}
    if META_JSON.is_file():
        meta = json.loads(META_JSON.read_text(encoding="utf-8"))
    godot_ver = (meta.get("pck") or {}).get("godot_version", "4.7+")
    extracted_at = meta.get("extracted_at", "offline")
    source = "`Melvor2.pck`" if meta.get("exe_path", "").endswith(".pck") else "`Melvor2.exe` 内嵌 PCK"

    lines = [
        "# Melvor Idle 2 知识库（全离线自动提取）",
        "",
        f"> 数据来源：{source} 中的 `Data/Packages/MelvorBase.json` + `Locale/zh_CN.po`（Godot {godot_ver}，提取时间 `{extracted_at}`）。",
        "> **无需启动游戏**：游戏 EA 版本更新后，只需运行：",
        "> ```bash",
        "> cd Tools/melvor2-mcp/knowledge && python extract_offline.py && python generate.py",
        "> ```",
        "",
        "## 数据覆盖范围",
        "",
        f"- **物品**：{len(db.objs.get('Item', []))} 件（含售价、装备属性、食物回血、工具带、开箱/埋葬属性，索引见 `data/items_index.json`）",
        f"- **任务（Quests）**：{len(db.objs.get('Quest', []))} 个（Act 1/2 主线 + 支线 + 步骤/材料/奖励，见 `quests.md`）",
        f"- **技能专精公会（Mastery Guild）**：25 技能 / {len(db.objs.get('MasteryGuildTask', [])):,} 个专精任务 / {len(db.objs.get('MasteryGuildRank', []))} 段位 / {len(db.objs.get('MasteryGuildBonus', []))} 永久加成（见 `mastery.md` 与 `data/mastery_index.json`）",
        f"- **商店（Shop）**：{len(db.active_shop_purchase_ids) or len(db.objs.get('ShopPurchase', []))} 件在售商品（含**真实价格**、限购、解锁条件与加成，见 `skills/shop.md` 与 `data/shop_index.json`）",
        f"- **战斗（Combat）**：{len(db.objs.get('CombatArea', []))} 区域 / {len(db.objs.get('Dungeon', []))} 地下城 / {len(db.objs.get('Enemy', []))} 敌人与掉落表 / {len(db.objs.get('MagicSpell', []))} 法术 / {len(db.objs.get('Prayer', []))} 祝祭 / {len(db.objs.get('SlayerMaster', []))} 屠杀者大师（见 `skills/combat.md`）",
        f"- **装备套装 / 升级 / 宠物**：{len(db.objs.get('EquipmentSetBonus', []))} 套装 / {len(db.objs.get('ItemUpgrade', []))} 升级 / {len(db.objs.get('Pet', []))} 宠物（见 `skills/upgrades.md`）",
        f"- **跨系统物品联动**：{n_edges} 条（见 `interlinks.md`）",
        "",
        "## 文档导航（MCP `browse_knowledge(topic)`）",
        "",
        "| Topic | 说明 |",
        "|---|---|",
        "| `readme` | 本索引 |",
        "| `quests` | **主线/支线任务全攻略（步骤、提交材料、目标、奖励）** |",
        "| `mastery` | **25 技能专精公会段位加成与速刷专精任务总览** |",
        "| `mechanics` | 核心机制、公式（XP、破岩率、伐木血量、战斗三角/元素、离线、被动技能） |",
        "| `planning` | **多维度规划（主线 + 专精公会 + 套装/工具带 + 被动技能）与批处理队列规范** |",
        "| `interlinks` | 跨技能 / 战斗 / 任务 / 商店物品流转表 |",
    ]
    for sf in sorted(skill_files):
        lines.append(f"| `skills:{sf}` | `{sf}.md` |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    if not BASE_JSON.is_file():
        print(f"ERROR: {BASE_JSON} not found. Run `python extract_offline.py` first.", file=sys.stderr)
        return 1

    print(f"Loading {BASE_JSON} ...")
    data = json.loads(BASE_JSON.read_text(encoding="utf-8"))
    zh_map = parse_po(ZH_PO)
    print(f"Loaded {len(zh_map):,} zh_CN translations.")
    _ZH_MAP.update(zh_map)
    db = GameDB(data, zh_map)

    skills_dir = HERE / "skills"
    skills_dir.mkdir(exist_ok=True)

    # 1. Quests
    quests_md, quests_idx = generate_quests(db)
    (HERE / "quests.md").write_text(quests_md, encoding="utf-8")
    (DATA_DIR / "quests_index.json").write_text(json.dumps(quests_idx, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"quests.md ({len(quests_idx)} quests)")

    # 1b. Mastery Guild (all 25 skills, 3,403 tasks, ranks & bonuses)
    mastery_md, mastery_idx = generate_mastery_guild(db)
    (HERE / "mastery.md").write_text(mastery_md, encoding="utf-8")
    (DATA_DIR / "mastery_index.json").write_text(json.dumps(mastery_idx, ensure_ascii=False), encoding="utf-8")
    print(f"mastery.md ({len(mastery_idx['skills'])} skills, {sum(s['total_tasks'] for s in mastery_idx['skills'].values())} tasks)")

    # 2. Skills (plus structured indices for Agility & Astrology)
    agility_md, agility_idx = generate_agility(db)
    astrology_md, astrology_idx = generate_astrology(db)
    shop_md, shop_idx = generate_shop(db)
    (DATA_DIR / "agility_index.json").write_text(json.dumps(agility_idx, ensure_ascii=False), encoding="utf-8")
    (DATA_DIR / "astrology_index.json").write_text(json.dumps(astrology_idx, ensure_ascii=False), encoding="utf-8")
    (DATA_DIR / "shop_index.json").write_text(json.dumps(shop_idx, ensure_ascii=False), encoding="utf-8")
    print(f"data/agility_index.json ({len(agility_idx['courses'])} courses)")
    print(f"data/astrology_index.json ({len(astrology_idx['constellations'])} constellations, {len(astrology_idx['nodes'])} nodes)")
    print(f"data/shop_index.json ({shop_idx['active_count']} active, {len(shop_idx['deprecated_ids'])} deprecated)")

    generated_skills: dict[str, str] = {
        "mining": generate_mining(db),
        "woodcutting": generate_woodcutting(db),
        "fishing": generate_fishing(db),
        "hunting": generate_hunting(db),
        "thieving": generate_thieving(db),
        "smithing": generate_artisan_skill(db, "MelvorBase:Smithing", "Smithing", "ArtisanRecipe"),
        "crafting": generate_artisan_skill(db, "MelvorBase:Crafting", "Crafting", "ArtisanRecipe"),
        "fletching": generate_artisan_skill(db, "MelvorBase:Fletching", "Fletching", "ArtisanRecipe"),
        "runecrafting": generate_artisan_skill(db, "MelvorBase:Runecrafting", "Runecrafting", "ArtisanRecipe"),
        "beastcrafting": generate_artisan_skill(db, "MelvorBase:Beastcrafting", "Beastcrafting", "ArtisanRecipe"),
        "cooking": generate_artisan_skill(db, "MelvorBase:Cooking", "Cooking", "CookingRecipe"),
        "herblore": generate_artisan_skill(db, "MelvorBase:Herblore", "Herblore", "HerbloreRecipe"),
        "firemaking": generate_artisan_skill(db, "MelvorBase:Firemaking", "Firemaking", "FiremakingRecipe"),
        "farming": generate_farming(db),
        "ranching": generate_ranching(db),
        "agility": agility_md,
        "astrology": astrology_md,
        "combat": generate_combat(db),
        "shop": shop_md,
        "upgrades": generate_upgrades_and_misc(db),
    }

    for name, content in generated_skills.items():
        p = skills_dir / f"{name}.md"
        p.write_text(content, encoding="utf-8")
        print(f"skills/{name}.md ({len(content):,} chars)")

    # 3. Interlinks
    inter_md, n_edges = generate_interlinks(db)
    (HERE / "interlinks.md").write_text(inter_md, encoding="utf-8")
    print(f"interlinks.md ({n_edges} cross-system items)")

    # 4. Items index
    items_idx = build_items_index(db)
    (DATA_DIR / "items_index.json").write_text(json.dumps(items_idx, ensure_ascii=False), encoding="utf-8")
    print(f"data/items_index.json ({len(items_idx)} items)")

    # 5. README
    readme_md = write_readme(db, list(generated_skills.keys()), n_edges)
    (HERE / "README.md").write_text(readme_md, encoding="utf-8")
    print("README.md updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
