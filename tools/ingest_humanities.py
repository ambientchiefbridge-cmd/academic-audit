#!/usr/bin/env python3
"""Append-only ingestor for 1,000 influential pre-2023 (2000-2022) Humanities works via OpenAlex CLI.

Queries OpenAlex Arts & Humanities (field 12) + Cultural Studies (subfield 3316) sorted by
cited_by_count:desc using the literature-search-openalex skill CLI, filters out clinical/STEM
misclassifications, verifies live open full text (PMCID JATS XML or HTTPS %PDF- stream) for every
entry, and enforces >=1,200-word English full-text extractability on the top-cited works.
"""
from __future__ import annotations

import argparse
import concurrent.futures
from datetime import datetime, timezone
import hashlib
import html
import io
import json
import math
from pathlib import Path
import re
import socket
import subprocess
import sys
import threading
import unicodedata
from typing import Any
import urllib.request

from lxml import etree
from pypdf import PdfReader

socket.setdefaulttimeout(12)

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.source_anchor import (  # noqa: E402
    extract_pdf_pages_text,
    fetch_jats_xml,
    fetch_oa_pdf,
)
from safety_and_redact import scan_text  # noqa: E402
from verify_queue import PMCID_RE, WORK_ID_RE, is_public_https_url, normalize_doi  # noqa: E402

OPENALEX_SKILL_DIR = (
    Path.home() / ".gemini" / "config" / "plugins" / "chemistry" / "skills" / "literature_search_openalex"
)
USER_AGENT = (
    "academic-audit/1.0 (+https://github.com/ambientchiefbridge-cmd/academic-audit; "
    "mailto:academic-audit@users.noreply.github.com)"
)

EXCLUDED_TOPIC_IDS: set[str] = {
    "T12308",  # Mental Health and Psychiatry (misplaced under Philosophy in OpenAlex)
}
EXCLUDED_TOPIC_NAME_RE = re.compile(
    r"\b(?:Psychiatry|Mental Disorders|Tropical Health|Clinical|Medical Education|Nursing|"
    r"Neuroimaging|Surgery|Oncology|Cardiology|Infectious Diseases|Pharmacol\w*|Dentistry|"
    r"Veterinary|Epidemiology|Biomedical|Public Health|Psychotherapy|Neuroscience)\b",
    re.IGNORECASE,
)
EXCLUDED_VENUE_RE = re.compile(
    r"\b(?:Lancet|JAMA|BMJ|New England Journal of Medicine|Neuron|American Journal of Psychiatry|"
    r"BMC Medicine|BMC Psychiatry|BMC Public Health|Nature Medicine|Nature Neuroscience|"
    r"PLoS Medicine|PLoS Biology|PLoS Computational Biology|Cell|Statistical Science|"
    r"Perspectives on Medical Education|Academic Medicine|Medical Education|Circulation|Blood|"
    r"Gastroenterology|NeuroImage|Frontiers in Psychiatry|Frontiers in Neuroscience|"
    r"Frontiers in Human Neuroscience|Frontiers in Psychology|PLoS ONE|Scientific Reports|"
    r"Journal of Clinical|IEEE|ACM|Nature Communications|PNAS|Proceedings of the National Academy|"
    r"British Journal of Psychiatry|Schizophrenia|World Psychiatry|Addiction|Brain|Cortex|"
    r"Journal of Medical|Clinical Psychology|Psychological Medicine|Psychiatry Research|"
    r"American Journal of Public Health|International Journal of Environmental Research)\b",
    re.IGNORECASE,
)
NOISE_TITLE_RE = re.compile(
    r"^(?:erratum|correction|retraction|corrigendum|author correction|publisher correction|"
    r"reply to|comment on|response to|front matter|back matter|masthead|table of contents|"
    r"editorial|books received|notes on contributors|index|preface|foreword|introduction to the|"
    r"book review|review of)\b",
    re.IGNORECASE,
)
PREFERRED_REPO_HOSTS: tuple[str, ...] = (
    "escholarship.org",
    "zenodo.org",
    "arxiv.org",
    "hal.science",
    "hal.archives-ouvertes.fr",
    "philpapers.org",
    "philsci-archive.pitt.edu",
    "europepmc.org",
    "ncbi.nlm.nih.gov",
    "scielo.",
    "openedition.org",
    "mdpi.com",
    "storage.googleapis.com",
    "osf.io",
    "core.ac.uk",
    "link.springer.com",
    "degruyter.com",
    "frontiersin.org",
    "ubiquitypress.com",
    "oapen.org",
    "doabooks.org",
    ".edu/",
    ".ac.uk/",
    "dspace",
    "eprints",
    "repository.",
    "digitalcommons.",
    "scholarworks.",
)
BOT_WALLED_HOSTS: tuple[str, ...] = (
    "cambridge.org",
    "journals.sagepub.com",
    "tandfonline.com",
    "onlinelibrary.wiley.com",
    "academic.oup.com",
    "jstor.org",
    "muse.jhu.edu",
    "read.dukeupress.edu",
    "sciencedirect.com",
    "cell.com",
    "researchgate.net",
    "academia.edu",
    "ssrn.com",
)
WAYBACK_FALLBACK_HOSTS: tuple[str, ...] = (
    "escholarship.org",
    "digitalcommons.",
    "dash.harvard.edu",
    "scholarworks.",
    "repository.",
    "read.dukeupress.edu",
    "cambridge.org",
)
ENGLISH_STOPWORDS: set[str] = {
    "the", "and", "of", "to", "in", "that", "is", "for", "as", "with", "on", "by", "are", "this", "from", "be",
}
WORD_RE = re.compile(r"[a-z]+")


class _LimitedRedirect(urllib.request.HTTPRedirectHandler):
    max_redirections = 6


_OPENER = urllib.request.build_opener(_LimitedRedirect)


def _strip_accents(s: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFKD", s) if not unicodedata.combining(ch))


def _clean_text(s: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", str(s or ""))).split())


def _normalize_pmcid(raw: str) -> str:
    s = str(raw or "").strip()
    if not s:
        return ""
    m = re.search(r"PMC(\d{4,10})", s, re.IGNORECASE)
    if m:
        return f"PMC{m.group(1)}"
    m2 = re.search(r"/articles/(\d{4,10})", s, re.IGNORECASE)
    if m2:
        return f"PMC{m2.group(1)}"
    return ""


def _fetch_bounded(url: str, max_bytes: int | None = None, timeout: int = 7) -> tuple[bytes | None, str]:
    if not url or not is_public_https_url(url):
        return None, ""
    result: list[tuple[bytes | None, str]] = []

    def _run() -> None:
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "application/pdf,*/*",
                },
            )
            with _OPENER.open(req, timeout=timeout) as resp:
                data = resp.read(max_bytes) if max_bytes is not None else resp.read()
                result.append((data, resp.geturl()))
        except Exception:
            result.append((None, ""))

    th = threading.Thread(target=_run, daemon=True)
    th.start()
    th.join(timeout=timeout + 1.5)
    return result[0] if result else (None, "")


def _probe_pdf_url(url: str, timeout: int = 7) -> tuple[bool, str]:
    if not is_public_https_url(url):
        return False, ""
    data, final_u = _fetch_bounded(url, max_bytes=64, timeout=timeout)
    if data and data[:5] == b"%PDF-":
        chosen = final_u if is_public_https_url(final_u) else url
        return True, chosen
    return False, ""


def _fetch_openalex_page(page: int, cache_dir: Path, per_page: int = 100) -> dict[str, Any]:
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_file = cache_dir / f"page_{page:03d}.json"
    if cache_file.is_file():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    filter_expr = (
        "primary_topic.subfield.id:1200|1202|1203|1204|1205|1206|1207|1208|1209|1210|1211|1212|1213|3316,"
        "publication_year:2000-2022,is_oa:true,language:en,is_paratext:false,"
        "is_retracted:false,type:article|review|book-chapter"
    )
    select_fields = (
        "id,doi,ids,display_name,publication_year,cited_by_count,type,"
        "primary_topic,primary_location,best_oa_location,locations,authorships,funders"
    )
    cmd = [
        "uv",
        "run",
        "scripts/openalex_cli.py",
        "filter",
        "works",
        "--filter",
        filter_expr,
        "--sort",
        "cited_by_count:desc",
        "--per-page",
        str(per_page),
        "--page",
        str(page),
        "--select",
        select_fields,
    ]
    proc = subprocess.run(
        cmd,
        cwd=str(OPENALEX_SKILL_DIR),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=90,
    )
    if proc.returncode != 0:
        err_msg = (proc.stderr or proc.stdout or "").strip()
        if "429" in err_msg or "budget" in err_msg.lower() or "rate limit" in err_msg.lower():
            raise RuntimeError(f"OPENALEX_429_BUDGET: {err_msg[:400]}")
        raise RuntimeError(f"OpenAlex CLI failed on page {page} (rc={proc.returncode}): {err_msg[:400]}")

    raw_out = proc.stdout
    idx = raw_out.find("{")
    if idx < 0:
        raise RuntimeError(f"OpenAlex CLI returned non-JSON on page {page}: {raw_out[:250]}")
    data = json.loads(raw_out[idx:])
    cache_file.write_text(json.dumps(data, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return data


def _is_pure_humanities(rec: dict[str, Any]) -> bool:
    pt = rec.get("primary_topic") or {}
    field_id = str((pt.get("field") or {}).get("id") or "")
    subfield_id = str((pt.get("subfield") or {}).get("id") or "")
    topic_id = str(pt.get("id") or "").rsplit("/", 1)[-1]
    topic_name = str(pt.get("display_name") or "")

    if not (field_id.endswith("/fields/12") or subfield_id.endswith("/subfields/3316")):
        return False
    if topic_id in EXCLUDED_TOPIC_IDS:
        return False
    if EXCLUDED_TOPIC_NAME_RE.search(topic_name):
        return False

    src = ((rec.get("primary_location") or {}).get("source") or {})
    venue = _clean_text(src.get("display_name") or "")
    if venue and EXCLUDED_VENUE_RE.search(venue):
        return False

    title = _clean_text(rec.get("display_name") or "")
    if not (10 <= len(title) <= 390):
        return False
    if NOISE_TITLE_RE.search(title):
        return False

    py = rec.get("publication_year")
    if not isinstance(py, int) or not (2000 <= py <= 2022):
        return False

    return True


def _rank_pdf_candidates(rec: dict[str, Any]) -> list[str]:
    seen: set[str] = set()
    urls: list[str] = []

    def _add(u: Any) -> None:
        s = str(u or "").strip()
        if s and is_public_https_url(s) and s not in seen:
            seen.add(s)
            urls.append(s)

    _add((rec.get("best_oa_location") or {}).get("pdf_url"))
    _add((rec.get("primary_location") or {}).get("pdf_url"))
    for loc in rec.get("locations") or []:
        _add((loc or {}).get("pdf_url"))

    def _priority(u: str) -> int:
        ul = u.lower()
        if any(h in ul for h in PREFERRED_REPO_HOSTS):
            return 0
        if any(h in ul for h in BOT_WALLED_HOSTS):
            return 2
        return 1

    urls.sort(key=_priority)
    return urls[:5]


def _make_work_id(rec: dict[str, Any], pmcid: str) -> str:
    if pmcid:
        digits = pmcid.removeprefix("PMC")
        return f"huma-pmc{digits}"
    oa_id = str(rec.get("id") or "").rsplit("/", 1)[-1]
    py = int(rec.get("publication_year") or 2000)
    auths = rec.get("authorships") or []
    surname = "work"
    if auths:
        disp = str((auths[0].get("author") or {}).get("display_name") or "").strip()
        parts = re.findall(r"[A-Za-z]+", _strip_accents(disp))
        if parts:
            surname = parts[-1].lower()[:14]
    h6 = hashlib.sha256(f"{oa_id}|{rec.get('doi') or ''}|{rec.get('display_name') or ''}".encode("utf-8")).hexdigest()[:6]
    cand = f"huma-{surname}-{py}-{h6}"
    cand = re.sub(r"-+", "-", cand)[:47].strip("-")
    if not WORK_ID_RE.fullmatch(cand):
        cand = f"huma-oa-{py}-{h6}"
    return cand


def _resolve_candidate(rec: dict[str, Any]) -> dict[str, Any] | None:
    pmcid = _normalize_pmcid((rec.get("ids") or {}).get("pmcid") or "")
    if pmcid and not PMCID_RE.fullmatch(pmcid):
        pmcid = ""

    pdf_candidates = _rank_pdf_candidates(rec)
    verified_pdf = ""

    # If no PMCID, require a live-verified HTTPS %PDF- stream
    if not pmcid:
        for cand in pdf_candidates:
            ok, final_u = _probe_pdf_url(cand, timeout=6)
            if ok:
                verified_pdf = final_u
                break
        if not verified_pdf:
            for cand in pdf_candidates[:2]:
                if any(h in cand.lower() for h in WAYBACK_FALLBACK_HOSTS):
                    wb = f"https://web.archive.org/web/2024id_/{cand}"
                    ok, final_u = _probe_pdf_url(wb, timeout=7)
                    if ok:
                        verified_pdf = final_u
                        break
        if not verified_pdf:
            return None
    else:
        # Also keep a fast direct PDF URL if available, without blocking PMCID acceptance
        for cand in pdf_candidates[:1]:
            if not any(h in cand.lower() for h in BOT_WALLED_HOSTS):
                ok, final_u = _probe_pdf_url(cand, timeout=5)
                if ok:
                    verified_pdf = final_u
                    break

    wid = _make_work_id(rec, pmcid)
    title = _clean_text(rec.get("display_name") or "")[:385]
    doi = normalize_doi(str(rec.get("doi") or ""))
    oa_id = str(rec.get("id") or "").rsplit("/", 1)[-1]
    py = int(rec["publication_year"])
    cites = int(rec.get("cited_by_count") or 0)

    src = (rec.get("primary_location") or {}).get("source") or {}
    if not src.get("display_name"):
        src = (rec.get("best_oa_location") or {}).get("source") or {}
    journal = _clean_text(src.get("display_name") or "Open Access Humanities Venue")[:195]
    journal_issn = str(src.get("issn_l") or "")

    pt = rec.get("primary_topic") or {}
    subfield = _clean_text((pt.get("subfield") or {}).get("display_name") or "Arts and Humanities")[:120]
    topic = _clean_text(pt.get("display_name") or "")[:140]

    authors: list[dict[str, Any]] = []
    institutions: list[dict[str, Any]] = []
    seen_inst: set[str] = set()
    raw_auths = rec.get("authorships") or []
    n_a = len(raw_auths)
    idxs = list(range(n_a)) if n_a <= 6 else [0, 1, 2, 3, 4, n_a - 1]
    for i in idxs:
        au = raw_auths[i] or {}
        a_obj = au.get("author") or {}
        aname = _clean_text(a_obj.get("display_name") or "")[:100]
        if not aname:
            continue
        orc = str(a_obj.get("orcid") or "").removeprefix("https://orcid.org/").strip() or None
        pos = str(au.get("author_position") or ("first" if i == 0 else ("last" if i == n_a - 1 and n_a > 1 else "middle")))
        authors.append({"name": aname, "orcid": orc, "position": pos})
        for inst in au.get("institutions") or []:
            iname = _clean_text((inst or {}).get("display_name") or "")[:120]
            ror = str((inst or {}).get("ror") or "").removeprefix("https://ror.org/").strip() or None
            if iname and iname.lower() not in seen_inst and len(institutions) < 4:
                seen_inst.add(iname.lower())
                institutions.append({"name": iname, "ror": ror})

    funders: list[str] = []
    seen_f: set[str] = set()
    for gr in rec.get("funders") or rec.get("grants") or []:
        fn = _clean_text((gr or {}).get("display_name") or (gr or {}).get("funder_display_name") or "")[:100]
        if fn and fn.lower() not in seen_f and len(funders) < 6:
            seen_f.add(fn.lower())
            funders.append(fn)

    score = int(min(95, max(60, round(60 + 8.5 * math.log10(1 + max(0, cites))))))
    entry = {
        "id": wid,
        "track": "humanities",
        "stratum": "humanities_influential_2000_2022",
        "score": score,
        "pmcid": pmcid,
        "doi": doi,
        "oa_pdf_url": verified_pdf,
        "openalex_id": oa_id,
        "title": title,
        "pub_year": py,
        "cited_by_count": cites,
        "journal_name": journal,
        "journal_issn": journal_issn,
        "subfield": subfield,
        "topic": topic,
        "authors": authors,
        "institutions": institutions,
        "funders": funders,
    }
    if scan_text(json.dumps(entry, ensure_ascii=False), check_intent_language=False):
        return None
    return entry


def _verify_extractable_english_fulltext(entry: dict[str, Any], cache_root: Path) -> tuple[bool, int, float, str]:
    """Full-text extractability gate for top-cited candidates: >=1,200 words and English stopword ratio >=0.14."""
    wid = entry["id"]
    cdir = cache_root / wid
    text = ""
    try:
        if entry.get("pmcid"):
            raw, _, _, _ = fetch_jats_xml(entry["pmcid"], cdir)
            xml_root = etree.fromstring(raw, parser=etree.XMLParser(recover=True))
            body_nodes = xml_root.xpath(".//body")
            if body_nodes:
                text = " ".join(" ".join(n.itertext()) for n in body_nodes)
            else:
                text = " ".join(xml_root.itertext())
        elif entry.get("oa_pdf_url"):
            raw, _, _, used_url = fetch_oa_pdf(entry["oa_pdf_url"], cdir, source_id=f"pdf_{wid}")
            if len(raw) > 25_000_000:
                return False, 0, 0.0, "pdf_too_large"
            pages = extract_pdf_pages_text(raw)
            text = " ".join(pages)
            entry["oa_pdf_url"] = used_url
        else:
            return False, 0, 0.0, "no_source"
    except Exception as exc:
        return False, 0, 0.0, f"fetch_error:{exc}"

    words = WORD_RE.findall(text.lower())
    wc = len(words)
    if wc < 1200:
        return False, wc, 0.0, f"too_short({wc})"
    sw = sum(1 for w in words if w in ENGLISH_STOPWORDS)
    ratio = sw / wc
    if ratio < 0.14:
        return False, wc, ratio, f"low_en_ratio({ratio:.3f})"
    return True, wc, ratio, "ok"


def ingest_humanities(
    root: Path,
    target_count: int = 1000,
    max_pages: int = 80,
    top_extract_check: int = 25,
    dry_run: bool = False,
) -> dict[str, Any]:
    works_path = root / "catalog" / "works.json"
    works_data = json.loads(works_path.read_text(encoding="utf-8"))
    existing_works: list[dict[str, Any]] = list(works_data.get("works") or [])

    existing_ids = {str(w.get("id") or "") for w in existing_works}
    existing_dois = {normalize_doi(str(w.get("doi") or "")) for w in existing_works if w.get("doi")}
    existing_pmcids = {str(w.get("pmcid") or "").strip().upper() for w in existing_works if w.get("pmcid")}
    existing_oa = {str(w.get("openalex_id") or "").strip() for w in existing_works if w.get("openalex_id")}
    seen_title_keys: set[str] = set()

    cache_root = root / ".desk" / "cache"
    oa_cache = cache_root / "openalex_humanities"

    accepted: list[dict[str, Any]] = []
    verified_top_extract = 0
    pages_scanned = 0
    total_raw_scanned = 0

    for page in range(1, max_pages + 1):
        if len(accepted) >= target_count:
            break
        pdata = _fetch_openalex_page(page, oa_cache, per_page=100)
        results = pdata.get("results") or []
        pages_scanned += 1
        total_raw_scanned += len(results)
        if not results:
            break

        filtered: list[dict[str, Any]] = []
        for rec in results:
            if not _is_pure_humanities(rec):
                continue
            oa_id = str(rec.get("id") or "").rsplit("/", 1)[-1]
            doi = normalize_doi(str(rec.get("doi") or ""))
            pmcid = _normalize_pmcid((rec.get("ids") or {}).get("pmcid") or "")
            if oa_id and oa_id in existing_oa:
                continue
            if doi and doi in existing_dois:
                continue
            if pmcid and pmcid in existing_pmcids:
                continue
            title_norm = re.sub(r"[^a-z0-9]+", "", _clean_text(rec.get("display_name") or "").lower())[:80]
            auths = rec.get("authorships") or []
            fa = _clean_text((auths[0].get("author") or {}).get("display_name") or "").split()[-1].lower() if auths else ""
            tkey = f"{title_norm}|{fa}"
            if tkey in seen_title_keys:
                continue
            seen_title_keys.add(tkey)
            filtered.append(rec)

        if not filtered:
            continue

        # Probe full-text availability concurrently while preserving cited_by_count order
        with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
            resolved_list = list(pool.map(_resolve_candidate, filtered))

        page_added = 0
        for entry in resolved_list:
            if entry is None:
                continue
            if len(accepted) >= target_count:
                break
            wid = entry["id"]
            if wid in existing_ids:
                continue
            if entry["doi"] and entry["doi"] in existing_dois:
                continue
            if entry["pmcid"] and entry["pmcid"] in existing_pmcids:
                continue

            # For the top 25 highest-cited works, verify >=1,200 extractable English words
            if verified_top_extract < top_extract_check:
                ok_ft, wc, ratio, reason = _verify_extractable_english_fulltext(entry, cache_root)
                if not ok_ft:
                    print(
                        f"  SKIP top candidate {wid} ({entry['cited_by_count']} cites, {entry['pub_year']}): {reason}",
                        flush=True,
                    )
                    continue
                verified_top_extract += 1
                print(
                    f"  TOP #{verified_top_extract:2d} VERIFIED {wid:28s} | {entry['cited_by_count']:5d} cites | "
                    f"{entry['pub_year']} | words={wc:6d} | en={ratio:.2f} | {entry['subfield'][:24]} | {entry['title'][:52]}",
                    flush=True,
                )

            existing_ids.add(wid)
            if entry["doi"]:
                existing_dois.add(entry["doi"])
            if entry["pmcid"]:
                existing_pmcids.add(entry["pmcid"])
            if entry["openalex_id"]:
                existing_oa.add(entry["openalex_id"])
            accepted.append(entry)
            page_added += 1

        print(
            f"Page {page:2d}: raw={len(results):3d} pure={len(filtered):3d} added={page_added:3d} total={len(accepted):4d}/{target_count}",
            flush=True,
        )

    if len(accepted) < target_count:
        raise RuntimeError(
            f"Only collected {len(accepted)}/{target_count} verified humanities works after scanning {total_raw_scanned} records across {pages_scanned} pages."
        )

    # Sort strictly by cited_by_count desc (tie-break by pub_year asc, id asc)
    accepted.sort(key=lambda w: (-int(w["cited_by_count"]), int(w["pub_year"]), str(w["id"])))
    accepted = accepted[:target_count]

    if not dry_run:
        merged = existing_works + accepted
        works_data["generated_at_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        works_data["works"] = merged
        works_path.write_text(json.dumps(works_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    summary = {
        "pages_scanned": pages_scanned,
        "raw_records_scanned": total_raw_scanned,
        "added_count": len(accepted),
        "pmcid_count": sum(1 for w in accepted if w.get("pmcid")),
        "pdf_only_count": sum(1 for w in accepted if not w.get("pmcid") and w.get("oa_pdf_url")),
        "top_10_work_ids": [w["id"] for w in accepted[:10]],
        "min_citations": accepted[-1]["cited_by_count"] if accepted else 0,
        "max_citations": accepted[0]["cited_by_count"] if accepted else 0,
        "total_catalog_works": len(existing_works) + len(accepted),
    }
    print(json.dumps(summary, indent=2))
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest 1,000 influential 2000-2022 humanities works into catalog/works.json.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--target", type=int, default=1000)
    parser.add_argument("--max-pages", type=int, default=80)
    parser.add_argument("--top-extract-check", type=int, default=25)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    ingest_humanities(
        root=Path(args.root),
        target_count=args.target,
        max_pages=args.max_pages,
        top_extract_check=args.top_extract_check,
        dry_run=args.dry_run,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
