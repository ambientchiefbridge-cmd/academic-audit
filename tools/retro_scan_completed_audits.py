#!/usr/bin/env python3
"""Run all 8 deterministic adversarial concealment detectors across every completed audit in audits/*/."""
from __future__ import annotations

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.parse

from lxml import etree

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.correlation_and_matrix import (  # noqa: E402
    extract_jats_correlation_matrices,
    verify_correlation_matrix_psd,
)
from forensics.fabrication_indicators import MEAN_SD_PM_RE  # noqa: E402
from forensics.funding_and_coi import (  # noqa: E402
    KNOWN_INDUSTRY_FUNDREF_PARENTS,
    NO_COI_RE,
    extract_coi_section_text,
    lookup_us_physician_cms_payments,
    scan_orcid_portfolio_coi,
    search_google_patents_inventor,
    verify_undisclosed_coi,
)
from forensics.plot_digitizer import extract_pdf_or_svg_vector_bars  # noqa: E402
from forensics.portfolio_and_figures import (  # noqa: E402
    scan_pmc_figure_set,
    verify_cross_paper_summary_reuse,
    verify_portfolio_carlisle_meta,
)
from forensics.registry_diff import (  # noqa: E402
    analyze_registry_timeline,
    fetch_osf_registration_metadata,
    fetch_wayback_ctgov_precompletion,
)
from forensics.source_anchor import (  # noqa: E402
    DATA_DEPOSIT_RE,
    NCT_RE,
    _http_get,
    _http_get_browser_ua,
    extract_jats_editorial_metadata,
    extract_pdf_pages_text,
    fetch_clinicaltrials_study,
    fetch_jats_xml,
    fetch_oa_pdf,
    fetch_pmc_media_manifest,
    fetch_public_url_blob,
)
from forensics.spreadsheet_forensics import verify_spreadsheet_forensics  # noqa: E402
from forensics.structural_isomorphism import (  # noqa: E402
    DOI_RE,
    extract_jats_in_text_citation_order,
    extract_jats_reference_dois,
    extract_jats_table_skeletons,
    verify_citation_sequence_isomorphism,
    verify_retracted_citation_dependency,
    verify_table_skeleton_clone,
)
from forensics.supplement_conservation import extract_supplement_text_and_tables  # noqa: E402
from priority_scorer import is_non_empirical_work  # noqa: E402

OSF_REG_RE = re.compile(r"osf\.io/(?:registrations/)?([a-z0-9]{5})\b", re.IGNORECASE)
US_STATE_MAP: dict[str, str] = {
    "alabama": "AL", "alaska": "AK", "arizona": "AZ", "arkansas": "AR", "california": "CA",
    "colorado": "CO", "connecticut": "CT", "delaware": "DE", "florida": "FL", "georgia": "GA",
    "hawaii": "HI", "idaho": "ID", "illinois": "IL", "indiana": "IN", "iowa": "IA",
    "kansas": "KS", "kentucky": "KY", "louisiana": "LA", "maine": "ME", "maryland": "MD",
    "massachusetts": "MA", "michigan": "MI", "minnesota": "MN", "mississippi": "MS", "missouri": "MO",
    "montana": "MT", "nebraska": "NE", "nevada": "NV", "new hampshire": "NH", "new jersey": "NJ",
    "new mexico": "NM", "new york": "NY", "north carolina": "NC", "north dakota": "ND", "ohio": "OH",
    "oklahoma": "OK", "oregon": "OR", "pennsylvania": "PA", "rhode island": "RI", "south carolina": "SC",
    "south dakota": "SD", "tennessee": "TN", "texas": "TX", "utah": "UT", "vermont": "VT",
    "virginia": "VA", "washington": "WA", "west virginia": "WV", "wisconsin": "WI", "wyoming": "WY",
    "district of columbia": "DC",
}
US_STATE_CODE_RE = re.compile(r",\s*(AL|AK|AZ|AR|CA|CO|CT|DE|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY|DC)\b")
YEAR_RE = re.compile(r"\b(19\d{2}|20\d{2})\b")
PLOT_CAPTION_RE = re.compile(r"\b(?:mean\s*[±\+/-]+\s*(?:sd|sem|s\.d\.|s\.e\.m\.)|error\s+bars?\s+(?:represent|show|indicate|denote)|dot\s+plot|bar\s+graph|bar\s+chart)\b", re.IGNORECASE)


def _load_completed_audits(root: Path) -> list[dict[str, Any]]:
    audits_dir = root / "audits"
    out: list[dict[str, Any]] = []
    if not audits_dir.is_dir():
        return out
    for d in sorted(audits_dir.iterdir()):
        if not d.is_dir():
            continue
        p_path = d / "proof.json"
        s_path = d / "source_snapshot.json"
        m_path = d / "manifest.json"
        if not p_path.is_file() or not s_path.is_file() or not m_path.is_file():
            continue
        try:
            proof = json.loads(p_path.read_text(encoding="utf-8"))
            snap = json.loads(s_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        out.append(
            {
                "work_id": d.name,
                "dir": d,
                "proof": proof,
                "snapshot": snap,
                "track": str(proof.get("track") or ""),
                "overall_verdict": str(proof.get("overall_verdict") or ""),
                "work_meta": dict(proof.get("work_meta") or {}),
            }
        )
    return out


def _find_cached_or_fetch_primary(
    aud: dict[str, Any],
    cache_root: Path,
    fallback_cache_root: Path | None,
    from_cache: bool,
) -> dict[str, Any]:
    """Load or fetch primary JATS XML / OA PDF bytes for an audit bundle."""
    wid = aud["work_id"]
    wcache = cache_root / wid
    wcache.mkdir(parents=True, exist_ok=True)
    snap = aud["snapshot"]
    pmcid = str(aud["work_meta"].get("pmcid") or "").strip().upper()
    pdf_url = ""
    pdf_mirrors: list[str] = []
    nct_ids_snap: list[str] = []

    for src in snap.get("sources") or []:
        kind = str(src.get("kind") or "").lower()
        if kind == "jats_xml" and not pmcid:
            pmcid = str(src.get("pmcid") or "").strip().upper()
        elif kind == "oa_pdf" and not pdf_url:
            pdf_url = str(src.get("url") or "").strip()
            pdf_mirrors = [str(u) for u in (src.get("mirror_urls") or []) if u]
        elif kind == "clinicaltrials_json":
            nid = str(src.get("nct_id") or "").strip().upper()
            if nid:
                nct_ids_snap.append(nid)

    xml_bytes: bytes | None = None
    pdf_bytes: bytes | None = None

    if pmcid:
        if not pmcid.startswith("PMC"):
            pmcid = f"PMC{pmcid}"
        local_xml = wcache / f"{pmcid}_fullText.xml"
        if not local_xml.is_file() and fallback_cache_root:
            for cand in (
                fallback_cache_root / wid / f"{pmcid}_fullText.xml",
                ROOT / ".desk" / "cache" / wid / f"{pmcid}_fullText.xml",
            ):
                if cand.is_file():
                    local_xml.write_bytes(cand.read_bytes())
                    break
        if local_xml.is_file():
            xml_bytes = local_xml.read_bytes()
        elif not from_cache:
            try:
                xml_bytes, _, _, _ = fetch_jats_xml(pmcid, wcache)
            except Exception:
                xml_bytes = None
    elif pdf_url:
        for s in snap.get("sources", []):
            if s.get("kind") == "oa_pdf" and re.fullmatch(r"[a-f0-9]{64}", s.get("sha256") or ""):
                cached = wcache/"verified"/s["sha256"]
                if cached.is_file():
                    pdf_bytes = cached.read_bytes()
        local_pdf = wcache / f"pdf_{wid}.pdf"
        if not local_pdf.is_file() and fallback_cache_root:
            for cand_dir in (fallback_cache_root / wid, ROOT / ".desk" / "cache" / wid):
                if cand_dir.is_dir():
                    pdfs = sorted(cand_dir.glob("*.pdf"))
                    if pdfs:
                        local_pdf.write_bytes(pdfs[0].read_bytes())
                        break
        if local_pdf.is_file():
            pdf_bytes = local_pdf.read_bytes()
        elif not from_cache:
            try:
                pdf_bytes, _, _, _ = fetch_oa_pdf(pdf_url, wcache, source_id=f"pdf_{wid}", mirror_urls=pdf_mirrors)
            except Exception:
                pdf_bytes = None

    return {
        "pmcid": pmcid,
        "pdf_url": pdf_url,
        "nct_ids_snap": nct_ids_snap,
        "xml_bytes": xml_bytes,
        "pdf_bytes": pdf_bytes,
        "wcache": wcache,
    }


def _extract_us_state_from_affs(xml_root: etree._Element) -> str:
    aff_text = " ".join(" ".join(a.itertext()) for a in xml_root.xpath(".//aff"))
    if not aff_text:
        return ""
    m = US_STATE_CODE_RE.search(aff_text)
    if m:
        return m.group(1)
    low = aff_text.lower()
    for name, code in US_STATE_MAP.items():
        if re.search(rf"\b{re.escape(name)}\b", low):
            return code
    return ""


def _extract_mean_sd_tuples_from_xml(xml_bytes: bytes) -> list[dict[str, Any]]:
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    out: list[dict[str, Any]] = []
    for tw in root.xpath(".//table-wrap"):
        tid = str(tw.get("id") or "table")
        for tr in tw.xpath(".//tbody/tr"):
            cells = [" ".join(c.itertext()).strip() for c in tr.xpath("./td | ./th")]
            if not cells:
                continue
            row_lbl = cells[0][:50]
            for c in cells[1:]:
                for m in MEAN_SD_PM_RE.finditer(c.replace("\u2212", "-")):
                    ms, ss = m.group(1), m.group(2)
                    if "." in ms and "." in ss:
                        dm = len(ms.split(".", 1)[1])
                        ds = len(ss.split(".", 1)[1])
                        if min(dm, ds) >= 2:
                            try:
                                mv, sv = float(ms), float(ss)
                                if sv > 0.0:
                                    out.append({"mean": mv, "sd": sv, "decimals": min(dm, ds), "label": f"{tid}:{row_lbl}"})
                            except ValueError:
                                pass
    return out


def _batch_check_openalex_retractions(
    all_dois: list[str],
    cache_dir: Path,
    from_cache: bool,
) -> dict[str, dict[str, Any]]:
    """Batch-query OpenAlex (40 DOIs per call) for is_retracted flags across all bibliography DOIs."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / "openalex_retracted_dois_batch.json"
    cached: dict[str, dict[str, Any]] = {}
    if dest.is_file():
        try:
            cached = json.loads(dest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            cached = {}

    if from_cache:
        return cached

    missing = [d for d in sorted(set(all_dois)) if d not in cached]
    chunk_size = 40
    for i in range(0, len(missing), chunk_size):
        chunk = missing[i : i + chunk_size]
        flt = "|".join(f"https://doi.org/{d}" for d in chunk)
        qs = urllib.parse.urlencode(
            {
                "filter": f"doi:{flt}",
                "per-page": "100",
                "select": "id,doi,title,publication_year,is_retracted",
            }
        )
        try:
            raw = _http_get(f"https://api.openalex.org/works?{qs}", timeout=25, retries=1)
            results = json.loads(raw.decode("utf-8")).get("results") or []
            for w in results:
                d_raw = str(w.get("doi") or "").lower().removeprefix("https://doi.org/").strip()
                if not d_raw:
                    continue
                cached[d_raw] = {
                    "checked": True,
                    "is_retracted": bool(w.get("is_retracted", False)),
                    "openalex_id": str(w.get("id") or ""),
                    "title": str(w.get("title") or ""),
                    "publication_year": w.get("publication_year"),
                }
        except Exception:
            continue
        time.sleep(0.12)

    dest.write_text(json.dumps(cached, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return cached


def _lookup_crossref_retraction_year(doi: str, cache_dir: Path, from_cache: bool) -> dict[str, Any]:
    """Fetch Crossref metadata to resolve exact retraction notice year/date for a retracted DOI."""
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", doi.lower())
    dest = cache_dir / f"crossref_ret_{safe}.json"
    if dest.is_file():
        try:
            return json.loads(dest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass
    if from_cache:
        return {"doi": doi, "retraction_year": None, "retraction_notice_doi": None}

    info: dict[str, Any] = {"doi": doi, "retraction_year": None, "retraction_notice_doi": None, "relation_types": []}
    try:
        raw = _http_get_browser_ua(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}", timeout=20, retries=1)
        msg = (json.loads(raw.decode("utf-8")).get("message") or {})
        # Check update-by / relation['is-retracted-by'] or title prefix
        rel = msg.get("relation") or {}
        for rk in ("is-retracted-by", "has-update"):
            items = rel.get(rk) or []
            for it in items:
                if isinstance(it, dict) and it.get("id"):
                    info["relation_types"].append(rk)
                    notice_doi = str(it["id"]).strip()
                    info["retraction_notice_doi"] = notice_doi
                    # Query notice DOI for exact date
                    try:
                        n_raw = _http_get_browser_ua(
                            f"https://api.crossref.org/works/{urllib.parse.quote(notice_doi, safe='')}",
                            timeout=15,
                            retries=1,
                        )
                        n_msg = (json.loads(n_raw.decode("utf-8")).get("message") or {})
                        for dk in ("published-print", "published-online", "issued", "created"):
                            parts = ((n_msg.get(dk) or {}).get("date-parts") or [[]])[0]
                            if parts and isinstance(parts[0], int):
                                info["retraction_year"] = int(parts[0])
                                info["retraction_date"] = "-".join(f"{int(x):02d}" for x in parts)
                                break
                    except Exception:
                        pass
                    if info["retraction_year"]:
                        break
            if info["retraction_year"]:
                break
        # Check assertion/update-to if the record itself is a retraction or carries updated-by
        if not info["retraction_year"]:
            for upd in msg.get("updated-by") or []:
                lbl = str(upd.get("label") or upd.get("type") or "").lower()
                if "retract" in lbl:
                    upd_d = (upd.get("updated") or {}).get("date-parts") or [[]]
                    if upd_d[0] and isinstance(upd_d[0][0], int):
                        info["retraction_year"] = int(upd_d[0][0])
                        info["retraction_notice_doi"] = str(upd.get("DOI") or "")
                        break
    except Exception:
        pass
    dest.write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return info


def _scan_single_audit(
    aud: dict[str, Any],
    cache_root: Path,
    fallback_cache_root: Path | None,
    from_cache: bool,
    scan_figures: bool,
) -> dict[str, Any]:
    wid = aud["work_id"]
    track = aud["track"]
    wm = aud["work_meta"]
    pub_year = wm.get("pub_year")
    try:
        pub_year_int = int(pub_year) if pub_year else 0
    except (TypeError, ValueError):
        pub_year_int = 0

    src = _find_cached_or_fetch_primary(aud, cache_root, fallback_cache_root, from_cache)
    xml_bytes = src["xml_bytes"]
    pdf_bytes = src["pdf_bytes"]
    import hashlib
    pins = {s.get("sha256") for s in aud["snapshot"].get("sources", [])}
    if xml_bytes and hashlib.sha256(xml_bytes).hexdigest() not in pins:
        xml_bytes = None
    if pdf_bytes and hashlib.sha256(pdf_bytes).hexdigest() not in pins:
        pdf_bytes = None
    pmcid = src["pmcid"]
    wcache: Path = src["wcache"]

    rec: dict[str, Any] = {
        "work_id": wid,
        "track": track,
        "title": str(wm.get("title") or wid),
        "journal_name": str(wm.get("journal_name") or ""),
        "pub_year": pub_year_int or None,
        "pmcid": pmcid or None,
        "prior_verdict": aud["overall_verdict"],
        "primary_source": "matched" if xml_bytes or pdf_bytes else "unavailable_or_changed",
        "detectors_with_surface": [],
        "confirmed_anomalies": [],
        "warnings_or_leads": [],
        "artifacts": {},
    }

    full_text = ""
    jats_meta: dict[str, Any] = {}
    xml_root: etree._Element | None = None
    if xml_bytes:
        try:
            jats_meta = extract_jats_editorial_metadata(xml_bytes)
            xml_root = etree.fromstring(xml_bytes, parser=etree.XMLParser(recover=True))
            full_text = " ".join(" ".join(xml_root.itertext()).replace("\u2212", "-").split())
        except Exception:
            full_text = ""
    elif pdf_bytes:
        try:
            pages = extract_pdf_pages_text(pdf_bytes)
            full_text = " ".join(pages)
        except Exception:
            full_text = ""

    # ---- Detector 1: Historical Registry & Timeline Diff ----
    non_emp = is_non_empirical_work(str(wm.get("title") or ""), str(wm.get("journal_name") or ""))
    nct_ids = [] if non_emp else sorted(set(src["nct_ids_snap"]) | set(jats_meta.get("nct_ids") or []) | set(NCT_RE.findall(full_text)))
    osf_ids = [] if non_emp else sorted(set(m.group(1) for m in OSF_REG_RE.finditer(full_text)))
    d1_res: dict[str, Any] = {"nct_ids": nct_ids, "osf_ids": osf_ids, "timelines": [], "wayback_snapshots": []}
    if nct_ids or osf_ids:
        rec["detectors_with_surface"].append("D1_registry_history")
        for nid in nct_ids[:3]:
            try:
                ct_path = wcache / f"{nid}.json"
                if from_cache and not ct_path.is_file():
                    continue
                if from_cache and hashlib.sha256(ct_path.read_bytes()).hexdigest() not in pins:
                    d1_res.setdefault("changed_sources",[]).append(nid)
                    continue
                ct_json = fetch_clinicaltrials_study(nid, wcache)
                tl = analyze_registry_timeline(ct_json, paper_received_date=str(jats_meta.get("received_date") or ""))
                d1_res["timelines"].append({"nct_id": nid, **tl})
                if tl.get("retrospective_registration_gt90d"):
                    rec["warnings_or_leads"].append(
                        {
                            "detector": "D1_registry_history",
                            "kind": "retrospective_registration_gt90d",
                            "nct_id": nid,
                            "retrospective_days": tl["retrospective_days"],
                            "start_date": tl["start_date"],
                            "first_submit_date": tl["study_first_submit_date"],
                        }
                    )
                if tl.get("post_completion_update_gt30d"):
                    rec["warnings_or_leads"].append(
                        {
                            "detector": "D1_registry_history",
                            "kind": "post_completion_registry_update",
                            "nct_id": nid,
                            "post_completion_update_days": tl["post_completion_update_days"],
                            "primary_completion_date": tl["primary_completion_date"],
                            "last_update_post_date": tl["last_update_post_date"],
                        }
                    )
                if not from_cache or (wcache / f"wayback_cdx_{nid}.json").is_file():
                    cutoff = str(tl.get("primary_completion_date") or jats_meta.get("received_date") or "")
                    wb = fetch_wayback_ctgov_precompletion(nid, cutoff_ymd=cutoff, cache_dir=wcache)
                    if wb.get("snapshot_count", 0) > 0:
                        d1_res["wayback_snapshots"].append(
                            {
                                "nct_id": nid,
                                "chosen_timestamp": wb.get("chosen_timestamp"),
                                "wayback_url": wb.get("wayback_url"),
                                "historical_enrollment": (wb.get("parsed") or {}).get("enrollment"),
                                "historical_primary_outcomes": (wb.get("parsed") or {}).get("primary_outcomes") or [],
                            }
                        )
                        cur_enr = ((ct_json.get("protocolSection") or {}).get("designModule") or {}).get("enrollmentInfo", {}).get("count")
                        hist_enr = (wb.get("parsed") or {}).get("enrollment")
                        if cur_enr and hist_enr and abs(1.0 - (float(cur_enr) / float(hist_enr))) > 0.25:
                            rec["warnings_or_leads"].append(
                                {
                                    "detector": "D1_registry_history",
                                    "kind": "wayback_historical_enrollment_shift",
                                    "nct_id": nid,
                                    "historical_enrollment": hist_enr,
                                    "current_enrollment": cur_enr,
                                    "wayback_url": wb.get("wayback_url"),
                                }
                            )
            except Exception:
                continue
        for oid in osf_ids[:2]:
            try:
                if not from_cache or (wcache / f"blob_osf_reg_{oid}.bin").is_file():
                    osf_m = fetch_osf_registration_metadata(oid, wcache)
                    d1_res.setdefault("osf_registrations", []).append(osf_m)
            except Exception:
                continue
    rec["artifacts"]["D1_registry_history"] = d1_res

    # ---- PMC Media Manifest (shared by D2, D4, D5, D6) ----
    media_manifest: dict[str, Any] = {"figures": [], "supplements": []}
    if pmcid:
        mm_path = wcache / f"{pmcid}_media_manifest.json"
        if mm_path.is_file() or not from_cache:
            try:
                media_manifest = fetch_pmc_media_manifest(pmcid, wcache)
            except Exception:
                media_manifest = {"figures": [], "supplements": []}

    # ---- Detector 2: Deposited Spreadsheet & Microdata Forensics ----
    deposit_urls = sorted(set(jats_meta.get("data_deposit_urls") or []) | set(DATA_DEPOSIT_RE.findall(full_text)))
    tabular_supps = [
        s for s in (media_manifest.get("supplements") or [])
        if str(s.get("ext") or "").lower() in (".xlsx", ".csv", ".tsv")
    ]
    d2_res: dict[str, Any] = {
        "deposit_urls": deposit_urls[:8],
        "tabular_supplements_found": len(tabular_supps),
        "files_analyzed": [],
    }
    if deposit_urls or tabular_supps:
        rec["detectors_with_surface"].append("D2_spreadsheet_forensics")
        for idx_s, supp in enumerate(tabular_supps[:3]):
            sid_s = f"{wid}_supp_tab_{idx_s}"
            try:
                if from_cache:
                    cands = list(wcache.glob(f"blob_{sid_s}.*"))
                    if not cands:
                        continue
                    raw_s = cands[0].read_bytes()
                else:
                    raw_s, _, _ = fetch_public_url_blob(supp["url"], wcache, source_id=sid_s, max_bytes=15_000_000)
                frep = verify_spreadsheet_forensics(raw_s, filename=supp["filename"])
                d2_res["files_analyzed"].append(
                    {
                        "filename": supp["filename"],
                        "url": supp["url"],
                        "verdict_code": frep["verdict_code"],
                        "formula_overrides": len(((frep.get("xlsx_xml_report") or {}).get("formula_overrides") or [])),
                        "precision_anomalies": len(((frep.get("xlsx_xml_report") or {}).get("precision_anomalies") or [])),
                        "cloned_row_pairs": sum(len(m.get("cloned_or_offset_row_pairs") or []) for m in (frep.get("microdata_reports") or [])),
                        "heaping_flags": sum(len(m.get("terminal_digit_heaping_divergences") or []) for m in (frep.get("microdata_reports") or [])),
                        "corr_collapses": sum(len(m.get("single_arm_correlation_collapses") or []) for m in (frep.get("microdata_reports") or [])),
                    }
                )
                if frep["verdict_code"] != "REPRODUCED_CLEAN":
                    rec["warnings_or_leads"].append(
                        {
                            "detector": "D2_spreadsheet_forensics",
                            "kind": "spreadsheet_or_microdata_anomaly",
                            "filename": supp["filename"],
                            "url": supp["url"],
                            "summary": d2_res["files_analyzed"][-1],
                        }
                    )
            except Exception:
                continue
    rec["artifacts"]["D2_spreadsheet_forensics"] = d2_res

    # ---- Detector 3: Correlation-Matrix PSD & OLS Surface ----
    d3_res: dict[str, Any] = {"matrices_extracted": 0, "results": []}
    if xml_bytes:
        corr_mats = extract_jats_correlation_matrices(xml_bytes)
        d3_res["matrices_extracted"] = len(corr_mats)
        if corr_mats:
            rec["detectors_with_surface"].append("D3_correlation_matrix")
            for cm in corr_mats:
                try:
                    psd = verify_correlation_matrix_psd(cm["corr_matrix"], decimals=cm["decimals"], labels=cm["variables"])
                    d3_res["results"].append(
                        {
                            "table_id": cm["table_id"],
                            "label": cm["label"],
                            "dimension": cm["dimension"],
                            "decimals": cm["decimals"],
                            "min_eigenvalue_raw": psd["min_eigenvalue_raw"],
                            "min_linf_perturbation_to_psd": psd["min_linf_perturbation_to_psd"],
                            "impossible_3x3_count": len(psd["impossible_3x3_triples"]),
                            "verdict_code": psd["verdict_code"],
                        }
                    )
                    if psd["verdict_code"] != "REPRODUCED_CLEAN":
                        rec["warnings_or_leads"].append(
                            {
                                "detector": "D3_correlation_matrix",
                                "kind": "non_psd_correlation_matrix",
                                "table_id": cm["table_id"],
                                "label": cm["label"],
                                "dimension": cm["dimension"],
                                "min_eigenvalue_raw": psd["min_eigenvalue_raw"],
                                "min_linf_perturbation_to_psd": psd["min_linf_perturbation_to_psd"],
                                "impossible_3x3_triples": psd["impossible_3x3_triples"][:3],
                            }
                        )
                except Exception:
                    continue
    rec["artifacts"]["D3_correlation_matrix"] = d3_res

    # ---- Detector 4: Supplement Extraction & Denominator Conservation ----
    all_supps = media_manifest.get("supplements") or []
    d4_res: dict[str, Any] = {"supplements_found": len(all_supps), "supplements_parsed": []}
    if all_supps:
        rec["detectors_with_surface"].append("D4_supplement_conservation")
        for idx_s, supp in enumerate(all_supps[:2]):
            if str(supp.get("ext") or "").lower() not in (".pdf", ".docx", ".xlsx", ".csv", ".tsv"):
                continue
            sid_s = f"{wid}_supp_doc_{idx_s}"
            try:
                if from_cache:
                    cands = list(wcache.glob(f"blob_{sid_s}.*"))
                    if not cands:
                        continue
                    raw_s = cands[0].read_bytes()
                else:
                    raw_s, _, _ = fetch_public_url_blob(supp["url"], wcache, source_id=sid_s, max_bytes=12_000_000)
                ext_s = extract_supplement_text_and_tables(raw_s, supp["filename"])
                d4_res["supplements_parsed"].append(
                    {
                        "filename": supp["filename"],
                        "url": supp["url"],
                        "text_length": ext_s["text_length"],
                        "table_count": ext_s["table_count"],
                        "n_mentions_count": len(ext_s["n_mentions"]),
                        "n_mentions_sample": ext_s["n_mentions"][:10],
                    }
                )
            except Exception:
                continue
    rec["artifacts"]["D4_supplement_conservation"] = d4_res

    # ---- Detector 5 (Per-Paper Piece): Summary Tuples & PMC Figure Clone Scan ----
    mean_sd_tuples = _extract_mean_sd_tuples_from_xml(xml_bytes) if xml_bytes else []
    fig_blobs = media_manifest.get("figures") or []
    d5_res: dict[str, Any] = {
        "mean_sd_tuples_extracted": len(mean_sd_tuples),
        "figure_blobs_found": len(fig_blobs),
        "figures_scanned": 0,
        "subpanels_segmented": 0,
        "intra_paper_duplications": [],
    }
    if mean_sd_tuples or fig_blobs:
        rec["detectors_with_surface"].append("D5_portfolio_and_figures")
    if scan_figures and fig_blobs:
        # Prefer high-res non-thumbnail HTML figures (skip small icons)
        cand_figs = [f for f in fig_blobs if not f["filename"].lower().startswith(("icon", "logo"))]
        img_paths: list[Path] = []
        for idx_f, fg in enumerate(cand_figs[:4]):
            sid_f = f"{wid}_fig_{idx_f}"
            try:
                if from_cache:
                    cands = list(wcache.glob(f"blob_{sid_f}.*"))
                    if cands:
                        img_paths.append(cands[0])
                else:
                    _, fp, _ = fetch_public_url_blob(fg["url"], wcache, source_id=sid_f, max_bytes=10_000_000)
                    img_paths.append(fp)
            except Exception:
                continue
        if img_paths:
            try:
                fscan = scan_pmc_figure_set(img_paths, hamming_threshold=8, ssim_threshold=0.86, min_inliers=14)
                d5_res["figures_scanned"] = fscan["images_scanned"]
                d5_res["subpanels_segmented"] = fscan["subpanels_segmented"]
                d5_res["intra_paper_duplications"] = fscan["confirmed_duplications"]
                if fscan["confirmed_duplications"]:
                    rec["warnings_or_leads"].append(
                        {
                            "detector": "D5_portfolio_and_figures",
                            "kind": "intra_paper_figure_subpanel_match",
                            "matches": fscan["confirmed_duplications"][:3],
                        }
                    )
            except Exception:
                pass
    rec["artifacts"]["D5_portfolio_and_figures"] = d5_res
    rec["_mean_sd_tuples"] = mean_sd_tuples

    # ---- Detector 6: Vector / Plot Geometry Surface ----
    d6_res: dict[str, Any] = {"plot_captions_detected": 0, "pdf_vector_rects": 0, "caption_sd_sem_conflict": False}
    if xml_root is not None:
        caps = [" ".join(c.itertext()).strip() for c in xml_root.xpath(".//fig/caption")]
        plot_caps = [c for c in caps if PLOT_CAPTION_RE.search(c)]
        d6_res["plot_captions_detected"] = len(plot_caps)
        if plot_caps:
            rec["detectors_with_surface"].append("D6_plot_geometry")
            has_sd = any(re.search(r"\b(?:SD|S\.D\.|standard\s+deviation)\b", c) for c in plot_caps)
            has_sem = any(re.search(r"\b(?:SEM|S\.E\.M\.|standard\s+error)\b", c) for c in plot_caps)
            # Check if a single caption simultaneously defines error bars as both SD and SEM inconsistently
            for c in plot_caps:
                if re.search(r"error\s+bars?\s+(?:represent|show|indicate)\s+(?:mean\s*[±\+/-]+\s*)?SD", c, re.I) and re.search(
                    r"error\s+bars?\s+(?:represent|show|indicate)\s+(?:mean\s*[±\+/-]+\s*)?SEM", c, re.I
                ):
                    d6_res["caption_sd_sem_conflict"] = True
            d6_res["has_sd_and_sem_captions"] = bool(has_sd and has_sem)
    elif pdf_bytes:
        try:
            vec = extract_pdf_or_svg_vector_bars(pdf_bytes)
            d6_res["pdf_vector_rects"] = int(vec.get("rect_count") or 0)
            if d6_res["pdf_vector_rects"] > 0:
                rec["detectors_with_surface"].append("D6_plot_geometry")
        except Exception:
            pass
    rec["artifacts"]["D6_plot_geometry"] = d6_res

    # ---- Detector 7: Expanded FundRef + ORCID Portfolio COI + CMS Open Payments + Patents ----
    coi_text = extract_coi_section_text(xml_bytes) if xml_bytes else ""
    no_coi_match = NO_COI_RE.search(coi_text or full_text)
    d7_res: dict[str, Any] = {
        "no_coi_declared": bool(no_coi_match),
        "expanded_fundref_hits": [],
        "orcid_coi_leads": [],
        "cms_open_payments_leads": [],
        "patent_leads": [],
    }
    if no_coi_match or xml_bytes:
        rec["detectors_with_surface"].append("D7_public_coi_payments_patents")
    if xml_bytes and no_coi_match:
        # 7a. Expanded 26-funder FundRef check
        funding_blob = " | ".join(
            " ".join(fg.itertext()) for fg in xml_root.xpath(".//funding-group")
        ) if xml_root is not None else ""
        for fid, meta in KNOWN_INDUSTRY_FUNDREF_PARENTS.items():
            if fid.lower() in funding_blob.lower() or meta["funder_name"].lower() in funding_blob.lower():
                parent = meta["corporate_parent"]
                if parent.lower() not in (coi_text or "").lower():
                    d7_res["expanded_fundref_hits"].append({"fundref_id": fid, **meta})
                    rec["warnings_or_leads"].append(
                        {
                            "detector": "D7_public_coi_payments_patents",
                            "kind": "expanded_fundref_no_coi_mismatch",
                            "fundref_id": fid,
                            "funder_name": meta["funder_name"],
                            "corporate_parent": parent,
                        }
                    )

        # 7b. ORCID portfolio COI diffing across sibling PMC papers (+/- 3 years)
        orcids = [str(a.get("orcid") or "").strip() for a in (wm.get("authors") or []) if a.get("orcid")]
        if orcids and pmcid:
            # First and last author ORCIDs (highest leverage)
            pick_orcids = list(dict.fromkeys([orcids[0], orcids[-1]]))
            if not from_cache or any((cache_root / "_orcid_coi" / f"orcid_coi_{o}.json").is_file() for o in pick_orcids):
                o_leads = scan_orcid_portfolio_coi(
                    pick_orcids,
                    target_pmcid=pmcid,
                    target_pub_year=pub_year_int or None,
                    cache_dir=cache_root / "_orcid_coi",
                    max_orcids=2,
                    max_works_per_orcid=3,
                )
                d7_res["orcid_coi_leads"] = o_leads
                if o_leads:
                    rec["warnings_or_leads"].append(
                        {
                            "detector": "D7_public_coi_payments_patents",
                            "kind": "orcid_sibling_coi_disclosure_omitted",
                            "count": len(o_leads),
                            "sample": o_leads[:2],
                        }
                    )

        # 7c. U.S. physician CMS Open Payments lookup for clinical/medical tracks declaring no COI
        if track in ("clinical-trials", "preclinical-bio", "alzheimers-neuro", "nutrition-epi") and xml_root is not None:
            st_hint = _extract_us_state_from_affs(xml_root)
            if st_hint:
                authors_list = wm.get("authors") or []
                cand_auths = list(dict.fromkeys([a.get("name", "") for a in (authors_list[:1] + authors_list[-1:]) if a.get("name")]))
                for aname in cand_auths:
                    parts = aname.strip().split()
                    if len(parts) >= 2:
                        cms_res = lookup_us_physician_cms_payments(
                            parts[0], parts[-1], st_hint, pub_year_int or None, cache_dir=cache_root / "_cms"
                        ) if (not from_cache or (cache_root / "_cms" / f"npi_{re.sub(r'[^a-z-]+', '', parts[0].lower())}_{re.sub(r'[^a-z-]+', '', parts[-1].lower())}_{st_hint.lower()}.json").is_file()) else None
                        if cms_res and cms_res.get("total_usd_all_manufacturers", 0.0) >= 5000.0:
                            d7_res["cms_open_payments_leads"].append(cms_res)
                            rec["warnings_or_leads"].append(
                                {
                                    "detector": "D7_public_coi_payments_patents",
                                    "kind": "cms_open_payments_gt5k_with_no_coi",
                                    "author": cms_res["name"],
                                    "npi": cms_res["npi"],
                                    "total_usd": cms_res["total_usd_all_manufacturers"],
                                    "top_manufacturers": cms_res["top_manufacturers"][:3],
                                }
                            )

        # 7d. Google Patents inventor search for interventional clinical/preclinical/ml papers declaring no COI
        if track in ("clinical-trials", "preclinical-bio", "alzheimers-neuro", "ml-compbio"):
            authors_list = wm.get("authors") or []
            title_words = [
                w for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{4,}", str(wm.get("title") or ""))
                if w.lower() not in {"randomized", "clinical", "trial", "study", "patients", "using", "based", "analysis", "effects", "effect", "placebo", "controlled", "double", "blind", "phase", "treatment", "therapy", "outcomes", "model", "learning", "prediction", "classification"}
            ]
            if authors_list and title_words:
                senior_name = str(authors_list[-1].get("name") or "")
                kw_phrase = " ".join(title_words[:2])
                if senior_name and kw_phrase and not from_cache:
                    pats = search_google_patents_inventor(senior_name, kw_phrase, cache_dir=cache_root / "_patents")
                    # Keep only patents whose priority/filing date predates publication year
                    pre_pats = [
                        p for p in pats
                        if p.get("priority_date") and pub_year_int and p["priority_date"][:4].isdigit() and int(p["priority_date"][:4]) <= pub_year_int
                    ]
                    if pre_pats:
                        d7_res["patent_leads"] = pre_pats[:3]
                        rec["warnings_or_leads"].append(
                            {
                                "detector": "D7_public_coi_payments_patents",
                                "kind": "patent_inventor_match_with_no_coi",
                                "author": senior_name,
                                "keywords": kw_phrase,
                                "patents": pre_pats[:2],
                            }
                        )
    rec["artifacts"]["D7_public_coi_payments_patents"] = d7_res

    # ---- Detector 8 (Per-Paper Extraction): Ref DOIs, In-Text Citation Sequence & Table Skeletons ----
    ref_dois = extract_jats_reference_dois(xml_bytes) if xml_bytes else []
    if not ref_dois and full_text:
        seen_d = set()
        for m in DOI_RE.finditer(full_text):
            d_clean = m.group(0).rstrip(".,;:)").lower()
            if d_clean not in seen_d and d_clean != str(wm.get("doi") or "").lower():
                seen_d.add(d_clean)
                ref_dois.append({"ref_id": "", "doi": d_clean, "text": ""})
    cite_order = extract_jats_in_text_citation_order(xml_bytes) if xml_bytes else []
    table_skels = extract_jats_table_skeletons(xml_bytes) if xml_bytes else []
    if ref_dois or table_skels:
        rec["detectors_with_surface"].append("D8_structural_isomorphism")
    rec["_ref_dois"] = ref_dois
    rec["_cite_order"] = cite_order
    rec["_table_skels"] = table_skels
    rec["artifacts"]["D8_structural_isomorphism"] = {
        "reference_dois_extracted": len(ref_dois),
        "in_text_citations_ordered": len(cite_order),
        "table_skeletons_extracted": len(table_skels),
        "retracted_citations_pre_pub": [],
        "retracted_citations_post_pub": [],
        "citation_sequence_overlaps": [],
        "table_skeleton_clones": [],
    }

    # Fold verified concealment-detector checks already confirmed in proof.json into confirmed_anomalies
    check_to_detector = {
        "registry_diff": "D1_registry_history",
        "spreadsheet_forensics": "D2_spreadsheet_forensics",
        "correlation_matrix_forensics": "D3_correlation_matrix",
        "supplement_conservation": "D4_supplement_conservation",
        "portfolio_reuse": "D5_portfolio_and_figures",
        "subpanel_duplication": "D5_portfolio_and_figures",
        "plot_geometry": "D6_plot_geometry",
        "funding_coi": "D7_public_coi_payments_patents",
        "structural_isomorphism": "D8_structural_isomorphism",
    }
    for chk in aud["proof"].get("checks") or []:
        ctype = str(chk.get("check_type") or "").strip().lower()
        cv = str(chk.get("claimed_verdict") or "").strip()
        det_k = check_to_detector.get(ctype)
        if det_k and cv and cv != "REPRODUCED_CLEAN":
            if det_k not in rec["detectors_with_surface"]:
                rec["detectors_with_surface"].append(det_k)
            rec["confirmed_anomalies"].append(
                {
                    "detector": det_k,
                    "check_id": str(chk.get("id") or ""),
                    "check_type": ctype,
                    "verdict_code": cv,
                    "summary": str(chk.get("counterfactual_summary") or "")[:240],
                }
            )
    return rec


def run_retro_scan(
    root: Path,
    workers: int = 4,
    from_cache: bool = False,
    scan_figures: bool = True,
    incremental: bool = False,
) -> dict[str, Any]:
    audits = _load_completed_audits(root)
    cache_root = root / ".desk" / "cache"
    cache_root.mkdir(parents=True, exist_ok=True)
    # Read-only fallback cache in main checkout if running in a sibling worktree
    main_checkout = root.parent / "academic-audit" / ".desk" / "cache"
    fallback_cache = main_checkout if (main_checkout.is_dir() and main_checkout.resolve() != (root / ".desk" / "cache").resolve()) else None

    prev_summary: dict[str, Any] = {}
    reused_records: list[dict[str, Any]] = []
    audits_to_scan = audits
    if incremental:
        prev_json_path = root / "docs" / "data" / "concealment_retro_scan.json"
        if prev_json_path.is_file():
            try:
                prev_summary = json.loads(prev_json_path.read_text(encoding="utf-8"))
                prev_by_id = {
                    str(r.get("work_id") or ""): r
                    for r in (prev_summary.get("audits") or [])
                    if isinstance(r, dict) and r.get("work_id")
                }
                audits_to_scan = []
                for aud in audits:
                    wid = aud["work_id"]
                    if wid in prev_by_id:
                        reused_records.append(prev_by_id[wid])
                    else:
                        audits_to_scan.append(aud)
            except (OSError, json.JSONDecodeError):
                prev_summary = {}
                reused_records = []
                audits_to_scan = audits

    print(
        f"Starting 8-detector concealment retro-scan across {len(audits)} completed audits "
        f"(scanning={len(audits_to_scan)}, reused={len(reused_records)}, workers={workers}, from_cache={from_cache})..."
    )
    records: list[dict[str, Any]] = []
    if audits_to_scan:
        with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
            futs = {
                ex.submit(_scan_single_audit, aud, cache_root, fallback_cache, from_cache, scan_figures): aud["work_id"]
                for aud in audits_to_scan
            }
            done = 0
            for fut in as_completed(futs):
                wid = futs[fut]
                try:
                    rec = fut.result()
                    records.append(rec)
                except Exception as exc:
                    print(f"  [WARN] {wid} failed per-paper scan: {exc}")
                done += 1
                if done % 20 == 0 or done == len(audits_to_scan):
                    print(f"  Per-paper pass: {done}/{len(audits_to_scan)} audits scanned")

    records.sort(key=lambda r: r["work_id"])

    # ---- Cross-Corpus Pass A (Detector 8): Batch OpenAlex Retracted-Citation Dependency Check ----
    all_cited_dois: list[str] = []
    for rec in records:
        own_doi = ""
        for r in rec.get("_ref_dois") or []:
            all_cited_dois.append(r["doi"])
    print(f"Batch-checking {len(set(all_cited_dois))} unique bibliography DOIs against OpenAlex is_retracted...")
    oa_ret_map = _batch_check_openalex_retractions(all_cited_dois, cache_root / "_retraction", from_cache=from_cache)
    # Exact original-paper DOI join with Crossref's Retraction Watch distribution.
    rw = root / ".desk" / "retractions" / "retraction_watch.csv"
    matched = {}
    cited = set(all_cited_dois)
    if rw.is_file():
        with rw.open(encoding="utf-8-sig",newline="") as stream:
            for entry in csv.DictReader(stream):
                doi = entry["OriginalPaperDOI"].strip().lower()
                if doi not in cited or entry["RetractionNature"].lower() != "retraction":
                    continue
                def year(text):
                    m = re.search(r"\b(19|20)\d{2}\b",text)
                    return int(m[0]) if m else None
                matched[doi] = {"retraction_year":year(entry["RetractionDate"]),
                                "retraction_notice_doi":entry["RetractionDOI"].lower()}
                oa_ret_map[doi] = {"is_retracted":True,"title":entry["Title"],
                                   "publication_year":year(entry["OriginalPaperDate"])}
    checked_count = len(cited) if rw.is_file() else len(cited.intersection(oa_ret_map))
    retracted_dois_global = {d for d, v in oa_ret_map.items() if d in cited and v.get("is_retracted")}
    print(f"  Found {len(retracted_dois_global)} retracted DOI(s) cited across the archive; resolving Crossref retraction dates...")

    crossref_ret_info: dict[str, dict[str, Any]] = {}
    for d in sorted(retracted_dois_global):
        crossref_ret_info[d] = matched.get(d) or _lookup_crossref_retraction_year(d, cache_root / "_retraction", from_cache=from_cache)

    for rec in records:
        pub_y = int(rec.get("pub_year") or 0)
        d8 = rec["artifacts"]["D8_structural_isomorphism"]
        seen_ret_for_work: set[str] = set()
        for ref in rec.get("_ref_dois") or []:
            d = ref["doi"]
            if d in retracted_dois_global and d not in seen_ret_for_work:
                seen_ret_for_work.add(d)
                oa_info = oa_ret_map[d]
                cr_info = crossref_ret_info.get(d) or {}
                ret_year = cr_info.get("retraction_year")
                canon_obj = {
                    "doi": f"https://doi.org/{d}",
                    "title": oa_info.get("title") or "",
                    "publication_year": oa_info.get("publication_year"),
                    "is_retracted": True,
                }
                vres = verify_retracted_citation_dependency(
                    cited_entry_quote=ref.get("text") or d,
                    cited_doi=d,
                    canonical_retraction_obj=canon_obj,
                    target_pub_year=pub_y,
                    retraction_notice_year=ret_year,
                )
                hit_entry = {
                    "cited_doi": d,
                    "cited_title": oa_info.get("title") or "",
                    "cited_pub_year": oa_info.get("publication_year"),
                    "retraction_year": ret_year,
                    "retraction_notice_doi": cr_info.get("retraction_notice_doi"),
                    "retraction_disclosed": vres["retraction_disclosed_in_quote_or_context"],
                    "ref_id": ref.get("ref_id") or "",
                    "ref_excerpt": (ref.get("text") or "")[:240],
                    "verdict_code": vres["verdict_code"],
                }
                if vres["verdict_code"] == "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY":
                    d8["retracted_citations_pre_pub"].append(hit_entry)
                    rec["warnings_or_leads"].append(
                        {
                            "kind": "verify_influence_and_date",
                            "detector": "D8_structural_isomorphism",
                            "verdict_code": "UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY",
                            **hit_entry,
                        }
                    )
                else:
                    d8["retracted_citations_post_pub"].append(hit_entry)
                    rec["warnings_or_leads"].append(
                        {
                            "detector": "D8_structural_isomorphism",
                            "kind": "retracted_citation_post_pub_or_unknown_date",
                            **hit_entry,
                        }
                    )

    # ---- Cross-Corpus Pass B (Detector 5): Cross-Paper (mean, SD) Tuple Reuse Across All Audits ----
    tuple_recs = [r for r in records if len(r.get("_mean_sd_tuples") or []) >= 4]
    # Only pairs sharing at least five possible SD matches can meet the kernel cutoff.
    # The extractor requires two decimal places, so the maximum SD tolerance is <0.001.
    for rec in tuple_recs:
        from collections import Counter
        rec["_bins"] = Counter(int(x["sd"]*1000) for x in rec["_mean_sd_tuples"])
        rec["_near"] = {b+i for b in rec["_bins"] for i in (-1,0,1)}
    for i in range(len(tuple_recs)):
        for j in range(i + 1, len(tuple_recs)):
            ra, rb = tuple_recs[i], tuple_recs[j]
            # Skip duplicate-title co-publications
            if ra["title"][:40].lower() == rb["title"][:40].lower():
                continue
            if sum(ra["_bins"][b] for b in ra["_bins"].keys() & rb["_near"]) < 5:
                continue
            res = verify_cross_paper_summary_reuse(
                ra["_mean_sd_tuples"],
                rb["_mean_sd_tuples"],
                paper_a_id=ra["work_id"],
                paper_b_id=rb["work_id"],
                disjoint_cohorts_verified=True,
                min_matched_tuples=5,
            )
            if res["verdict_code"] == "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY":
                lead = {
                    "detector": "D5_portfolio_and_figures",
                    "kind": "cross_paper_mean_sd_tuple_reuse",
                    "other_work_id": rb["work_id"],
                    "matched_unique_tuples": res["matched_unique_tuples"],
                    "mean_shift": res["best_constant_mean_shift"],
                    "poisson_collision_p": res["poisson_collision_p"],
                }
                ra["warnings_or_leads"].append(lead)
                rb["warnings_or_leads"].append({**lead, "other_work_id": ra["work_id"]})

    # ---- Cross-Corpus Pass C (Detector 8): Cross-Paper Citation-Sequence & Table-Skeleton Clones ----
    from forensics.structural_isomorphism import _norm_stub
    for rec in records:
        rec["_dois"] = set(rec.get("_cite_order") or [])
        for sk in rec.get("_table_skels") or []:
            sk["_labels"] = {_norm_stub(x) for x in sk["row_labels"]}
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            ra, rb = records[i], records[j]
            if ra["title"][:40].lower() == rb["title"][:40].lower():
                continue
            ca, cb = ra.get("_cite_order") or [], rb.get("_cite_order") or []
            if len(ca) >= 7 and len(cb) >= 7:
                ya, yb = int(ra.get("pub_year") or 0), int(rb.get("pub_year") or 0)
                if ya and yb and ya != yb:
                    newer, older = (ra, rb) if ya > yb else (rb, ra)
                    n_seq, o_seq = (ca, cb) if ya > yb else (cb, ca)
                    if len(ra["_dois"] & rb["_dois"]) >= 7:
                        sres = verify_citation_sequence_isomorphism(
                            target_cited_sequence=n_seq,
                            prior_cited_sequence=o_seq,
                            target_pub_year=int(newer["pub_year"]),
                            prior_pub_year=int(older["pub_year"]),
                            shared_authors=[],
                            prior_work_cited_in_target=False,
                        )
                        if sres["verdict_code"] == "CITATION_SEQUENCE_PARAPHRASE_OVERLAP":
                            newer["artifacts"]["D8_structural_isomorphism"]["citation_sequence_overlaps"].append(
                                {"prior_work_id": older["work_id"], "lcs_length": sres["lcs_length"], "window_ratio": sres["local_window_ratio"]}
                            )
                            newer["warnings_or_leads"].append(
                                {
                                    "detector": "D8_structural_isomorphism",
                                    "kind": "cross_corpus_citation_sequence_overlap",
                                    "prior_work_id": older["work_id"],
                                    "lcs_length": sres["lcs_length"],
                                    "window_ratio": sres["local_window_ratio"],
                                }
                            )
            # Table skeleton comparison
            for ska in ra.get("_table_skels") or []:
                for skb in rb.get("_table_skels") or []:
                    if len(ska["_labels"] & skb["_labels"]) >= 12:
                        tres = verify_table_skeleton_clone(
                            ska["row_labels"],
                            skb["row_labels"],
                            ska["cell_ratios"][: min(len(ska["cell_ratios"]), len(skb["cell_ratios"]))],
                            skb["cell_ratios"][: min(len(ska["cell_ratios"]), len(skb["cell_ratios"]))],
                        )
                        if tres["verdict_code"] == "TABLE_SKELETON_TEMPLATE_CLONE":
                            ra["artifacts"]["D8_structural_isomorphism"]["table_skeleton_clones"].append(
                                {"other_work_id": rb["work_id"], "table_a": ska["label"], "table_b": skb["label"]}
                            )
                            ra["warnings_or_leads"].append(
                                {
                                    "detector": "D8_structural_isomorphism",
                                    "kind": "table_skeleton_clone",
                                    "other_work_id": rb["work_id"],
                                    "table_a": ska["label"],
                                    "table_b": skb["label"],
                                }
                            )

    if reused_records:
        records = sorted(records + reused_records, key=lambda r: r["work_id"])

    # Strip internal scratch fields before serializing
    detector_meta = [
        ("D1_registry_history", "1. Historical registry & timeline diffing"),
        ("D2_spreadsheet_forensics", "2. Deposited spreadsheet & .xlsx XML forensics"),
        ("D3_correlation_matrix", "3. Correlation-matrix PSD & OLS reconstruction"),
        ("D4_supplement_conservation", "4. Supplement conservation & covariate suppression"),
        ("D5_portfolio_and_figures", "5. Portfolio summary reuse, meta-Carlisle & D4 figure clones"),
        ("D6_plot_geometry", "6. Vector bar-chart & dot-plot geometry"),
        ("D7_public_coi_payments_patents", "7. Expanded FundRef, ORCID COI, CMS Open Payments & patents"),
        ("D8_structural_isomorphism", "8. Retracted-citation dependency, citation-sequence & table skeletons"),
    ]
    det_rollup: list[dict[str, Any]] = []
    for row in records:
        row["detector_status"] = {
            dk: ("screen_signal" if any(a.get("detector")==dk for a in row["confirmed_anomalies"]+row["warnings_or_leads"])
                 else "surface_identified" if dk in row["detectors_with_surface"] else "no_surface_or_unavailable")
            for dk,_ in detector_meta
        }
    for dk, dname in detector_meta:
        surf = sum(1 for r in records if dk in r["detectors_with_surface"])
        conf = sum(1 for r in records if any(c.get("detector") == dk for c in r["confirmed_anomalies"]))
        leads_c = sum(1 for r in records if any(w.get("detector") == dk for w in r["warnings_or_leads"]))
        det_rollup.append(
            {
                "id": dk,
                "name": dname,
                "audits_scanned": len(records),
                "audits_with_surface": surf,
                "confirmed_anomalies": conf,
                "leads_or_warnings": leads_c,
            }
        )

    clean_records: list[dict[str, Any]] = []
    for r in records:
        for sk in r.get("_table_skels") or []:
            sk.pop("_labels",None)
        r_clean = {k: v for k, v in r.items() if not k.startswith("_")}
        clean_records.append(r_clean)

    prev_dois_checked = int(prev_summary.get("unique_bibliography_dois_checked") or 0) if reused_records else 0
    prev_ret_dois = int(prev_summary.get("retracted_bibliography_dois_found") or 0) if reused_records else 0
    all_ret_dois_merged: set[str] = set(retracted_dois_global)
    for r in clean_records:
        d8_art = (r.get("artifacts") or {}).get("D8_structural_isomorphism") or {}
        for item in (d8_art.get("retracted_citations_pre_pub") or []) + (d8_art.get("retracted_citations_post_or_disclosed") or []):
            cd = str(item.get("cited_doi") or "").strip().lower()
            if cd:
                all_ret_dois_merged.add(cd)

    summary = {
        "schema": "academic-audit-concealment-retro-scan.v1",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "audits_scanned": len(clean_records),
        "audits_upgraded_or_confirmed": sum(1 for r in clean_records if r["confirmed_anomalies"]),
        "audits_with_leads_or_warnings": sum(1 for r in clean_records if r["warnings_or_leads"]),
        "unique_bibliography_dois_checked": checked_count,
        "bibliography_dois_identified": len(cited),
        "bibliography_source": "Crossref Retraction Watch, original DOI" if rw.is_file() else "OpenAlex cache",
        "bibliography_sha256": __import__("hashlib").sha256(rw.read_bytes()).hexdigest() if rw.is_file() else None,
        "retracted_bibliography_dois_found": max(prev_ret_dois, len(all_ret_dois_merged)),
        "detectors": det_rollup,
        "audits": clean_records,
    }

    data_dir = root / "docs" / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    json_path = data_dir / "concealment_retro_scan.json"
    csv_path = data_dir / "concealment_retro_scan.csv"
    json_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(
            [
                "work_id",
                "track",
                "prior_verdict",
                "post_scan_verdict",
                "detectors_with_surface",
                "confirmed_anomalies_count",
                "warnings_or_leads_count",
                "details_summary",
            ]
        )
        for r in clean_records:
            post_v = "REVIEW_REQUIRED" if r["confirmed_anomalies"] else r["prior_verdict"]
            parts: list[str] = []
            for c in r["confirmed_anomalies"]:
                parts.append(f"SCREEN:{c.get('verdict_code') or c.get('detector')}")
            for ld in r["warnings_or_leads"][:5]:
                parts.append(f"LEAD:{ld.get('kind')}")
            w.writerow(
                [
                    r["work_id"],
                    r["track"],
                    r["prior_verdict"],
                    post_v,
                    ";".join(r["detectors_with_surface"]),
                    len(r["confirmed_anomalies"]),
                    len(r["warnings_or_leads"]),
                    " | ".join(parts),
                ]
            )

    print("\n=== 8-Detector Concealment Retro-Scan Summary ===")
    for d in det_rollup:
        print(
            f"  {d['name']:<62} | surface={d['audits_with_surface']:>3}/{d['audits_scanned']} "
            f"| confirmed={d['confirmed_anomalies']:>2} | leads={d['leads_or_warnings']:>2}"
        )
    print(f"Wrote {json_path} and {csv_path}")
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run all 8 concealment detectors across all completed audits.")
    parser.add_argument("--root", default=str(ROOT), help="Repository root")
    parser.add_argument("--workers", type=int, default=4, help="Concurrent worker threads")
    parser.add_argument("--from-cache", action="store_true", help="Reuse cached downloads only (no network)")
    parser.add_argument("--skip-figures", action="store_true", help="Skip figure blob downloads/scans")
    parser.add_argument("--incremental", action="store_true", help="Reuse prior records in concealment_retro_scan.json and scan only new audits")
    args = parser.parse_args(argv)
    run_retro_scan(
        Path(args.root),
        workers=args.workers,
        from_cache=args.from_cache,
        scan_figures=not args.skip_figures,
        incremental=args.incremental,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
