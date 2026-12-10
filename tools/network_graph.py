#!/usr/bin/env python3
"""Build a collision-safe article, researcher, and institution network graph for academic-audit.

Connects all published verified audits and top entity-linked open-access queued papers through
disambiguated researchers (ORCID, law-review roster, collision-guarded names/initials, JATS
handling editors) and institutions (ROR-unified and normalized affiliations). Computes factual
archive-wide denominators, clean-control-dampened Empirical Bayes discrepancy concentration scores,
connected hotspot clusters, and deterministic 2D layout coordinates without external graph packages.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
import hashlib
import json
import math
from pathlib import Path
from typing import Any

from priority_scorer import (
    COMMON_HOMONYM_SURNAMES,
    _clean_key,
    _parse_author_parts,
    score_catalog_works,
)

SCHEMA_VERSION = "academic-audit-network-graph.v1"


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


def _layout_subgraph(
    nodes: list[dict[str, Any]],
    edges: list[dict[str, Any]],
    clusters: list[dict[str, Any]],
) -> None:
    """Compute deterministic 2D coordinates (x, y) in [-0.92, 0.92] and cluster centroids in place."""
    if not nodes:
        return

    node_by_id = {n["id"]: n for n in nodes}
    adj: dict[str, list[str]] = defaultdict(list)
    for e in edges:
        s, t = e["source"], e["target"]
        if s in node_by_id and t in node_by_id:
            adj[s].append(t)
            adj[t].append(s)

    by_cluster: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for n in nodes:
        by_cluster[str(n.get("cluster_id") or "c0")].append(n)

    discrepancy_clusters = [cl for cl in clusters if cl["finding_articles"] > 0]
    other_clusters = [cl for cl in clusters if cl["finding_articles"] == 0]

    cluster_centers: dict[str, tuple[float, float, float]] = {}
    golden_angle = 2.399963229728653
    placed_circles: list[tuple[float, float, float]] = []

    def _place_circle(radius: float, start_r: float, angle_hint: float) -> tuple[float, float]:
        if not placed_circles and start_r == 0.0:
            placed_circles.append((0.0, 0.0, radius))
            return 0.0, 0.0
        r = max(start_r, 0.25)
        theta = angle_hint
        for step in range(420):
            cx = r * math.cos(theta)
            cy = r * math.sin(theta) * 0.78
            ok = True
            for px, py, pr in placed_circles:
                dx = cx - px
                dy = cy - py
                min_d = radius + pr + 0.22
                if dx * dx + dy * dy < min_d * min_d:
                    ok = False
                    break
            if ok:
                placed_circles.append((cx, cy, radius))
                return cx, cy
            theta += 0.31
            r += 0.022 + 0.002 * (step % 5)
        cx = r * math.cos(theta)
        cy = r * math.sin(theta) * 0.78
        placed_circles.append((cx, cy, radius))
        return cx, cy

    for idx, cl in enumerate(discrepancy_clusters):
        cid = cl["cluster_id"]
        n_mem = max(1, len(by_cluster.get(cid) or []))
        rad = min(1.35, 0.24 + 0.13 * math.sqrt(n_mem))
        cx, cy = _place_circle(rad, 0.0 if idx == 0 else 0.45, idx * golden_angle)
        cluster_centers[cid] = (cx, cy, rad)

    outer_start = max((math.hypot(px, py) + pr for px, py, pr in placed_circles), default=0.8) + 0.35
    for idx, cl in enumerate(other_clusters):
        cid = cl["cluster_id"]
        n_mem = max(1, len(by_cluster.get(cid) or []))
        rad = min(0.65, 0.20 + 0.10 * math.sqrt(n_mem))
        cx, cy = _place_circle(rad, outer_start, (idx + len(discrepancy_clusters)) * golden_angle + 0.5)
        cluster_centers[cid] = (cx, cy, rad)

    pos_x: dict[str, float] = {}
    pos_y: dict[str, float] = {}
    for cid, members in by_cluster.items():
        cx, cy, rad = cluster_centers.get(cid, (0.0, 0.0, 0.4))
        ranked = sorted(
            members,
            key=lambda n: (
                0 if n["kind"] in ("institution", "researcher") and n.get("concentration_index", 0.0) > 0 else 1,
                -float(n.get("concentration_index") or 0.0),
                -len(adj.get(n["id"]) or []),
                n["id"],
            ),
        )
        total_m = len(ranked)
        for idx, n in enumerate(ranked):
            nid = n["id"]
            if idx == 0 and total_m > 1:
                jitter_a = _stable_unit_float(nid, "a0") * 2.0 * math.pi
                pos_x[nid] = cx + 0.03 * math.cos(jitter_a)
                pos_y[nid] = cy + 0.03 * math.sin(jitter_a)
            else:
                ring_frac = math.sqrt((idx + 0.5) / max(1, total_m))
                angle = idx * golden_angle + _stable_unit_float(nid, "ang") * 0.45
                dist = rad * (0.28 + 0.72 * ring_frac)
                pos_x[nid] = cx + dist * math.cos(angle)
                pos_y[nid] = cy + dist * math.sin(angle)

    for cid, members in by_cluster.items():
        if len(members) <= 1:
            continue
        cx, cy, rad = cluster_centers.get(cid, (0.0, 0.0, 0.4))
        m_ids = [m["id"] for m in members]
        m_set = set(m_ids)
        local_edges = [(e["source"], e["target"]) for e in edges if e["source"] in m_set and e["target"] in m_set]
        n_cnt = len(m_ids)
        ideal_k = max(0.11, min(0.32, (rad * 1.45) / math.sqrt(max(1, n_cnt))))
        k2 = ideal_k * ideal_k
        iterations = 65 if n_cnt > 90 else 100
        temp = rad * 0.22
        idx_map = {nid: idx for idx, nid in enumerate(m_ids)}
        px_arr = [pos_x[nid] for nid in m_ids]
        py_arr = [pos_y[nid] for nid in m_ids]
        edge_idx = [(idx_map[u], idx_map[v]) for u, v in local_edges]
        half_k = ideal_k * 0.55

        for it in range(iterations):
            dx_arr = [0.0] * n_cnt
            dy_arr = [0.0] * n_cnt

            for i in range(n_cnt):
                ux = px_arr[i]
                uy = py_arr[i]
                for j in range(i + 1, n_cnt):
                    dx = ux - px_arr[j]
                    dy = uy - py_arr[j]
                    dist2 = dx * dx + dy * dy
                    if dist2 < 1e-8:
                        dx = 0.01
                        dy = 0.007
                        dist2 = 1.49e-4
                    dist = math.sqrt(dist2)
                    rep = (k2 / dist) * 0.65
                    if dist < half_k:
                        rep *= 1.8
                    inv = rep / dist
                    fx = dx * inv
                    fy = dy * inv
                    dx_arr[i] += fx
                    dy_arr[i] += fy
                    dx_arr[j] -= fx
                    dy_arr[j] -= fy

            for ui, vi in edge_idx:
                dx = px_arr[ui] - px_arr[vi]
                dy = py_arr[ui] - py_arr[vi]
                dist = math.sqrt(dx * dx + dy * dy) + 1e-6
                inv = ((dist * dist / ideal_k) * 0.85) / dist
                fx = dx * inv
                fy = dy * inv
                dx_arr[ui] -= fx
                dy_arr[ui] -= fy
                dx_arr[vi] += fx
                dy_arr[vi] += fy

            step_cap = temp * (1.0 - (it / float(iterations + 10)))
            max_r = rad * 1.18
            for i in range(n_cnt):
                dx = dx_arr[i] + (cx - px_arr[i]) * 0.14
                dy = dy_arr[i] + (cy - py_arr[i]) * 0.14
                mag = math.sqrt(dx * dx + dy * dy)
                if mag > 1e-9:
                    scale = (step_cap if mag > step_cap else mag) / mag
                    nx = px_arr[i] + dx * scale
                    ny = py_arr[i] + dy * scale
                    rx = nx - cx
                    ry = ny - cy
                    rr = math.hypot(rx, ry)
                    if rr > max_r:
                        nx = cx + (rx / rr) * max_r
                        ny = cy + (ry / rr) * max_r
                    px_arr[i] = nx
                    py_arr[i] = ny

        for i, nid in enumerate(m_ids):
            pos_x[nid] = px_arr[i]
            pos_y[nid] = py_arr[i]

    xs = [pos_x[n["id"]] for n in nodes]
    ys = [pos_y[n["id"]] for n in nodes]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    mid_x = 0.5 * (min_x + max_x)
    mid_y = 0.5 * (min_y + max_y)
    half_x = max(0.25, 0.5 * (max_x - min_x))
    half_y = max(0.25, 0.5 * (max_y - min_y))

    for n in nodes:
        nid = n["id"]
        n["x"] = round(max(-0.92, min(0.92, ((pos_x[nid] - mid_x) / half_x) * 0.90)), 4)
        n["y"] = round(max(-0.92, min(0.92, ((pos_y[nid] - mid_y) / half_y) * 0.90)), 4)

    for cl in clusters:
        cid = cl["cluster_id"]
        mems = by_cluster.get(cid) or []
        if mems:
            cl["center_x"] = round(sum(float(m["x"]) for m in mems) / len(mems), 4)
            cl["center_y"] = round(sum(float(m["y"]) for m in mems) / len(mems), 4)
        else:
            cl["center_x"] = 0.0
            cl["center_y"] = 0.0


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
    """Build the article, researcher, and institution network graph payload."""
    if scored_catalog is None:
        scored_catalog = score_catalog_works(root, works=works, audits=records, check_local_precheck=False)

    roster_inst_map = _load_roster_institutions(root)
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
        status = "finding" if eff == "FINDING_CONFIRMED" else "clean"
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
                "short_label": lbl if len(lbl) <= 28 else (lbl[:26].rstrip() + "..."),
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

    # --- Pass 6: Connected components / hotspot clusters ---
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

    _layout_subgraph(nodes, edges, clusters)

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
            "article_nodes": n_articles,
            "finding_articles": n_findings,
            "clean_articles": n_clean,
            "queued_articles": n_queued,
            "researcher_nodes": n_researchers,
            "institution_nodes": n_institutions,
            "cluster_count": len(clusters),
            "discrepancy_centers": n_discrepancy_centers,
        },
        "nodes": nodes,
        "edges": edges,
        "clusters": clusters,
    }
