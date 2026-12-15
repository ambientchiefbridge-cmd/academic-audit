#!/usr/bin/env python3
"""Build a hierarchical latent-space atlas of academia: Subjects -> Institutions -> Researchers -> Articles.

Maps academic disciplines into continuous 2D semantic space where related subjects border each other,
nests ROR-disambiguated institutions inside their primary subject regions (with cross-disciplinary
barycentric pull), nests disambiguated researchers (ORCID, roster, collision-guarded names/initials,
JATS handling editors) around their institutions, and places verified audits and top entity-linked
open-access queued papers around their researchers and institutions.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
import hashlib
import json
import math
from pathlib import Path
from typing import Any

from citation_exposure import load_or_compute_offline_citation_exposure
from priority_scorer import (
    COMMON_HOMONYM_SURNAMES,
    _clean_key,
    _parse_author_parts,
    score_catalog_works,
)

SCHEMA_VERSION = "academic-audit-network-graph.v2"

# Semantic 2D latent geography across academia (active tracks + open expansion frontiers)
SUBJECT_LATENT_LAYOUT: dict[str, dict[str, Any]] = {
    "clinical-trials": {
        "label": "Clinical Trials & Medicine",
        "short_label": "CLINICAL TRIALS",
        "cx": -0.64,
        "cy": -0.58,
        "rx": 0.20,
        "ry": 0.165,
    },
    "alzheimers-neuro": {
        "label": "Alzheimer's & Neurodegeneration",
        "short_label": "ALZHEIMER'S & NEURO",
        "cx": -0.70,
        "cy": -0.21,
        "rx": 0.19,
        "ry": 0.16,
    },
    "nutrition-epi": {
        "label": "Nutrition & Epidemiology",
        "short_label": "NUTRITION & EPI",
        "cx": -0.14,
        "cy": -0.50,
        "rx": 0.22,
        "ry": 0.21,
    },
    "psych-behavior": {
        "label": "Psychology & Behavioral",
        "short_label": "PSYCHOLOGY",
        "cx": 0.32,
        "cy": -0.44,
        "rx": 0.23,
        "ry": 0.22,
    },
    "preclinical-bio": {
        "label": "Preclinical & Molecular Bio",
        "short_label": "PRECLINICAL BIO",
        "cx": -0.70,
        "cy": 0.17,
        "rx": 0.19,
        "ry": 0.165,
    },
    "ml-compbio": {
        "label": "ML & Computational Biology",
        "short_label": "ML & COMPBIO",
        "cx": -0.24,
        "cy": 0.04,
        "rx": 0.22,
        "ry": 0.20,
    },
    "applied-econ": {
        "label": "Applied Economics & Social",
        "short_label": "APPLIED ECON",
        "cx": 0.26,
        "cy": 0.08,
        "rx": 0.22,
        "ry": 0.20,
    },
    "humanities": {
        "label": "Humanities & Cultural",
        "short_label": "HUMANITIES",
        "cx": 0.74,
        "cy": -0.04,
        "rx": 0.20,
        "ry": 0.21,
    },
    "law-reviews": {
        "label": "Law Reviews & Legal",
        "short_label": "LAW REVIEWS",
        "cx": 0.74,
        "cy": 0.48,
        "rx": 0.20,
        "ry": 0.20,
    },
    "education-policy": {
        "label": "Education & Public Policy",
        "short_label": "EDUCATION & POLICY",
        "cx": 0.74,
        "cy": -0.52,
        "rx": 0.19,
        "ry": 0.18,
    },
}

# Upcoming academic disciplines shown as open expansion frontiers on the full atlas
FRONTIER_SUBJECT_LAYOUT: dict[str, dict[str, Any]] = {
    "chemistry-materials": {
        "label": "Chemistry & Materials",
        "short_label": "CHEMISTRY & MAT.",
        "cx": -0.68,
        "cy": 0.56,
        "rx": 0.19,
        "ry": 0.165,
    },
    "physics-astronomy": {
        "label": "Physics & Astronomy",
        "short_label": "PHYSICS & ASTRO",
        "cx": -0.22,
        "cy": 0.56,
        "rx": 0.20,
        "ry": 0.18,
    },
    "math-engineering": {
        "label": "Mathematics & Engineering",
        "short_label": "MATH & ENG.",
        "cx": 0.26,
        "cy": 0.58,
        "rx": 0.20,
        "ry": 0.18,
    },
}


def _stable_unit_float(seed_text: str, salt: str = "") -> float:
    digest = hashlib.sha256(f"{seed_text}|{salt}".encode("utf-8")).digest()
    val = int.from_bytes(digest[:8], "big")
    return val / float(1 << 64)


def _load_roster_institutions(root: Path) -> dict[str, str]:
    roster_path = root / "catalog" / "law_review_authors.json"
    if not roster_path.is_file():
        return {}
    try:
        data = json.loads(roster_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    out: dict[str, str] = {}
    for row in data.get("authors") or []:
        aid = str(row.get("author_id") or "").strip().lower()
        inst = str(row.get("institution") or "").strip()
        if aid and inst:
            out[aid] = inst
    return out


def _load_track_names(root: Path) -> dict[str, str]:
    tracks_path = root / "catalog" / "tracks.json"
    if not tracks_path.is_file():
        return {}
    try:
        data = json.loads(tracks_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    out: dict[str, str] = {}
    for t in data.get("tracks") or []:
        tid = str(t.get("id") or "").strip()
        name = str(t.get("name") or tid).strip()
        if tid:
            out[tid] = name
    return out


def _extract_author_entries_fast(work: dict[str, Any]) -> list[dict[str, Any]]:
    """Parse author and roster entries without allocating unused team-dyad combinations."""
    author_entries: list[dict[str, Any]] = []
    roster_aid = str(work.get("roster_author_id") or "").strip().lower()
    roster_name = str(work.get("roster_author_name") or "").strip()
    roster_name_lc = roster_name.lower()

    for idx, a in enumerate(work.get("authors") or []):
        if isinstance(a, str):
            a_name = a.strip()
            orcid = ""
        elif isinstance(a, dict):
            a_name = str(a.get("name") or "").strip()
            orcid = str(a.get("orcid") or "").removeprefix("https://orcid.org/").strip()
        else:
            continue
        if not a_name and not orcid:
            continue
        surname, initials, first_given = _parse_author_parts(a_name)
        strong_keys: list[str] = []
        if orcid:
            strong_keys.append(f"orcid:{orcid.lower()}")
        if roster_aid and (idx == 0 or (roster_name_lc and roster_name_lc == a_name.lower())):
            strong_keys.append(f"roster:{roster_aid}")
        if surname and first_given and not (surname in COMMON_HOMONYM_SURNAMES and len(first_given) <= 4):
            strong_keys.append(f"name:{surname}_{first_given}")

        init_key = f"{surname}_{initials}" if (surname and initials) else ""
        author_entries.append(
            {
                "label": a_name or orcid,
                "surname": surname,
                "initials": initials,
                "strong_keys": strong_keys,
                "init_key": init_key,
            }
        )

    if roster_aid and not any(f"roster:{roster_aid}" in e["strong_keys"] for e in author_entries):
        author_entries.append(
            {
                "label": roster_name or roster_aid,
                "surname": "",
                "initials": "",
                "strong_keys": [f"roster:{roster_aid}"],
                "init_key": "",
            }
        )
    return author_entries


def _extract_institution_records(work: dict[str, Any], roster_inst_map: dict[str, str]) -> list[tuple[str, str, str]]:
    """Return list of (ror, clean_name, display_name) tuples for a work or audit record."""
    out: list[tuple[str, str, str]] = []
    seen: set[tuple[str, str]] = set()
    for inst in work.get("institutions") or []:
        if isinstance(inst, str):
            iname = inst.strip()
            ror = ""
        elif isinstance(inst, dict):
            iname = str(inst.get("name") or "").strip()
            ror = str(inst.get("ror") or "").removeprefix("https://ror.org/").strip().lower()
        else:
            continue
        cname = _clean_key(iname)
        if not ror and not cname:
            continue
        pair = (ror, cname)
        if pair not in seen:
            seen.add(pair)
            out.append((ror, cname, iname or ror))

    if not out:
        raid = str(work.get("roster_author_id") or "").strip().lower()
        r_inst = roster_inst_map.get(raid, "")
        if r_inst:
            cname = _clean_key(r_inst)
            if cname:
                out.append(("", cname, r_inst))
    return out


def _extract_editor_records(work: dict[str, Any]) -> list[tuple[str, str, str]]:
    """Return list of (orcid, clean_name, display_name) for JATS handling editors."""
    out: list[tuple[str, str, str]] = []
    seen: set[str] = set()
    for ed in work.get("editors") or []:
        if isinstance(ed, str):
            ename = ed.strip()
            eorcid = ""
        elif isinstance(ed, dict):
            ename = str(ed.get("name") or "").strip()
            eorcid = str(ed.get("orcid") or "").removeprefix("https://orcid.org/").strip().lower()
        else:
            continue
        cname = _clean_key(ename)
        key = f"orcid:{eorcid}" if eorcid else (f"editor:{cname}" if cname else "")
        if key and key not in seen:
            seen.add(key)
            out.append((eorcid, cname, ename or eorcid))
    return out


def _compute_concentration_index(
    kind: str,
    finding_count: int,
    clean_count: int,
    queued_all: int,
    queued_finding_linked: int,
    queued_res_bridged: int,
) -> float:
    """Empirical Bayes discrepancy concentration index (0..100), dampened by clean controls and institution size."""
    k = max(0, int(finding_count))
    c = max(0, int(clean_count))
    q_all = max(0, int(queued_all))
    q_fl = max(0, int(queued_finding_linked))
    q_res = max(0, int(queued_res_bridged))
    if k >= 1:
        eb_rate = (k + 0.35) / (k + c + 1.0)
        finding_term = 0.48 * min(1.0, math.log(1.0 + k) / math.log(4.0)) + 0.24
        if kind == "researcher":
            queue_term = 0.28 * min(1.0, math.log(1.0 + q_res) / math.log(20.0))
        else:
            spec = 1.0 / math.log10(9.0 + max(1, q_all))
            inst_q = (
                0.65 * min(1.0, math.log(1.0 + q_res) / math.log(15.0))
                + 0.35 * spec * min(1.0, math.log(1.0 + q_all) / math.log(40.0))
            )
            queue_term = 0.28 * inst_q
        return round(min(100.0, 100.0 * eb_rate * (finding_term + queue_term)), 1)
    if c == 0 and q_fl >= 2:
        return round(min(26.0, 9.0 + 5.5 * math.log2(1.0 + q_fl)), 1)
    return 0.0


def _pick_display_label(counter: Counter[str], fallback: str) -> str:
    if not counter:
        return fallback
    best = sorted(counter.items(), key=lambda kv: (-kv[1], -len(kv[0]), kv[0]))
    return best[0][0]


def _layout_hierarchical_latent_space(
    nodes: list[dict[str, Any]],
    edges: list[dict[str, Any]],
    regions: list[dict[str, Any]],
    clusters: list[dict[str, Any]],
) -> list[list[Any]]:
    """Compute deterministic 3-tier latent coordinates: Subjects -> Institutions -> Researchers -> Articles.

    Returns a compact background catalog starfield [[x, y, region_idx], ...] across all subject continents.
    """
    if not nodes and not regions:
        return []

    region_by_track = {r["track_id"]: r for r in regions}
    region_idx_by_track = {r["track_id"]: idx for idx, r in enumerate(regions)}
    default_region = regions[0] if regions else {"track_id": "other", "cx": 0.0, "cy": 0.0, "rx": 0.3, "ry": 0.3}

    node_by_id = {n["id"]: n for n in nodes}
    art_insts: dict[str, list[str]] = defaultdict(list)
    art_res: dict[str, list[str]] = defaultdict(list)
    inst_arts: dict[str, list[str]] = defaultdict(list)
    res_arts: dict[str, list[str]] = defaultdict(list)

    for e in edges:
        src, dst, rel = e["source"], e["target"], e["relation"]
        if src not in node_by_id or dst not in node_by_id:
            continue
        if rel == "affiliated_with":
            art_insts[src].append(dst)
            inst_arts[dst].append(src)
        else:
            art_res[src].append(dst)
            res_arts[dst].append(src)

    # Track membership weights for every institution and researcher
    inst_track_weights: dict[str, Counter[str]] = defaultdict(Counter)
    for iid, aids in inst_arts.items():
        for aid in aids:
            an = node_by_id[aid]
            trk = str(an.get("track") or "")
            if trk:
                w = 4 if an.get("status") == "finding" else (3 if an.get("status") == "clean" else 1)
                inst_track_weights[iid][trk] += w

    res_inst_weights: dict[str, Counter[str]] = defaultdict(Counter)
    res_track_weights: dict[str, Counter[str]] = defaultdict(Counter)
    for rid, aids in res_arts.items():
        for aid in aids:
            an = node_by_id[aid]
            trk = str(an.get("track") or "")
            w = 4 if an.get("status") == "finding" else (3 if an.get("status") == "clean" else 1)
            if trk:
                res_track_weights[rid][trk] += w
            for iid in art_insts.get(aid) or []:
                res_inst_weights[rid][iid] += w

    # --- Tier 2: Place Institutions nested inside their Subject regions (with mild cross-subject pull) ---
    inst_nodes = [n for n in nodes if n["kind"] == "institution"]
    insts_by_track: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for n in inst_nodes:
        tw = inst_track_weights.get(n["id"])
        if tw:
            primary_trk = sorted(tw.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        else:
            primary_trk = (n.get("tracks") or [default_region["track_id"]])[0]
        n["primary_track"] = primary_trk
        insts_by_track[primary_trk].append(n)

    pos_x: dict[str, float] = {}
    pos_y: dict[str, float] = {}
    golden_angle = 2.399963229728653

    for trk, members in insts_by_track.items():
        reg = region_by_track.get(trk, default_region)
        cx, cy, rx, ry = float(reg["cx"]), float(reg["cy"]), float(reg["rx"]), float(reg["ry"])
        # Higher discrepancy concentration gravitates toward inner thermal core of the subject
        ranked = sorted(
            members,
            key=lambda n: (
                -float(n.get("concentration_index") or 0.0),
                -int(n.get("finding_count") or 0),
                -int(n.get("mapped_queued_count") or 0),
                n["id"],
            ),
        )
        m_cnt = len(ranked)
        for idx, n in enumerate(ranked):
            nid = n["id"]
            if m_cnt == 1:
                ix, iy = cx, cy
            else:
                frac = math.sqrt((idx + 0.35) / float(m_cnt + 0.35))
                ang = idx * golden_angle + _stable_unit_float(nid, "iang") * 0.42
                # Clean-only institutions stay calmly toward outer contour band
                if int(n.get("finding_count") or 0) == 0 and int(n.get("clean_count") or 0) >= 1:
                    rad_scale = 0.42 + 0.36 * frac
                else:
                    rad_scale = 0.14 + 0.62 * frac
                ix = cx + rx * rad_scale * math.cos(ang)
                iy = cy + ry * rad_scale * math.sin(ang)

            # Mild cross-disciplinary semantic pull (22%) if institution bridges multiple subjects
            tw = inst_track_weights.get(nid)
            if tw and len(tw) >= 2:
                tot_w = float(sum(tw.values()))
                bx = sum(float(region_by_track.get(t, reg)["cx"]) * (w / tot_w) for t, w in tw.items())
                by = sum(float(region_by_track.get(t, reg)["cy"]) * (w / tot_w) for t, w in tw.items())
                ix = ix * 0.78 + bx * 0.22
                iy = iy * 0.78 + by * 0.22

            pos_x[nid] = max(-0.93, min(0.93, ix))
            pos_y[nid] = max(-0.85, min(0.85, iy))

        # Short bounded repulsion inside each subject so institutions sit cleanly apart
        if m_cnt >= 2:
            m_ids = [n["id"] for n in ranked]
            min_sep = max(0.055, min(0.115, (min(rx, ry) * 1.15) / math.sqrt(m_cnt)))
            for _ in range(36):
                for i in range(m_cnt):
                    u = m_ids[i]
                    for j in range(i + 1, m_cnt):
                        v = m_ids[j]
                        dx = pos_x[u] - pos_x[v]
                        dy = pos_y[u] - pos_y[v]
                        d = math.hypot(dx, dy)
                        if d < min_sep:
                            if d < 1e-5:
                                ang = _stable_unit_float(u, v) * 2.0 * math.pi
                                dx, dy, d = math.cos(ang), math.sin(ang), 1.0
                            push = (min_sep - d) * 0.36
                            ux_p = (dx / d) * push
                            uy_p = (dy / d) * push
                            pos_x[u] += ux_p
                            pos_y[u] += uy_p
                            pos_x[v] -= ux_p
                            pos_y[v] -= uy_p
                # Keep institutions softly inside their subject ellipse
                for u in m_ids:
                    ex = (pos_x[u] - cx) / max(0.08, rx * 0.92)
                    ey = (pos_y[u] - cy) / max(0.08, ry * 0.92)
                    er = math.hypot(ex, ey)
                    if er > 1.08:
                        scale = 1.08 / er
                        pos_x[u] = cx + (pos_x[u] - cx) * scale
                        pos_y[u] = cy + (pos_y[u] - cy) * scale

    # --- Tier 3: Place Researchers nested inside their primary Institution(s) ---
    res_nodes = [n for n in nodes if n["kind"] == "researcher"]
    res_by_inst: dict[str, list[dict[str, Any]]] = defaultdict(list)
    orphan_res: list[dict[str, Any]] = []

    for n in res_nodes:
        rid = n["id"]
        iw = res_inst_weights.get(rid)
        tw = res_track_weights.get(rid)
        primary_trk = sorted(tw.items(), key=lambda kv: (-kv[1], kv[0]))[0][0] if tw else (n.get("tracks") or [default_region["track_id"]])[0]
        n["primary_track"] = primary_trk
        if iw:
            # Prefer institution in the same primary subject if tied
            best_inst = sorted(
                iw.items(),
                key=lambda kv: (
                    -kv[1],
                    0 if node_by_id.get(kv[0], {}).get("primary_track") == primary_trk else 1,
                    kv[0],
                ),
            )[0][0]
            n["primary_institution_id"] = best_inst
            n["primary_institution_label"] = str(node_by_id.get(best_inst, {}).get("label") or "")
            res_by_inst[best_inst].append(n)
        else:
            n["primary_institution_id"] = ""
            n["primary_institution_label"] = ""
            orphan_res.append(n)

    # Assign local nested halo radius to each institution based on nested researchers & articles
    for n in inst_nodes:
        nid = n["id"]
        n_nested = len(res_by_inst.get(nid) or []) + len(inst_arts.get(nid) or [])
        n["local_r"] = round(min(0.082, 0.030 + 0.011 * math.sqrt(max(1, n_nested))), 4)

    for iid, r_members in res_by_inst.items():
        ix, iy = pos_x.get(iid, 0.0), pos_y.get(iid, 0.0)
        inst_r = float(node_by_id.get(iid, {}).get("local_r") or 0.045)
        r_sorted = sorted(r_members, key=lambda n: (-float(n.get("concentration_index") or 0.0), n["id"]))
        rcnt = len(r_sorted)
        for idx, rn in enumerate(r_sorted):
            rid = rn["id"]
            iw = res_inst_weights.get(rid) or {}
            ang = (2.0 * math.pi * idx / max(1, rcnt)) + _stable_unit_float(rid, "rang") * 0.55
            orbit = inst_r * (0.52 + 0.38 * ((idx % 2) * 0.65 + 0.35))
            rx_p = ix + orbit * math.cos(ang)
            ry_p = iy + orbit * math.sin(ang)
            # If researcher bridges 2+ institutions, pull 30% toward weighted centroid of co-institutions
            if len(iw) >= 2:
                tot_w = float(sum(iw.values()))
                mx = sum(pos_x.get(oid, ix) * (w / tot_w) for oid, w in iw.items())
                my = sum(pos_y.get(oid, iy) * (w / tot_w) for oid, w in iw.items())
                rx_p = rx_p * 0.70 + mx * 0.30
                ry_p = ry_p * 0.70 + my * 0.30
            pos_x[rid] = max(-0.94, min(0.94, rx_p))
            pos_y[rid] = max(-0.86, min(0.86, ry_p))

    for rn in orphan_res:
        rid = rn["id"]
        reg = region_by_track.get(rn["primary_track"], default_region)
        ang = _stable_unit_float(rid, "oang") * 2.0 * math.pi
        rad_f = 0.25 + 0.45 * _stable_unit_float(rid, "orad")
        pos_x[rid] = max(-0.94, min(0.94, float(reg["cx"]) + float(reg["rx"]) * rad_f * math.cos(ang)))
        pos_y[rid] = max(-0.86, min(0.86, float(reg["cy"]) + float(reg["ry"]) * rad_f * math.sin(ang)))

    # --- Tier 4: Place Articles orbiting closely around their Researchers & Institutions ---
    art_nodes = [n for n in nodes if n["kind"] == "article"]
    for an in art_nodes:
        aid = an["id"]
        trk = str(an.get("track") or default_region["track_id"])
        an["primary_track"] = trk
        reg = region_by_track.get(trk, default_region)
        r_list = [rid for rid in (art_res.get(aid) or []) if rid in pos_x]
        i_list = [iid for iid in (art_insts.get(aid) or []) if iid in pos_x]

        if r_list and i_list:
            ax = 0.62 * (sum(pos_x[r] for r in r_list) / len(r_list)) + 0.38 * (sum(pos_x[i] for i in i_list) / len(i_list))
            ay = 0.62 * (sum(pos_y[r] for r in r_list) / len(r_list)) + 0.38 * (sum(pos_y[i] for i in i_list) / len(i_list))
        elif r_list:
            ax = sum(pos_x[r] for r in r_list) / len(r_list)
            ay = sum(pos_y[r] for r in r_list) / len(r_list)
        elif i_list:
            ax = sum(pos_x[i] for i in i_list) / len(i_list)
            ay = sum(pos_y[i] for i in i_list) / len(i_list)
        else:
            ax, ay = float(reg["cx"]), float(reg["cy"])

        ang = _stable_unit_float(aid, "aang") * 2.0 * math.pi
        jitter = (0.018 if an.get("status") != "queued" else 0.026) * (0.65 + 0.7 * _stable_unit_float(aid, "arad"))
        pos_x[aid] = max(-0.94, min(0.94, ax + jitter * math.cos(ang)))
        pos_y[aid] = max(-0.86, min(0.86, ay + jitter * math.sin(ang)))

    # Short global micro-repulsion pass so no two nearby nodes stack directly on top of each other
    all_ids = [n["id"] for n in nodes]
    n_all = len(all_ids)
    px_arr = [pos_x[nid] for nid in all_ids]
    py_arr = [pos_y[nid] for nid in all_ids]
    is_inst_arr = [node_by_id[nid]["kind"] == "institution" for nid in all_ids]
    for _ in range(18):
        for i in range(n_all):
            ux, uy = px_arr[i], py_arr[i]
            for j in range(i + 1, n_all):
                dx = ux - px_arr[j]
                dy = uy - py_arr[j]
                min_d = 0.036 if (is_inst_arr[i] and is_inst_arr[j]) else 0.022
                if abs(dx) >= min_d or abs(dy) >= min_d:
                    continue
                d2 = dx * dx + dy * dy
                if d2 < min_d * min_d:
                    d = math.sqrt(d2) if d2 > 1e-10 else 1e-5
                    push = (min_d - d) * 0.38
                    fx = (dx / d) * push
                    fy = (dy / d) * push
                    if not is_inst_arr[i]:
                        px_arr[i] = max(-0.94, min(0.94, px_arr[i] + fx))
                        py_arr[i] = max(-0.86, min(0.86, py_arr[i] + fy))
                    if not is_inst_arr[j]:
                        px_arr[j] = max(-0.94, min(0.94, px_arr[j] - fx))
                        py_arr[j] = max(-0.86, min(0.86, py_arr[j] - fy))

    for i, nid in enumerate(all_ids):
        node_by_id[nid]["x"] = round(px_arr[i], 4)
        node_by_id[nid]["y"] = round(py_arr[i], 4)

    # Update cluster centroids
    by_cluster: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for n in nodes:
        by_cluster[str(n.get("cluster_id") or "c0")].append(n)
    for cl in clusters:
        mems = by_cluster.get(cl["cluster_id"]) or []
        if mems:
            cl["center_x"] = round(sum(float(m["x"]) for m in mems) / len(mems), 4)
            cl["center_y"] = round(sum(float(m["y"]) for m in mems) / len(mems), 4)
        else:
            cl["center_x"] = 0.0
            cl["center_y"] = 0.0

    # Generate deterministic background catalog starfield across every subject continent
    bg_points: list[list[Any]] = []
    for r in regions:
        tid = r["track_id"]
        ridx = region_idx_by_track[tid]
        cat_n = int(r.get("catalog_total") or 0)
        is_frontier = r.get("status") == "frontier"
        n_stars = 20 if is_frontier else max(18, min(56, int(14 + 9.5 * math.log10(max(10, cat_n)))))
        cx, cy, rx, ry = float(r["cx"]), float(r["cy"]), float(r["rx"]), float(r["ry"])
        for s_idx in range(n_stars):
            u1 = max(1e-6, _stable_unit_float(tid, f"s1_{s_idx}"))
            u2 = _stable_unit_float(tid, f"s2_{s_idx}")
            rad_f = min(1.04, math.sqrt(-2.0 * math.log(u1)) * 0.38)
            ang = u2 * 2.0 * math.pi
            sx = round(max(-0.96, min(0.96, cx + rx * rad_f * math.cos(ang))), 3)
            sy = round(max(-0.88, min(0.88, cy + ry * rad_f * math.sin(ang))), 3)
            bg_points.append([sx, sy, ridx])
    return bg_points


def extract_network_hub_rows(graph: dict[str, Any]) -> list[dict[str, Any]]:
    """Build sorted CSV/table hub rows from the researcher and institution nodes of a graph."""
    rows: list[dict[str, Any]] = []
    for n in graph.get("nodes") or []:
        if n.get("kind") not in ("institution", "researcher"):
            continue
        rows.append(
            {
                "hub_id": n["id"],
                "kind": n["kind"],
                "label": n["label"],
                "primary_track": str(n.get("primary_track") or ""),
                "primary_institution": str(n.get("primary_institution_label") or ""),
                "identifier": n.get("identifier") or "",
                "external_url": n.get("external_url") or "",
                "roles": ", ".join(n.get("roles") or []),
                "audited_papers": int(n.get("audited_count") or 0),
                "confirmed_finding_papers": int(n.get("finding_count") or 0),
                "clean_reproduced_papers": int(n.get("clean_count") or 0),
                "linked_open_queue_papers": int(n.get("queued_count") or 0),
                "mapped_queue_papers": int(n.get("mapped_queued_count") or 0),
                "concentration_index": float(n.get("concentration_index") or 0.0),
                "connected_finding_ids": "; ".join(n.get("finding_work_ids") or []),
                "top_queued_work_id": str(n.get("top_queued_work_id") or ""),
            }
        )
    rows.sort(
        key=lambda h: (
            -float(h["concentration_index"]),
            -int(h["confirmed_finding_papers"]),
            -int(h["mapped_queue_papers"]),
            -int(h["audited_papers"]),
            str(h["label"]).lower(),
        )
    )
    return rows


def build_network_graph(
    root: Path,
    records: list[dict[str, Any]],
    works: list[dict[str, Any]],
    scored_catalog: list[dict[str, Any]] | None = None,
    max_queued_articles: int = 75,
    max_per_institution: int = 10,
) -> dict[str, Any]:
    """Build the 3-tier hierarchical latent-space atlas payload (Subjects -> Institutions -> Researchers -> Articles)."""
    if scored_catalog is None:
        scored_catalog = score_catalog_works(root, works=works, audits=records, check_local_precheck=False)

    roster_inst_map = _load_roster_institutions(root)
    track_names = _load_track_names(root)
    work_by_id: dict[str, dict[str, Any]] = {str(w.get("id") or ""): w for w in works if w.get("id")}
    score_by_id: dict[str, dict[str, Any]] = {str(s.get("work_id") or ""): s for s in scored_catalog if s.get("work_id")}
    audit_by_id: dict[str, dict[str, Any]] = {str(r.get("work_id") or ""): r for r in records if r.get("work_id")}

    def _merged_record_for_entities(rec: dict[str, Any]) -> dict[str, Any]:
        wid = str(rec.get("work_id") or "")
        cat = work_by_id.get(wid) or {}
        merged = dict(cat)
        merged.update({k: v for k, v in rec.items() if v not in (None, "", [])})
        if not merged.get("authors") and cat.get("authors"):
            merged["authors"] = cat["authors"]
        if not merged.get("institutions") and cat.get("institutions"):
            merged["institutions"] = cat["institutions"]
        if not merged.get("editors") and cat.get("editors"):
            merged["editors"] = cat["editors"]
        if not merged.get("roster_author_id") and cat.get("roster_author_id"):
            merged["roster_author_id"] = cat["roster_author_id"]
        if not merged.get("roster_author_name") and cat.get("roster_author_name"):
            merged["roster_author_name"] = cat["roster_author_name"]
        return merged

    audit_merged = [_merged_record_for_entities(r) for r in records]
    done_ids = set(audit_by_id.keys())

    # --- Pass 1: Fast extraction & collision-guard statistics ---
    init_freq: dict[str, int] = defaultdict(int)
    name_key_freq: dict[str, int] = defaultdict(int)
    name_to_anchors: dict[str, set[str]] = defaultdict(set)
    inst_cname_to_rors: dict[str, set[str]] = defaultdict(set)
    catalog_by_track: Counter[str] = Counter()

    audit_authors_raw: list[list[dict[str, Any]]] = []
    audit_insts_raw: list[list[tuple[str, str, str]]] = []
    audit_eds_raw: list[list[tuple[str, str, str]]] = []

    open_ft_works: list[dict[str, Any]] = []
    open_authors_raw: list[list[dict[str, Any]]] = []
    open_insts_raw: list[list[tuple[str, str, str]]] = []
    open_eds_raw: list[list[tuple[str, str, str]]] = []

    def _scan_item(item: dict[str, Any]) -> tuple[list[dict[str, Any]], list[tuple[str, str, str]], list[tuple[str, str, str]]]:
        auths = _extract_author_entries_fast(item)
        insts = _extract_institution_records(item, roster_inst_map)
        eds = _extract_editor_records(item)

        seen_init: set[str] = set()
        seen_name: set[str] = set()
        for ae in auths:
            ik = ae["init_key"]
            if ik and ik not in seen_init:
                seen_init.add(ik)
                init_freq[ik] += 1
            anchors = [k for k in ae["strong_keys"] if k.startswith("orcid:") or k.startswith("roster:")]
            for nk in ae["strong_keys"]:
                if nk.startswith("name:"):
                    if nk not in seen_name:
                        seen_name.add(nk)
                        name_key_freq[nk] += 1
                    for anc in anchors:
                        name_to_anchors[nk].add(anc)

        for ror, cname, _ in insts:
            if ror and cname:
                inst_cname_to_rors[cname].add(ror)
        return auths, insts, eds

    for am in audit_merged:
        a_raw, i_raw, e_raw = _scan_item(am)
        audit_authors_raw.append(a_raw)
        audit_insts_raw.append(i_raw)
        audit_eds_raw.append(e_raw)

    for w in works:
        trk_w = str(w.get("track") or "").strip()
        if trk_w:
            catalog_by_track[trk_w] += 1
        wid = str(w.get("id") or "")
        if not wid or wid in done_ids:
            continue
        if not (w.get("pmcid") or w.get("oa_pdf_url")):
            continue
        a_raw, i_raw, e_raw = _scan_item(w)
        open_ft_works.append(w)
        open_authors_raw.append(a_raw)
        open_insts_raw.append(i_raw)
        open_eds_raw.append(e_raw)

    init_to_canonical: dict[str, set[str]] = defaultdict(set)

    def _resolve_author_stage1(ae: dict[str, Any]) -> str:
        strong = ae["strong_keys"]
        if not strong:
            return ""
        anchors = [k for k in strong if k.startswith("orcid:") or k.startswith("roster:")]
        if anchors:
            for k in anchors:
                if k.startswith("orcid:"):
                    return f"res:{k}"
            return f"res:{anchors[0]}"
        for nk in strong:
            if nk.startswith("name:"):
                co_anchors = name_to_anchors.get(nk)
                if co_anchors:
                    if len(co_anchors) == 1:
                        return f"res:{next(iter(co_anchors))}"
                    return ""
                if name_key_freq.get(nk, 0) <= 40:
                    return f"res:{nk}"
                return ""
        return ""

    for auths in audit_authors_raw:
        for ae in auths:
            ik = ae["init_key"]
            if ik:
                cid = _resolve_author_stage1(ae)
                if cid:
                    init_to_canonical[ik].add(cid)
    for auths in open_authors_raw:
        for ae in auths:
            ik = ae["init_key"]
            if ik:
                cid = _resolve_author_stage1(ae)
                if cid:
                    init_to_canonical[ik].add(cid)

    res_labels: dict[str, Counter[str]] = defaultdict(Counter)
    res_roles: dict[str, set[str]] = defaultdict(set)
    res_external: dict[str, tuple[str, str]] = {}

    inst_labels: dict[str, Counter[str]] = defaultdict(Counter)
    inst_external: dict[str, tuple[str, str]] = {}

    def _canonicalize_item_entities(
        auths: list[dict[str, Any]],
        insts_raw: list[tuple[str, str, str]],
        eds_raw: list[tuple[str, str, str]],
    ) -> tuple[list[str], list[str], list[str]]:
        author_ids: list[str] = []
        seen_a: set[str] = set()
        for ae in auths:
            cid = _resolve_author_stage1(ae)
            if not cid:
                ik = ae["init_key"]
                if ik and len(ae["surname"]) >= 6 and (len(ae["initials"]) >= 2 or init_freq.get(ik, 0) <= 8):
                    mapped = init_to_canonical.get(ik)
                    if mapped is None or len(mapped) == 0:
                        cid = f"res:init:{ik}"
                    elif len(mapped) == 1:
                        cid = next(iter(mapped))
            if not cid:
                continue
            lbl = str(ae.get("label") or "").strip()
            if lbl:
                res_labels[cid][lbl] += 1
            res_roles[cid].add("author")
            if cid.startswith("res:orcid:") and cid not in res_external:
                oid = cid[len("res:orcid:") :]
                res_external[cid] = (oid, f"https://orcid.org/{oid}")
            elif cid.startswith("res:roster:") and cid not in res_external:
                rid = cid[len("res:roster:") :]
                res_external[cid] = (rid, "")
            if cid not in seen_a:
                seen_a.add(cid)
                author_ids.append(cid)

        editor_ids: list[str] = []
        seen_e: set[str] = set()
        for eorcid, cname, elbl in eds_raw:
            if eorcid:
                eid = f"res:orcid:{eorcid}"
                if eid not in res_external:
                    res_external[eid] = (eorcid, f"https://orcid.org/{eorcid}")
            elif cname:
                eid = f"res:editor:{cname}"
            else:
                continue
            if elbl:
                res_labels[eid][elbl] += 1
            res_roles[eid].add("editor")
            if eid not in seen_e:
                seen_e.add(eid)
                editor_ids.append(eid)

        inst_ids: list[str] = []
        seen_i: set[str] = set()
        for ror, cname, ilbl in insts_raw:
            if ror:
                iid = f"inst:{ror}"
                if iid not in inst_external:
                    inst_external[iid] = (ror, f"https://ror.org/{ror}")
            elif cname:
                rors = inst_cname_to_rors.get(cname)
                if rors and len(rors) == 1:
                    only_ror = next(iter(rors))
                    iid = f"inst:{only_ror}"
                    if iid not in inst_external:
                        inst_external[iid] = (only_ror, f"https://ror.org/{only_ror}")
                else:
                    iid = f"inst_name:{cname}"
            else:
                continue
            if ilbl:
                inst_labels[iid][ilbl] += 1
            if iid not in seen_i:
                seen_i.add(iid)
                inst_ids.append(iid)

        return author_ids, editor_ids, inst_ids

    # --- Pass 2: Canonicalize audited works and open full-text catalog works ---
    audit_entities: dict[str, tuple[list[str], list[str], list[str]]] = {}
    ent_findings: dict[str, set[str]] = defaultdict(set)
    ent_cleans: dict[str, set[str]] = defaultdict(set)
    ent_audited: dict[str, set[str]] = defaultdict(set)

    for rec, a_raw, i_raw, e_raw in zip(records, audit_authors_raw, audit_insts_raw, audit_eds_raw):
        wid = str(rec["work_id"])
        a_ids, e_ids, i_ids = _canonicalize_item_entities(a_raw, i_raw, e_raw)
        audit_entities[wid] = (a_ids, e_ids, i_ids)
        verdict = str(rec.get("effective_verdict") or "")
        for eid in set(a_ids) | set(e_ids) | set(i_ids):
            ent_audited[eid].add(wid)
            if verdict == "FINDING_CONFIRMED":
                ent_findings[eid].add(wid)
            elif verdict == "REPRODUCED_CLEAN":
                ent_cleans[eid].add(wid)

    open_work_entities: dict[str, tuple[list[str], list[str], list[str]]] = {}
    ent_open_queued: dict[str, set[str]] = defaultdict(set)
    ent_open_finding_linked: dict[str, set[str]] = defaultdict(set)
    ent_res_bridged_queued: dict[str, set[str]] = defaultdict(set)
    work_finding_researcher_links: dict[str, set[str]] = defaultdict(set)
    work_finding_inst_links: dict[str, set[str]] = defaultdict(set)
    res_high_prio_queued: dict[str, set[str]] = defaultdict(set)

    for w, a_raw, i_raw, e_raw in zip(open_ft_works, open_authors_raw, open_insts_raw, open_eds_raw):
        wid = str(w["id"])
        a_ids, e_ids, i_ids = _canonicalize_item_entities(a_raw, i_raw, e_raw)
        open_work_entities[wid] = (a_ids, e_ids, i_ids)

        res_set = set(a_ids) | set(e_ids)
        inst_set = set(i_ids)
        all_set = res_set | inst_set

        f_via_res: set[str] = set()
        for rid in res_set:
            if rid in ent_findings:
                f_via_res.update(ent_findings[rid])
        f_via_inst: set[str] = set()
        for iid in inst_set:
            if iid in ent_findings:
                f_via_inst.update(ent_findings[iid])

        if f_via_res:
            work_finding_researcher_links[wid] = f_via_res
        if f_via_inst:
            work_finding_inst_links[wid] = f_via_inst

        is_finding_linked = bool(f_via_res or f_via_inst)
        has_res_finding_bridge = bool(f_via_res)
        s_obj = score_by_id.get(wid)
        assoc_score = float(s_obj["association_score"]) if s_obj else 0.0

        for eid in all_set:
            ent_open_queued[eid].add(wid)
            if is_finding_linked or eid in ent_findings:
                ent_open_finding_linked[eid].add(wid)
            if has_res_finding_bridge:
                ent_res_bridged_queued[eid].add(wid)

        if assoc_score >= 12.0:
            for rid in res_set:
                res_high_prio_queued[rid].add(wid)

    # --- Pass 3: Select focused queued articles ---
    queued_candidates: list[tuple[tuple[int, int, float, str], str, bool]] = []
    for wid, (a_ids, e_ids, i_ids) in open_work_entities.items():
        f_res = work_finding_researcher_links.get(wid)
        f_inst = work_finding_inst_links.get(wid)
        f_all_len = len((f_res or set()) | (f_inst or set()))
        s_obj = score_by_id.get(wid)
        prio = float(s_obj["priority_score"]) if s_obj else 0.0
        assoc = float(s_obj["association_score"]) if s_obj else 0.0

        shares_res_finding = bool(f_res)
        bridges_queued_cluster = (
            assoc >= 12.0 and any(len(res_high_prio_queued.get(rid) or set()) >= 3 for rid in (set(a_ids) | set(e_ids)))
        )
        if f_all_len == 0 and not bridges_queued_cluster:
            continue
        sort_key = (
            1 if shares_res_finding else 0,
            f_all_len,
            prio,
            wid,
        )
        queued_candidates.append((sort_key, wid, shares_res_finding))

    queued_candidates.sort(key=lambda x: (-x[0][0], -x[0][1], -x[0][2], x[0][3]))

    selected_queued_ids: list[str] = []
    inst_queued_quota: dict[str, int] = defaultdict(int)
    for _, wid, shares_res_finding in queued_candidates:
        if len(selected_queued_ids) >= max_queued_articles:
            break
        _, _, i_ids = open_work_entities[wid]
        if not shares_res_finding and i_ids:
            finding_insts = [iid for iid in i_ids if iid in ent_findings]
            if finding_insts and all(inst_queued_quota[iid] >= max_per_institution for iid in finding_insts):
                continue
        selected_queued_ids.append(wid)
        for iid in i_ids:
            inst_queued_quota[iid] += 1

    # --- Pass 4: Select subgraph entity nodes ---
    sub_ent_articles: dict[str, set[str]] = defaultdict(set)
    for wid, (a_ids, e_ids, i_ids) in audit_entities.items():
        for eid in set(a_ids) | set(e_ids) | set(i_ids):
            sub_ent_articles[eid].add(wid)
    for wid in selected_queued_ids:
        a_ids, e_ids, i_ids = open_work_entities[wid]
        for eid in set(a_ids) | set(e_ids) | set(i_ids):
            sub_ent_articles[eid].add(wid)

    selected_entities: set[str] = set()
    for eid, wset in sub_ent_articles.items():
        has_audited = bool(ent_audited.get(eid))
        if has_audited and len(wset) >= 2:
            selected_entities.add(eid)
        elif eid in ent_findings and eid in ent_open_queued:
            selected_entities.add(eid)
        elif not has_audited and len(wset) >= 4:
            selected_entities.add(eid)

    for wid, (a_ids, e_ids, i_ids) in audit_entities.items():
        for eid in e_ids:
            selected_entities.add(eid)
        for aid in a_ids:
            if aid.startswith("res:roster:"):
                selected_entities.add(aid)

    for wid, (a_ids, e_ids, i_ids) in audit_entities.items():
        kept_i = [iid for iid in i_ids if iid in selected_entities]
        if len(kept_i) < 2 and i_ids:
            ranked_i = sorted(
                enumerate(i_ids),
                key=lambda kv: (-len(ent_findings.get(kv[1]) or set()), -len(ent_open_queued.get(kv[1]) or set()), kv[0]),
            )
            for _, iid in ranked_i:
                if iid not in selected_entities:
                    selected_entities.add(iid)
                    kept_i.append(iid)
                    if len(kept_i) >= 2:
                        break
        kept_r = [rid for rid in a_ids if rid in selected_entities]
        if len(kept_r) < 2 and a_ids:
            ranked_r = sorted(
                enumerate(a_ids),
                key=lambda kv: (
                    -len(ent_findings.get(kv[1]) or set()),
                    -len(ent_open_queued.get(kv[1]) or set()),
                    0 if kv[1].startswith("res:orcid:") or kv[1].startswith("res:roster:") else 1,
                    kv[0],
                ),
            )
            for _, rid in ranked_r:
                if rid not in selected_entities:
                    selected_entities.add(rid)
                    kept_r.append(rid)
                    if len(kept_r) >= 2:
                        break

    # --- Pass 5: Construct nodes and typed edges ---
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    edge_seen: set[tuple[str, str, str]] = set()

    def _add_edge(src: str, dst: str, rel: str) -> None:
        key = (src, dst, rel)
        if key not in edge_seen:
            edge_seen.add(key)
            edges.append({"source": src, "target": dst, "relation": rel})

    for rec in records:
        wid = str(rec["work_id"])
        nid = f"art:{wid}"
        eff = str(rec.get("effective_verdict") or "")
        status = "finding" if eff == "FINDING_CONFIRMED" else ("clean" if eff=="REPRODUCED_CLEAN" else "inconclusive" if eff=="INCONCLUSIVE" else "review")
        codes = [c for c in (rec.get("verdict_codes") or []) if c != "REPRODUCED_CLEAN"] if status == "finding" else list(rec.get("verdict_codes") or [])
        nodes.append(
            {
                "id": nid,
                "kind": "article",
                "status": status,
                "work_id": wid,
                "label": str(rec.get("title") or wid),
                "short_label": wid,
                "track": str(rec.get("track") or ""),
                "journal": str(rec.get("journal_name") or ""),
                "pub_year": rec.get("pub_year") or "",
                "verdict": eff,
                "verdict_codes": codes,
                "audit_path": f"audits/{wid}/index.html",
                "concentration_index": 100.0 if status == "finding" else 0.0,
            }
        )
        a_ids, e_ids, i_ids = audit_entities[wid]
        for rid in a_ids:
            if rid in selected_entities:
                _add_edge(nid, rid, "authored_by")
        for eid in e_ids:
            if eid in selected_entities:
                _add_edge(nid, eid, "edited_by")
        for iid in i_ids:
            if iid in selected_entities:
                _add_edge(nid, iid, "affiliated_with")

    for wid in selected_queued_ids:
        w = work_by_id.get(wid) or {}
        s_obj = score_by_id.get(wid) or {}
        nid = f"art:{wid}"
        a_ids, e_ids, i_ids = open_work_entities[wid]
        kept_a = [rid for rid in a_ids if rid in selected_entities]
        kept_e = [eid for eid in e_ids if eid in selected_entities]
        kept_i = [iid for iid in i_ids if iid in selected_entities]
        if not (kept_a or kept_e or kept_i):
            continue
        f_linked = sorted((work_finding_researcher_links.get(wid) or set()) | (work_finding_inst_links.get(wid) or set()))
        nodes.append(
            {
                "id": nid,
                "kind": "article",
                "status": "queued",
                "work_id": wid,
                "label": str(w.get("title") or s_obj.get("title") or wid),
                "short_label": wid,
                "track": str(w.get("track") or s_obj.get("track") or ""),
                "journal": str(w.get("journal_name") or s_obj.get("journal_name") or ""),
                "pub_year": w.get("pub_year") or s_obj.get("pub_year") or "",
                "cited_by_count": int(w.get("cited_by_count") or s_obj.get("cited_by_count") or 0),
                "priority_score": round(float(s_obj.get("priority_score") or 0.0), 1),
                "impact_score": round(float(s_obj.get("impact_score") or 0.0), 1),
                "detection_score": round(float(s_obj.get("detection_score") or 0.0), 1),
                "association_score": round(float(s_obj.get("association_score") or 0.0), 1),
                "linked_finding_ids": f_linked[:6],
                "concentration_index": round(min(45.0, float(s_obj.get("association_score") or 0.0) * 1.25), 1),
            }
        )
        for rid in kept_a:
            _add_edge(nid, rid, "authored_by")
        for eid in kept_e:
            _add_edge(nid, eid, "edited_by")
        for iid in kept_i:
            _add_edge(nid, iid, "affiliated_with")

    ent_mapped_queued: dict[str, list[str]] = defaultdict(list)
    ent_mapped_tracks: dict[str, set[str]] = defaultdict(set)
    node_map_partial = {n["id"]: n for n in nodes}
    for e in edges:
        art_n = node_map_partial.get(e["source"])
        if not art_n:
            continue
        if art_n.get("track"):
            ent_mapped_tracks[e["target"]].add(str(art_n["track"]))
        if art_n.get("status") == "queued":
            ent_mapped_queued[e["target"]].append(str(art_n["work_id"]))

    for eid in sorted(selected_entities):
        is_inst = eid.startswith("inst:") or eid.startswith("inst_name:")
        kind = "institution" if is_inst else "researcher"
        lbl = _pick_display_label(inst_labels[eid] if is_inst else res_labels[eid], eid)
        ext_id, ext_url = (inst_external.get(eid) if is_inst else res_external.get(eid)) or ("", "")
        f_ids = sorted(ent_findings.get(eid) or set())
        c_ids = sorted(ent_cleans.get(eid) or set())
        a_cnt = len(ent_audited.get(eid) or set())
        q_all = len(ent_open_queued.get(eid) or set())
        q_fl = len(ent_open_finding_linked.get(eid) or set())
        if kind == "researcher":
            q_res = q_all if f_ids else q_fl
        else:
            q_res = len(ent_res_bridged_queued.get(eid) or set())

        mapped_q = sorted(
            set(ent_mapped_queued.get(eid) or []),
            key=lambda w: (-float((score_by_id.get(w) or {}).get("priority_score") or 0.0), w),
        )
        if not mapped_q and ent_open_queued.get(eid):
            top_cat_q = sorted(
                ent_open_queued[eid],
                key=lambda w: (-float((score_by_id.get(w) or {}).get("priority_score") or 0.0), w),
            )
            top_q_wid = top_cat_q[0] if top_cat_q else ""
        else:
            top_q_wid = mapped_q[0] if mapped_q else ""

        conc = _compute_concentration_index(kind, len(f_ids), len(c_ids), q_all, q_fl, q_res)
        status = (
            "finding_hub"
            if f_ids
            else ("clean_hub" if c_ids and q_fl == 0 else "queued_bridge")
        )
        nodes.append(
            {
                "id": eid,
                "kind": kind,
                "status": status,
                "label": lbl,
                "short_label": lbl if len(lbl) <= 26 else (lbl[:24].rstrip() + "..."),
                "identifier": ext_id or eid.split(":", 1)[-1],
                "external_url": ext_url,
                "roles": sorted(res_roles.get(eid) or set()) if not is_inst else ["institution"],
                "tracks": sorted(ent_mapped_tracks.get(eid) or set()),
                "audited_count": a_cnt,
                "finding_count": len(f_ids),
                "clean_count": len(c_ids),
                "queued_count": q_all,
                "queued_finding_linked_count": q_fl,
                "mapped_queued_count": len(mapped_q),
                "concentration_index": conc,
                "finding_work_ids": f_ids,
                "clean_work_ids": c_ids,
                "top_queued_work_id": top_q_wid,
            }
        )

    # --- Pass 6: Connected components ---
    node_by_id = {n["id"]: n for n in nodes}
    adj: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        if e["source"] in node_by_id and e["target"] in node_by_id:
            adj[e["source"]].add(e["target"])
            adj[e["target"]].add(e["source"])

    visited: set[str] = set()
    raw_components: list[list[str]] = []
    for n in sorted(nodes, key=lambda x: x["id"]):
        nid = n["id"]
        if nid in visited:
            continue
        comp: list[str] = []
        q = deque([nid])
        visited.add(nid)
        while q:
            cur = q.popleft()
            comp.append(cur)
            for nb in sorted(adj.get(cur) or set()):
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)
        raw_components.append(comp)

    clusters: list[dict[str, Any]] = []
    comp_records: list[tuple[tuple[int, float, int, str], list[str], dict[str, Any]]] = []
    for comp in raw_components:
        mems = [node_by_id[mid] for mid in comp]
        f_arts = [m for m in mems if m["kind"] == "article" and m["status"] == "finding"]
        c_arts = [m for m in mems if m["kind"] == "article" and m["status"] == "clean"]
        q_arts = [m for m in mems if m["kind"] == "article" and m["status"] == "queued"]
        ent_mems = [m for m in mems if m["kind"] in ("institution", "researcher")]
        inst_mems = [m for m in ent_mems if m["kind"] == "institution"]
        res_mems = [m for m in ent_mems if m["kind"] == "researcher"]

        ent_mems_sorted = sorted(
            ent_mems,
            key=lambda m: (
                -float(m.get("concentration_index") or 0.0),
                -int(m.get("finding_count") or 0),
                -int(m.get("mapped_queued_count") or 0),
                0 if m["kind"] == "institution" else 1,
                m["label"].lower(),
            ),
        )
        anchor = ent_mems_sorted[0] if ent_mems_sorted else mems[0]
        max_conc = max((float(m.get("concentration_index") or 0.0) for m in ent_mems), default=0.0)
        q_sorted = sorted(q_arts, key=lambda m: (-float(m.get("priority_score") or 0.0), m["work_id"]))
        top_q = q_sorted[0]["work_id"] if q_sorted else (str(anchor.get("top_queued_work_id") or ""))

        cl_info = {
            "label": str(anchor.get("label") or anchor["id"]),
            "anchor_node_id": anchor["id"],
            "anchor_kind": anchor["kind"],
            "finding_articles": len(f_arts),
            "clean_articles": len(c_arts),
            "queued_articles": len(q_arts),
            "researcher_count": len(res_mems),
            "institution_count": len(inst_mems),
            "max_concentration": round(max_conc, 1),
            "top_queued_work_id": top_q,
        }
        sort_k = (-len(f_arts), -max_conc, -len(q_arts), cl_info["label"].lower())
        comp_records.append((sort_k, comp, cl_info))

    comp_records.sort(key=lambda x: x[0])
    for idx, (_, comp, cl_info) in enumerate(comp_records, start=1):
        cid = f"cluster-{idx:02d}"
        cl_info["cluster_id"] = cid
        clusters.append(cl_info)
        for mid in comp:
            node_by_id[mid]["cluster_id"] = cid

    # --- Pass 7: Build Subject Latent Continents (all active tracks + open academic expansion frontiers) ---
    combined_specs = dict(SUBJECT_LATENT_LAYOUT)
    combined_specs.update(FRONTIER_SUBJECT_LAYOUT)

    all_track_ids: list[str] = list(SUBJECT_LATENT_LAYOUT.keys())
    for tid in sorted(set(track_names.keys()) | set(catalog_by_track.keys()) | {str(r.get("track") or "") for r in records}):
        if tid and tid not in all_track_ids:
            all_track_ids.append(tid)

    # Keep only active tracks present in tracks.json, catalog, or audits; add open frontiers on multi-track archives
    active_tracks_pool = set(track_names.keys()) | set(catalog_by_track.keys()) | {str(r.get("track") or "") for r in records if r.get("track")}
    if active_tracks_pool:
        all_track_ids = [tid for tid in all_track_ids if tid in active_tracks_pool]
    include_frontiers = len(active_tracks_pool) >= 4
    frontier_ids = [tid for tid in FRONTIER_SUBJECT_LAYOUT.keys() if tid not in all_track_ids] if include_frontiers else []

    audit_track_findings: Counter[str] = Counter()
    audit_track_cleans: Counter[str] = Counter()
    for rec in records:
        tid = str(rec.get("track") or "")
        if not tid:
            continue
        if rec.get("effective_verdict") == "FINDING_CONFIRMED":
            audit_track_findings[tid] += 1
        elif rec.get("effective_verdict") == "REPRODUCED_CLEAN":
            audit_track_cleans[tid] += 1

    regions: list[dict[str, Any]] = []
    extra_slot = 0
    for tid in all_track_ids + frontier_ids:
        is_frontier = tid in frontier_ids
        spec = combined_specs.get(tid)
        if spec:
            cx, cy, rx, ry = float(spec["cx"]), float(spec["cy"]), float(spec["rx"]), float(spec["ry"])
            lbl = str(spec["label"])
            slbl = str(spec["short_label"])
        else:
            ang = extra_slot * 2.399963229728653
            extra_slot += 1
            cx = round(0.55 * math.cos(ang), 3)
            cy = round(0.50 * math.sin(ang), 3)
            rx, ry = 0.21, 0.20
            lbl = track_names.get(tid, tid)
            slbl = tid.upper()

        f_n = int(audit_track_findings.get(tid, 0))
        c_n = int(audit_track_cleans.get(tid, 0))
        aud_n = f_n + c_n
        cat_n = int(catalog_by_track.get(tid, 0))
        polarity = round((f_n - c_n) / (aud_n + 1.5), 3) if aud_n > 0 else 0.0
        mapped_arts = sum(1 for n in nodes if n["kind"] == "article" and n.get("track") == tid)
        mapped_q = sum(1 for n in nodes if n["kind"] == "article" and n.get("status") == "queued" and n.get("track") == tid)

        regions.append(
            {
                "id": f"sub:{tid}",
                "track_id": tid,
                "status": "frontier" if is_frontier else "active",
                "label": lbl,
                "short_label": slbl,
                "cx": cx,
                "cy": cy,
                "rx": rx,
                "ry": ry,
                "audited_count": aud_n,
                "finding_count": f_n,
                "clean_count": c_n,
                "finding_rate": round(f_n / aud_n, 3) if aud_n > 0 else None,
                "heat_polarity": polarity,
                "catalog_total": cat_n,
                "mapped_articles": mapped_arts,
                "mapped_queued": mapped_q,
            }
        )

    # Sort regions BEFORE building bg_points (active tracks first by polarity, then open expansion frontiers)
    regions.sort(
        key=lambda r: (
            1 if r.get("status") == "frontier" else 0,
            -float(r["heat_polarity"]),
            -int(r["finding_count"]),
            -int(r["audited_count"]),
            r["track_id"],
        )
    )

    # Compute 3-tier nested latent coordinates (Subjects -> Institutions -> Researchers -> Articles)
    bg_points = _layout_hierarchical_latent_space(nodes, edges, regions, clusters)

    # Backfill institution & researcher counts per subject region after primary_track assignment
    inst_by_reg: Counter[str] = Counter(str(n.get("primary_track") or "") for n in nodes if n["kind"] == "institution")
    res_by_reg: Counter[str] = Counter(str(n.get("primary_track") or "") for n in nodes if n["kind"] == "researcher")
    for r in regions:
        tid = r["track_id"]
        r["institution_count"] = int(inst_by_reg.get(tid, 0))
        r["researcher_count"] = int(res_by_reg.get(tid, 0))

    # Tag mapped article nodes with 0/1/2-hop downstream citation exposure (zero network calls)
    cit_exp = load_or_compute_offline_citation_exposure(root, records=records, works=works)
    cit_hits = dict(cit_exp.get("catalog_hits") or {})
    for n in nodes:
        if n.get("kind") == "article":
            wid = str(n.get("work_id") or "")
            if n.get("status") == "finding":
                n["citation_hop"] = 0
            elif wid in cit_hits:
                n["citation_hop"] = int(cit_hits[wid])
            else:
                n["citation_hop"] = None

    nodes.sort(key=lambda n: (n["kind"], n["id"]))
    edges.sort(key=lambda e: (e["source"], e["target"], e["relation"]))

    n_articles = sum(1 for n in nodes if n["kind"] == "article")
    n_findings = sum(1 for n in nodes if n["kind"] == "article" and n["status"] == "finding")
    n_clean = sum(1 for n in nodes if n["kind"] == "article" and n["status"] == "clean")
    n_queued = sum(1 for n in nodes if n["kind"] == "article" and n["status"] == "queued")
    n_researchers = sum(1 for n in nodes if n["kind"] == "researcher")
    n_institutions = sum(1 for n in nodes if n["kind"] == "institution")
    n_discrepancy_centers = sum(
        1 for cl in clusters if cl["finding_articles"] >= 1 and (cl["finding_articles"] + cl["queued_articles"]) >= 2
    )

    return {
        "schema": SCHEMA_VERSION,
        "generated_summary": {
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "subject_regions": len(regions),
            "active_subject_regions": sum(1 for r in regions if r.get("status") != "frontier"),
            "frontier_subject_regions": sum(1 for r in regions if r.get("status") == "frontier"),
            "article_nodes": n_articles,
            "finding_articles": n_findings,
            "clean_articles": n_clean,
            "queued_articles": n_queued,
            "researcher_nodes": n_researchers,
            "institution_nodes": n_institutions,
            "cluster_count": len(clusters),
            "discrepancy_centers": n_discrepancy_centers,
        },
        "citation_exposure": {
            "generated_at_utc": cit_exp.get("generated_at_utc", ""),
            "source_mode": cit_exp.get("source_mode", ""),
            "summary": cit_exp.get("summary") or {},
            "by_track": cit_exp.get("by_track") or [],
            "alzheimers_themes": cit_exp.get("alzheimers_themes") or [],
            "top_seeds": cit_exp.get("top_seeds") or [],
        },
        "regions": regions,
        "bg_points": bg_points,
        "nodes": nodes,
        "edges": edges,
        "clusters": clusters,
    }
