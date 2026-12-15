#!/usr/bin/env python3
"""Deterministic ClinicalTrials.gov APIv2, historical Wayback/OSF snapshot, and timeline alignment verifier."""
from __future__ import annotations

from datetime import date
import json
from pathlib import Path
import re
from typing import Any
import urllib.parse

from lxml import html as lxml_html

from forensics.source_anchor import _http_get_browser_ua, fetch_public_url_blob

DATE_RE = re.compile(r"^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?")


def _token_set(text: str) -> set[str]:
    stop = {
        "the", "and", "for", "with", "from", "that", "this", "into", "over", "after",
        "before", "change", "mean", "score", "rate", "level", "levels", "measure",
        "primary", "outcome", "endpoint", "participants", "patients", "subjects", "study",
    }
    toks = re.findall(r"[a-z0-9]{3,}", text.lower())
    return {t for t in toks if t not in stop}


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def _parse_iso_date(val: Any) -> date | None:
    s = str(val or "").strip()
    m = DATE_RE.match(s)
    if not m:
        return None
    y = int(m.group(1))
    mo = int(m.group(2)) if m.group(2) else 1
    d = int(m.group(3)) if m.group(3) else 1
    try:
        return date(y, max(1, min(12, mo)), max(1, min(28, d)))
    except ValueError:
        return None


def parse_historical_registry_snapshot(raw_bytes: bytes) -> dict[str, Any]:
    """Parse primary outcome measures, timeframes, and planned enrollment from Wayback CT.gov HTML or OSF/CT.gov JSON."""
    stripped = raw_bytes.lstrip()
    if stripped.startswith(b"{"):
        try:
            obj = json.loads(stripped.decode("utf-8", errors="replace"))
        except json.JSONDecodeError:
            obj = {}
        # ClinicalTrials.gov v2 JSON format
        if "protocolSection" in obj:
            proto = obj.get("protocolSection") or {}
            primaries = (proto.get("outcomesModule") or {}).get("primaryOutcomes") or []
            measures = [str(o.get("measure") or "").strip() for o in primaries if o.get("measure")]
            timeframes = [str(o.get("timeFrame") or "").strip() for o in primaries if o.get("timeFrame")]
            enroll = ((proto.get("designModule") or {}).get("enrollmentInfo") or {}).get("count")
            enroll_int = int(enroll) if isinstance(enroll, (int, float)) and enroll > 0 else None
            return {
                "format": "ctgov_v2_json",
                "primary_outcomes": measures,
                "timeframes": timeframes,
                "enrollment": enroll_int,
            }
        # OSF Registration JSON API v2 format
        data = obj.get("data") if isinstance(obj.get("data"), dict) else obj
        attrs = data.get("attributes") if isinstance(data.get("attributes"), dict) else {}
        reg_meta = attrs.get("registration_responses") or attrs.get("registered_meta") or {}
        blob_texts: list[str] = []
        if isinstance(reg_meta, dict):
            for k, v in reg_meta.items():
                if any(tok in k.lower() for tok in ("outcome", "dependent", "hypothes", "primary", "sample", "size")):
                    if isinstance(v, dict):
                        val_s = str(v.get("value") or "")
                    else:
                        val_s = str(v or "")
                    if val_s.strip():
                        blob_texts.append(f"{k}: {val_s.strip()}")
        title = str(attrs.get("title") or "").strip()
        desc = str(attrs.get("description") or "").strip()
        outcomes = blob_texts or ([desc] if desc else ([title] if title else []))
        enroll_int = None
        for txt in outcomes:
            m_n = re.search(r"\b(?:n|sample\s+size|participants?|enrollment)\s*[=:]\s*(\d{2,6})\b", txt, re.IGNORECASE)
            if m_n:
                enroll_int = int(m_n.group(1))
                break
        return {
            "format": "osf_registration_json",
            "primary_outcomes": outcomes[:10],
            "timeframes": [],
            "enrollment": enroll_int,
            "date_registered": str(attrs.get("date_registered") or ""),
        }

    # Archived ClinicalTrials.gov HTML (ct2/show/NCT... or study/NCT...)
    text_html = raw_bytes.decode("utf-8", errors="replace")
    measures: list[str] = []
    timeframes: list[str] = []
    enroll_int = None
    try:
        doc = lxml_html.fromstring(text_html)
        full_text = " ".join(doc.itertext())
        # Legacy ct2/show markup places primary outcomes in <div id="tab-body"> / <table class="ct-data_table">
        # or list items under a "Primary Outcome Measures" heading
        for heading in doc.xpath(
            ".//*[self::h2 or self::h3 or self::h4 or self::div or self::th or self::span]"
            "[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'primary outcome measure')]"
        ):
            parent = heading.getparent()
            if parent is None:
                continue
            block_nodes = parent.xpath(".//li | .//tr/td[1] | .//p")
            for node in block_nodes[:12]:
                txt = " ".join(node.itertext()).strip()
                if len(txt) < 8 or "primary outcome measure" in txt.lower():
                    continue
                m_tf = re.search(r"\[\s*Time\s*Frame\s*:\s*([^\]]+)\]", txt, re.IGNORECASE)
                if m_tf:
                    timeframes.append(m_tf.group(1).strip())
                    clean_m = txt[: m_tf.start()].strip(" -;:")
                else:
                    clean_m = txt
                if clean_m and clean_m not in measures and len(clean_m) <= 400:
                    measures.append(clean_m)
            if measures:
                break
        # Fallback regex over flattened text
        if not measures:
            m_sec = re.search(
                r"Primary Outcome Measures?\s*:?\s*(.{15,1500}?)(?:Secondary Outcome Measures?|Eligibility Criteria|Contacts and Locations|$)",
                full_text,
                re.IGNORECASE,
            )
            if m_sec:
                chunk = " ".join(m_sec.group(1).split())
                for m_tf in re.finditer(r"\[\s*Time\s*Frame\s*:\s*([^\]]+)\]", chunk, re.IGNORECASE):
                    timeframes.append(m_tf.group(1).strip())
                cleaned = re.sub(r"\[\s*Time\s*Frame\s*:[^\]]+\]", "", chunk, flags=re.IGNORECASE).strip()
                if cleaned:
                    measures.append(cleaned[:400])
        m_enr = re.search(
            r"(?:Estimated|Actual)?\s*Enrollment\s*:?\s*([0-9,]{2,8})\s*(?:participants|subjects|patients)?",
            full_text,
            re.IGNORECASE,
        )
        if m_enr:
            val = int(m_enr.group(1).replace(",", ""))
            if 1 <= val <= 5_000_000:
                enroll_int = val
    except Exception:
        pass

    return {
        "format": "wayback_ctgov_html",
        "primary_outcomes": measures,
        "timeframes": timeframes,
        "enrollment": enroll_int,
    }


def fetch_wayback_ctgov_precompletion(
    nct_id: str,
    cutoff_ymd: str,
    cache_dir: Path,
    force_refresh: bool = False,
) -> dict[str, Any]:
    """Query Wayback Machine CDX for the earliest/pre-completion archived snapshot of a ClinicalTrials.gov study."""
    clean_nct = nct_id.strip().upper()
    cache_dir.mkdir(parents=True, exist_ok=True)
    meta_dest = cache_dir / f"wayback_cdx_{clean_nct}.json"
    if meta_dest.is_file() and not force_refresh:
        try:
            return json.loads(meta_dest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass

    cutoff_digits = re.sub(r"\D+", "", cutoff_ymd or "")[:8]
    rows: list[list[str]] = []
    for base_path in (f"clinicaltrials.gov/ct2/show/{clean_nct}", f"clinicaltrials.gov/study/{clean_nct}"):
        qs = urllib.parse.urlencode(
            {
                "url": base_path,
                "output": "json",
                "fl": "timestamp,original,statuscode",
                "filter": "statuscode:200",
                "limit": "40",
            }
        )
        try:
            raw = _http_get_browser_ua(f"https://web.archive.org/cdx/search/cdx?{qs}", timeout=20, retries=1)
            parsed = json.loads(raw.decode("utf-8"))
            if isinstance(parsed, list) and len(parsed) > 1:
                rows.extend(parsed[1:])
        except Exception:
            continue

    rows.sort(key=lambda r: str(r[0]))
    chosen = None
    if rows:
        if cutoff_digits:
            pre_rows = [r for r in rows if str(r[0])[:8] <= cutoff_digits]
            chosen = pre_rows[0] if pre_rows else rows[0]
        else:
            chosen = rows[0]

    result: dict[str, Any] = {
        "nct_id": clean_nct,
        "cutoff_ymd": cutoff_ymd,
        "snapshot_count": len(rows),
        "chosen_timestamp": None,
        "wayback_url": None,
        "snapshot_sha256": None,
        "parsed": None,
    }
    if chosen:
        ts, orig = str(chosen[0]), str(chosen[1])
        wb_url = f"https://web.archive.org/web/{ts}id_/{orig}"
        result["chosen_timestamp"] = ts
        result["wayback_url"] = wb_url
        try:
            raw_snap, _, snap_sha = fetch_public_url_blob(
                wb_url,
                cache_dir=cache_dir,
                source_id=f"wb_{clean_nct}_{ts}",
                force_refresh=force_refresh,
            )
            result["snapshot_sha256"] = snap_sha
            result["parsed"] = parse_historical_registry_snapshot(raw_snap)
        except Exception as exc:
            result["fetch_error"] = str(exc)

    meta_dest.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return result


def fetch_osf_registration_metadata(
    osf_id: str,
    cache_dir: Path,
    force_refresh: bool = False,
) -> dict[str, Any]:
    """Fetch public OSF registration metadata via https://api.osf.io/v2/registrations/{osf_id}/."""
    clean_id = re.sub(r"[^A-Za-z0-9]+", "", osf_id.strip())
    if not clean_id:
        raise ValueError("Empty OSF registration ID")
    url = f"https://api.osf.io/v2/registrations/{clean_id}/"
    raw, _, sha = fetch_public_url_blob(url, cache_dir=cache_dir, source_id=f"osf_reg_{clean_id}", force_refresh=force_refresh)
    parsed = parse_historical_registry_snapshot(raw)
    return {
        "osf_id": clean_id,
        "url": url,
        "sha256": sha,
        "parsed": parsed,
    }


def analyze_registry_timeline(
    nct_study_json: dict[str, Any],
    paper_received_date: str = "",
) -> dict[str, Any]:
    """Inspect ClinicalTrials.gov statusModule dates for retrospective registration and post-completion updates."""
    proto = nct_study_json.get("protocolSection") or {}
    status = proto.get("statusModule") or {}

    start_str = str((status.get("startDateStruct") or {}).get("date") or "")
    primary_comp_str = str((status.get("primaryCompletionDateStruct") or {}).get("date") or "")
    comp_str = str((status.get("completionDateStruct") or {}).get("date") or "")
    first_submit_str = str(status.get("studyFirstSubmitDate") or "")
    first_post_str = str((status.get("studyFirstPostDateStruct") or {}).get("date") or "")
    last_update_str = str((status.get("lastUpdatePostDateStruct") or {}).get("date") or "")

    d_start = _parse_iso_date(start_str)
    d_primary = _parse_iso_date(primary_comp_str)
    d_submit = _parse_iso_date(first_submit_str) or _parse_iso_date(first_post_str)
    d_update = _parse_iso_date(last_update_str)
    d_received = _parse_iso_date(paper_received_date)

    retrospective_days: int | None = None
    retrospective_registration = False
    if d_start and d_submit:
        retrospective_days = (d_submit - d_start).days
        retrospective_registration = retrospective_days > 90

    post_completion_update_days: int | None = None
    post_completion_update = False
    if d_primary and d_update:
        post_completion_update_days = (d_update - d_primary).days
        post_completion_update = post_completion_update_days > 30

    post_received_update = bool(d_received and d_update and (d_update - d_received).days > 0)

    return {
        "start_date": start_str or None,
        "primary_completion_date": primary_comp_str or None,
        "completion_date": comp_str or None,
        "study_first_submit_date": first_submit_str or None,
        "study_first_post_date": first_post_str or None,
        "last_update_post_date": last_update_str or None,
        "retrospective_days": retrospective_days,
        "retrospective_registration_gt90d": retrospective_registration,
        "post_completion_update_days": post_completion_update_days,
        "post_completion_update_gt30d": post_completion_update,
        "post_received_update": post_received_update,
    }


def _normalize_generic_registry_record(reg_obj: dict[str, Any]) -> dict[str, Any]:
    """Normalize ClinicalTrials.gov v2, PROSPERO, ISRCTN, WHO ICTRP, OSF, AsPredicted, or AEA RCT JSON."""
    if "protocolSection" in reg_obj:
        proto = reg_obj.get("protocolSection") or {}
        id_mod = proto.get("identificationModule") or {}
        outcomes_mod = proto.get("outcomesModule") or {}
        reg_primaries = outcomes_mod.get("primaryOutcomes") or []
        design_mod = proto.get("designModule") or {}
        enroll_info = design_mod.get("enrollmentInfo") or {}
        reg_n = enroll_info.get("count")
        return {
            "registry_type": "clinicaltrials_gov",
            "registration_id": str(id_mod.get("nctId") or ""),
            "primary_outcomes": [str(o.get("measure") or "").strip() for o in reg_primaries if o.get("measure")],
            "timeframes": [str(o.get("timeFrame") or "").strip() for o in reg_primaries if o.get("timeFrame")],
            "enrollment": int(reg_n) if isinstance(reg_n, (int, float)) and reg_n > 0 else None,
            "is_ctgov": True,
        }
    # OSF Registrations JSON API v2
    if isinstance(reg_obj.get("data"), dict) and isinstance((reg_obj["data"].get("attributes")), dict):
        parsed_osf = parse_historical_registry_snapshot(json.dumps(reg_obj).encode("utf-8"))
        return {
            "registry_type": "osf_registration",
            "registration_id": str(reg_obj["data"].get("id") or ""),
            "primary_outcomes": list(parsed_osf.get("primary_outcomes") or []),
            "timeframes": list(parsed_osf.get("timeframes") or []),
            "enrollment": parsed_osf.get("enrollment"),
            "start_date": str(reg_obj.get("start_date") or ""),
            "registration_date": str(parsed_osf.get("date_registered") or ""),
            "is_ctgov": False,
        }
    # Generalized registry schema: PROSPERO (CRD), ISRCTN, WHO ICTRP, AsPredicted, AEA RCT Registry
    reg_type = str(reg_obj.get("registry_type") or "generic_preregistration").strip().lower()
    reg_id = str(
        reg_obj.get("registration_id")
        or reg_obj.get("prospero_id")
        or reg_obj.get("isrctn_id")
        or reg_obj.get("aea_id")
        or reg_obj.get("aspredicted_id")
        or reg_obj.get("nct_id")
        or ""
    ).strip()
    raw_outcomes = reg_obj.get("primary_outcomes") or reg_obj.get("hypotheses") or []
    if isinstance(raw_outcomes, str):
        raw_outcomes = [raw_outcomes]
    raw_tfs = reg_obj.get("timeframes") or []
    if isinstance(raw_tfs, str):
        raw_tfs = [raw_tfs]
    enr = reg_obj.get("enrollment") or reg_obj.get("planned_n") or reg_obj.get("sample_size")
    return {
        "registry_type": reg_type,
        "registration_id": reg_id,
        "primary_outcomes": [str(x).strip() for x in raw_outcomes if str(x).strip()],
        "timeframes": [str(x).strip() for x in raw_tfs if str(x).strip()],
        "enrollment": int(enr) if isinstance(enr, (int, float)) and enr > 0 else None,
        "start_date": str(reg_obj.get("start_date") or ""),
        "registration_date": str(reg_obj.get("registration_date") or reg_obj.get("date_registered") or ""),
        "is_ctgov": False,
    }


def verify_trial_registry_alignment(
    nct_study_json: dict[str, Any],
    paper_claims: dict[str, Any],
    historical_snapshot_bytes: bytes | None = None,
    paper_received_date: str = "",
) -> dict[str, Any]:
    """Compare ClinicalTrials.gov, PROSPERO, ISRCTN, WHO ICTRP, OSF, AsPredicted, or AEA RCT records against paper claims."""
    norm = _normalize_generic_registry_record(nct_study_json)
    nct_id = norm["registration_id"] or str(paper_claims.get("nct_id") or paper_claims.get("registration_id") or "")
    reg_measures = norm["primary_outcomes"]
    reg_timeframes = norm["timeframes"]
    reg_n = norm["enrollment"]

    if norm["is_ctgov"]:
        timeline = analyze_registry_timeline(
            nct_study_json,
            paper_received_date=paper_received_date or str(paper_claims.get("paper_received_date") or ""),
        )
    else:
        d_start = _parse_iso_date(norm.get("start_date") or "")
        d_reg = _parse_iso_date(norm.get("registration_date") or "")
        retro_days = (d_reg - d_start).days if (d_start and d_reg) else None
        timeline = {
            "start_date": norm.get("start_date") or None,
            "primary_completion_date": None,
            "completion_date": None,
            "study_first_submit_date": norm.get("registration_date") or None,
            "study_first_post_date": norm.get("registration_date") or None,
            "last_update_post_date": None,
            "retrospective_days": retro_days,
            "retrospective_registration_gt90d": bool(retro_days is not None and retro_days > 90),
            "post_completion_update_days": None,
            "post_completion_update_gt30d": False,
            "post_received_update": False,
        }

    allowed = {"published_primary_outcomes","published_timeframe","analyzed_n","disclosed_in_paper",
               "retrospective_registration_checked","paper_received_date","registration_id","nct_id",
               "disclosures","analysis_population","secondary_outcomes","excluded_participants",
               "analytic_deviations_disclosed","complete_primary_list"}
    unknown = set(paper_claims) - allowed
    if unknown:
        raise ValueError(f"Unknown paper_claims fields {sorted(unknown)}")
    if not isinstance(paper_claims.get("published_primary_outcomes", []), list):
        raise ValueError("Expected an outcome list")
    pub_outcomes = [str(x).strip() for x in (paper_claims.get("published_primary_outcomes") or []) if str(x).strip()]
    pub_timeframe = str(paper_claims.get("published_timeframe") or "").strip()
    analyzed_n = paper_claims.get("analyzed_n")
    analyzed_n = int(analyzed_n) if isinstance(analyzed_n, (int, float)) and analyzed_n > 0 else None
    disclosed = bool(paper_claims.get("disclosed_in_paper", False))
    check_retrospective = bool(paper_claims.get("retrospective_registration_checked", False))

    divergences: list[dict[str, Any]] = []

    # 1. Current registry primary outcome measure lexical overlap check
    comparisons = []
    if reg_measures and pub_outcomes:
        comparisons.append("outcomes")
    if reg_n and analyzed_n:
        comparisons.append("enrollment")
    if reg_timeframes and pub_timeframe:
        comparisons.append("timeframe")
    if check_retrospective and timeline.get("retrospective_days") is not None:
        comparisons.append("registration_date")
    if not comparisons:
        raise ValueError("No comparable registry claims")
    best_overlap = None
    unmatched_registered = []
    if reg_measures and pub_outcomes:
        reg_sets = [_token_set(m) for m in reg_measures]
        pub_sets = [_token_set(m) for m in pub_outcomes]
        overlaps = [max(_jaccard(ps, rs) for rs in reg_sets) for ps in pub_sets]
        best_overlap = min(overlaps)
        unmatched_registered = [reg_measures[j] for j, rs in enumerate(reg_sets)
                                if max(_jaccard(ps, rs) for ps in pub_sets) < .25]
        if unmatched_registered and paper_claims.get("complete_primary_list"):
            divergences.append({"kind":"unmatched_registered_outcome", "measures":unmatched_registered})
        if best_overlap < 0.25:
            divergences.append(
                {
                    "kind": "primary_outcome_switch",
                    "registered_primary_outcomes": reg_measures,
                    "published_primary_outcomes": pub_outcomes,
                    "min_token_jaccard": round(best_overlap, 4),
                }
            )

    # 2. Timeframe divergence check
    if reg_timeframes and pub_timeframe:
        tf_overlap = max(_jaccard(_token_set(pub_timeframe), _token_set(rt)) for rt in reg_timeframes)
        reg_nums = {tuple(re.findall(r"\d+", rt)) for rt in reg_timeframes if re.findall(r"\d+", rt)}
        pub_nums = tuple(re.findall(r"\d+", pub_timeframe))
        if tf_overlap < 0.20 and pub_nums and reg_nums and pub_nums not in reg_nums:
            divergences.append(
                {
                    "kind": "timeframe_divergence",
                    "registered_timeframes": reg_timeframes,
                    "published_timeframe": pub_timeframe,
                    "token_jaccard": round(tf_overlap, 4),
                }
            )

    # 3. Enrollment / sample-size drop check (>25% unacknowledged difference)
    enrollment_ratio: float | None = None
    if reg_n and analyzed_n:
        enrollment_ratio = analyzed_n / reg_n
        if abs(1.0 - enrollment_ratio) > 0.25:
            divergences.append(
                {
                    "kind": "enrollment_sample_divergence",
                    "registered_enrollment": reg_n,
                    "published_analyzed_n": analyzed_n,
                    "ratio_analyzed_to_registered": round(enrollment_ratio, 4),
                }
            )

    # 4. Retrospective registration check (>90 days after study start without disclosure)
    if check_retrospective and timeline["retrospective_registration_gt90d"]:
        divergences.append(
            {
                "kind": "retrospective_registration",
                "start_date": timeline["start_date"],
                "study_first_submit_date": timeline["study_first_submit_date"],
                "retrospective_days": timeline["retrospective_days"],
            }
        )

    # 5. Historical pre-completion snapshot comparison (catches post-completion registry edits)
    historical_parsed: dict[str, Any] | None = None
    if historical_snapshot_bytes:
        historical_parsed = parse_historical_registry_snapshot(historical_snapshot_bytes)
        hist_measures = historical_parsed.get("primary_outcomes") or []
        hist_enroll = historical_parsed.get("enrollment")
        if hist_measures and pub_outcomes:
            h_sets = [_token_set(m) for m in hist_measures]
            p_sets = [_token_set(m) for m in pub_outcomes]
            h_overlap = min(max(_jaccard(ps, hs) for hs in h_sets) for ps in p_sets)
            if h_overlap < 0.25:
                divergences.append(
                    {
                        "kind": "post_completion_outcome_or_enrollment_amendment",
                        "subkind": "historical_primary_outcome_switch",
                        "historical_primary_outcomes": hist_measures,
                        "published_primary_outcomes": pub_outcomes,
                        "min_token_jaccard": round(h_overlap, 4),
                    }
                )
        if hist_enroll and analyzed_n:
            h_ratio = analyzed_n / hist_enroll
            if abs(1.0 - h_ratio) > 0.25:
                divergences.append(
                    {
                        "kind": "post_completion_outcome_or_enrollment_amendment",
                        "subkind": "historical_enrollment_change",
                        "historical_enrollment": hist_enroll,
                        "published_analyzed_n": analyzed_n,
                        "ratio_analyzed_to_historical": round(h_ratio, 4),
                    }
                )

    explanations = paper_claims.get("disclosures") or {}
    # A general amendment statement cannot dispose of unrelated differences.
    if not isinstance(explanations, dict):
        raise ValueError("Supply one quoted disclosure per difference")
    unresolved = [d for d in divergences
                  if len(str(explanations.get(d.get("subkind", d["kind"])) or "").strip()) < 15]
    confirmed_divergence = bool(unresolved)
    needs_review = confirmed_divergence and (disclosed or bool(explanations))
    return {
        "check_type": "registry_diff",
        "nct_id": nct_id,
        "registered_primary_outcomes": reg_measures,
        "registered_timeframes": reg_timeframes,
        "registered_enrollment": reg_n,
        "published_primary_outcomes": pub_outcomes,
        "published_timeframe": pub_timeframe,
        "published_analyzed_n": analyzed_n,
        "disclosed_in_paper": disclosed,
        "timeline": timeline,
        "historical_snapshot": historical_parsed,
        "outcome_token_overlap": round(best_overlap, 4) if best_overlap is not None else None,
        "unmatched_registered_outcomes": unmatched_registered,
        "unresolved": unresolved, "comparisons": comparisons,
        "history_checked": bool(historical_parsed and historical_parsed.get("primary_outcomes")),
        "history_available": bool(historical_snapshot_bytes),
        "enrollment_ratio": round(enrollment_ratio, 4) if enrollment_ratio is not None else None,
        "divergences": divergences,
        "feasible": not confirmed_divergence,
        "verdict_code": "INCONCLUSIVE" if needs_review else (
            "REGISTERED_ENDPOINT_DIVERGENCE" if confirmed_divergence else "REPRODUCED_CLEAN"),
    }
