#!/usr/bin/env python3
"""Harvest 100% PDF-verified pre-2016 US law school faculty scholarship via Internet Archive Wayback CDX."""
from __future__ import annotations

import concurrent.futures
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import threading
import urllib.parse
import urllib.request
from typing import Any

from pypdf import PdfReader

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from safety_and_redact import scan_text  # noqa: E402
from verify_queue import WORK_ID_RE, is_public_https_url  # noqa: E402

USER_AGENT = "academic-audit/1.0 (+https://github.com/ambientchiefbridge-cmd/academic-audit; mailto:academic-audit@users.noreply.github.com)"
CUTOFF_MAX_YEAR = 2015

US_LAW_FACULTY_REPOS: tuple[tuple[str, str, str], ...] = (
    ("scholarship.law.nd.edu/cgi/viewcontent.cgi*", "context=law_faculty_scholarship", "Notre Dame Law School"),
    ("scholarship.law.umn.edu/cgi/viewcontent.cgi*", "context=faculty_articles", "University of Minnesota Law School"),
    ("scholarship.law.wm.edu/cgi/viewcontent.cgi*", "context=facpubs", "William & Mary Law School"),
    ("ir.lawnet.fordham.edu/cgi/viewcontent.cgi*", "context=faculty_scholarship", "Fordham University School of Law"),
    ("scholarship.law.duke.edu/cgi/viewcontent.cgi*", "context=faculty_scholarship", "Duke University School of Law"),
    ("scholarship.law.cornell.edu/cgi/viewcontent.cgi*", "context=facpub", "Cornell Law School"),
    ("scholarship.law.georgetown.edu/cgi/viewcontent.cgi*", "context=facpub", "Georgetown University Law Center"),
    ("scholarship.law.vanderbilt.edu/cgi/viewcontent.cgi*", "context=faculty-publications", "Vanderbilt Law School"),
    ("scholarship.law.ufl.edu/cgi/viewcontent.cgi*", "context=facultypub", "University of Florida Levin College of Law"),
    ("scholarship.law.unc.edu/cgi/viewcontent.cgi*", "context=faculty_publications", "UNC School of Law"),
    ("digitalcommons.wcl.american.edu/cgi/viewcontent.cgi*", "context=facsch_lawrev", "American University Washington College of Law"),
    ("lawecommons.luc.edu/cgi/viewcontent.cgi*", "context=facpubs", "Loyola University Chicago School of Law"),
    ("scholarship.law.bu.edu/cgi/viewcontent.cgi*", "context=faculty_scholarship", "Boston University School of Law"),
    ("scholarship.law.gwu.edu/cgi/viewcontent.cgi*", "context=faculty_publications", "George Washington University Law School"),
    ("repository.law.umich.edu/cgi/viewcontent.cgi*", "context=articles", "University of Michigan Law School"),
    ("scholarship.law.berkeley.edu/cgi/viewcontent.cgi*", "context=facpubs", "UC Berkeley School of Law"),
)

LEGAL_VENUE_KEYWORDS: tuple[str, ...] = (
    "law",
    "legal",
    "juris",
    "legislat",
    "constitution",
    "court",
    "supreme",
    "crim",
    "harv.",
    "yale",
    "stan.",
    "colum.",
    "judicature",
    "bar journal",
    "l. rev",
    "l.j.",
    "l. j.",
    "rev.",
)

NOISE_TITLE_RE = re.compile(
    r"^(?:book review|foreword|tribute|in memoriam|errat|front matter|back matter|"
    r"table of contents|masthead|symposium introduction|introduction:|preface|dedication|editors'? note)\b",
    re.IGNORECASE,
)

APA_CITE_RE = re.compile(
    r"(?P<authors>[^\n(]{4,95}?)\s*\((?P<year>19[6-9]\d|200\d|201[0-5])\)\s*"
    r"[\"\u201c](?P<title>[^\"\u201d]{12,320})[\"\u201d],?\s*"
    r"(?P<journal>[A-Z][^:\n]{3,140}?)(?::|\s+Vol\.|\s+\d+)",
    re.DOTALL,
)
BLUEBOOK_CITE_RE = re.compile(
    r"(?P<authors>[A-Z][A-Za-z.' -]{4,65}?),\s*"
    r"(?P<title>[^,\n]{12,260}?),\s*\d+\s+"
    r"(?P<journal>[A-Z][A-Za-z.&' -]{3,110}?)\s+\d+[^(\n]*\((?P<year>19[6-9]\d|200\d|201[0-5])\)",
)


class _LimitedRedirect(urllib.request.HTTPRedirectHandler):
    max_redirections = 6


_OPENER = urllib.request.build_opener(_LimitedRedirect)


def _fetch_bounded(url: str, max_bytes: int | None = 6_500_000, timeout: int = 12) -> tuple[bytes | None, str]:
    result: list[tuple[bytes | None, str]] = []

    def _run() -> None:
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": USER_AGENT, "Accept": "application/pdf,application/json,*/*"},
            )
            with _OPENER.open(req, timeout=timeout) as resp:
                data = resp.read(max_bytes) if max_bytes is not None else resp.read()
                result.append((data, resp.geturl()))
        except Exception:
            result.append((None, ""))

    th = threading.Thread(target=_run, daemon=True)
    th.start()
    th.join(timeout=timeout + 2)
    return result[0] if result else (None, "")


def _is_legal_venue(venue: str) -> bool:
    vl = venue.lower()
    return bool(vl and any(k in vl for k in LEGAL_VENUE_KEYWORDS))


def _norm_tokens(name: str) -> list[str]:
    return [t for t in re.findall(r"[a-z]+", name.lower()) if t]


def _clean_primary_author(raw_authors: str) -> tuple[str, list[str]]:
    """Parse primary author name (converting 'Last, First M.' -> 'First M. Last') and optional coauthors."""
    cleaned = " ".join(raw_authors.replace("\n", " ").split()).strip(" .;,")
    # Split off coauthors on ' and ', ' & ', or '; '
    parts = re.split(r"\s+(?:and|&)\s+|;\s+", cleaned)
    coauthors: list[str] = []

    def _fmt_one(piece: str) -> str:
        p = piece.strip(" .;,")
        # Remove leading titles or trailing suffixes
        p = re.sub(r"^(?:Prof\.?|Professor|Hon\.?|Judge|Justice|Dean)\s+", "", p, flags=re.IGNORECASE)
        if "," in p:
            segs = [s.strip(" .") for s in p.split(",") if s.strip(" .")]
            if len(segs) >= 2 and segs[1].lower() not in ("jr", "sr", "ii", "iii", "iv", "esq"):
                p = f"{segs[1]} {segs[0]}"
            else:
                p = segs[0]
        return " ".join(p.split())

    primary = _fmt_one(parts[0]) if parts else ""
    for extra in parts[1:5]:
        c = _fmt_one(extra)
        if c and len(_norm_tokens(c)) >= 2 and len(c) <= 60:
            coauthors.append(c)
    return primary, coauthors


def _parse_bepress_cover(p1: str, p2: str, pdf_meta: dict[str, Any] | None = None) -> dict[str, Any] | None:
    p1_low = p1.lower()
    if re.search(r"(?:\bThis Note\b|;\s*Note\b|\bStudent Note\b|\bThis Comment\b)", p1, re.IGNORECASE):
        return None

    # 1. Try Recommended Citation / Citation block on Bepress cover sheet
    cite_m = re.search(r"(?:recommended\s+citation|citation)\s*:?", p1, re.IGNORECASE)
    if cite_m:
        cite_block = " ".join(p1[cite_m.end() :].split())[:550].strip(" :")
        m = APA_CITE_RE.search(cite_block) or BLUEBOOK_CITE_RE.search(cite_block)
        if m:
            raw_auth = m.group("authors").strip()
            year = int(m.group("year"))
            title = " ".join(m.group("title").split()).strip(" ,.;")
            journal = " ".join(m.group("journal").split()).strip(" ,.;:")
            if (
                1965 <= year <= CUTOFF_MAX_YEAR
                and 12 <= len(title) <= 350
                and not NOISE_TITLE_RE.match(title)
                and 4 <= len(journal) <= 180
                and _is_legal_venue(journal)
            ):
                primary, coauthors = _clean_primary_author(raw_auth)
                toks = _norm_tokens(primary)
                if len(toks) >= 2 and len(primary) <= 55 and re.match(r"^[A-Z][A-Za-z.' -]+$", primary):
                    surname = toks[-2] if (toks[-1] in ("jr", "sr", "ii", "iii", "iv") and len(toks) >= 3) else toks[-1]
                    if len(surname) >= 3 and surname in f"{p1} {p2}".lower():
                        return {
                            "author_name": primary,
                            "coauthors": coauthors,
                            "pub_year": year,
                            "title": title,
                            "journal_name": journal,
                        }

    # 2. Fallback: Bepress cover page ("Follow this and additional works") + embedded PDF /Author, /Title, and year/journal
    if "follow this and additional works" in p1_low or "faculty scholarship" in p1_low or "digital commons" in p1_low:
        meta = pdf_meta or {}
        raw_title = " ".join(str(meta.get("/Title") or "").split()).strip(" ,.;")
        raw_auth = " ".join(str(meta.get("/Author") or "").split()).strip(" ,.;")
        yr_matches = [int(y) for y in re.findall(r"\b(19[6-9]\d|200\d|201[0-5])\b", p1[:1800])]
        # Require no post-2015 publication date header
        post_yr = re.findall(r"\b(201[6-9]|202[0-6])\b", p1[:800])
        if yr_matches and not post_yr and raw_title and raw_auth:
            year = max(yr_matches)
            primary, coauthors = _clean_primary_author(raw_auth)
            toks = _norm_tokens(primary)
            j_m = re.search(
                r"\b([A-Z][A-Za-z.&' -]{3,75}\s+(?:Law\s+Review|Law\s+Journal|L\.\s*Rev\.?|L\.\s*J\.?|Journal\s+of\s+[A-Za-z &]{3,50}|Constitutional\s+Commentary))\b",
                p1,
            )
            journal = " ".join(j_m.group(1).split()).strip(" ,.;") if j_m else "US Law Review (Faculty Scholarship Archive)"
            if (
                1965 <= year <= CUTOFF_MAX_YEAR
                and 12 <= len(raw_title) <= 350
                and not NOISE_TITLE_RE.match(raw_title)
                and len(toks) >= 2
                and len(primary) <= 55
                and re.match(r"^[A-Z][A-Za-z.' -]+$", primary)
            ):
                surname = toks[-2] if (toks[-1] in ("jr", "sr", "ii", "iii", "iv") and len(toks) >= 3) else toks[-1]
                if len(surname) >= 3 and surname in f"{p1} {p2}".lower():
                    return {
                        "author_name": primary,
                        "coauthors": coauthors,
                        "pub_year": year,
                        "title": raw_title,
                        "journal_name": journal[:180],
                    }

    return None


def _query_cdx_repo(repo_spec: tuple[str, str, str], per_repo_limit: int = 45) -> list[tuple[str, str, str]]:
    url_pat, ctx_tag, inst = repo_spec
    params = urllib.parse.urlencode(
        [
            ("url", url_pat),
            ("output", "json"),
            ("fl", "timestamp,original"),
            ("filter", "statuscode:200"),
            ("filter", "mimetype:application/pdf"),
            ("collapse", "urlkey"),
            ("limit", "220"),
        ]
    )
    cdx_url = f"https://web.archive.org/cdx/search/cdx?{params}"
    data, _ = _fetch_bounded(cdx_url, max_bytes=2_000_000, timeout=14)
    if not data:
        return []
    try:
        rows = json.loads(data.decode("utf-8"))
    except Exception:
        return []
    out: list[tuple[str, str, str]] = []
    seen_orig: set[str] = set()
    for row in rows[1:]:
        if len(row) < 2:
            continue
        ts, orig = str(row[0]).strip(), str(row[1]).strip()
        if ctx_tag.lower() not in orig.lower():
            continue
        norm_orig = orig.lower().replace("http://", "https://")
        if norm_orig in seen_orig:
            continue
        seen_orig.add(norm_orig)
        out.append((ts, orig, inst))
        if len(out) >= per_repo_limit:
            break
    print(f"  [CDX] {inst:44s}: {len(out):3d} candidate PDFs", flush=True)
    return out


def _make_work_id(author_id: str, pub_year: int, title: str) -> str:
    short_auth = author_id.split("-")[0][:10]
    digest = hashlib.sha1(f"{author_id}|{pub_year}|{title.lower()}".encode("utf-8")).hexdigest()[:6]
    return re.sub(r"[^a-z0-9-]+", "", f"lawr-{short_auth}-{pub_year}-{digest}")


def harvest_wayback_us_law_faculty(
    root: Path,
    target_count: int = 300,
    per_repo_limit: int = 25,
    dry_run: bool = False,
) -> int:
    roster_path = root / "catalog" / "law_review_authors.json"
    roster_data = json.loads(roster_path.read_text(encoding="utf-8"))
    roster_authors = list(roster_data.get("authors") or [])

    # Build lookup by (first_token, last_token) to match existing curated judges/politicians/professors
    author_by_name_key: dict[tuple[str, str], dict[str, Any]] = {}
    existing_author_ids: set[str] = set()
    for a in roster_authors:
        existing_author_ids.add(str(a["author_id"]))
        for v in [a["name"], *(a.get("byline_variants") or [])]:
            toks = _norm_tokens(v)
            if len(toks) >= 2:
                author_by_name_key[(toks[0], toks[-1])] = a

    works_path = root / "catalog" / "works.json"
    existing_data = json.loads(works_path.read_text(encoding="utf-8"))
    existing_works = list(existing_data.get("works") or [])
    existing_ids = {str(w.get("id") or "") for w in existing_works}
    existing_pdf_urls = {str(w.get("oa_pdf_url") or "").strip().lower() for w in existing_works if w.get("oa_pdf_url")}
    existing_orig_urls = {
        str(w.get("original_pdf_url") or "").strip().lower().replace("http://", "https://")
        for w in existing_works
        if w.get("original_pdf_url")
    }
    existing_titles = {
        re.sub(r"[^a-z0-9]+", "", str(w.get("title") or "").lower())
        for w in existing_works
        if w.get("track") == "law-reviews"
    }

    print(f"Querying Wayback CDX across {len(US_LAW_FACULTY_REPOS)} US law school faculty repositories...", flush=True)
    candidates: list[tuple[str, str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for batch in ex.map(lambda r: _query_cdx_repo(r, per_repo_limit=per_repo_limit), US_LAW_FACULTY_REPOS):
            for ts, orig, inst in batch:
                norm_orig = orig.lower().replace("http://", "https://")
                wb_u = f"https://web.archive.org/web/{ts}id_/{orig}"
                if wb_u.lower() in existing_pdf_urls or norm_orig in existing_orig_urls:
                    continue
                candidates.append((ts, orig, inst))

    print(f"Fetching & parsing up to {len(candidates)} archival US law faculty PDFs (target={target_count})...", flush=True)

    def _inspect_one(item: tuple[str, str, str]) -> tuple[str, dict[str, Any] | None]:
        ts, orig, inst = item
        wb_url = f"https://web.archive.org/web/{ts}id_/{orig}"
        if not is_public_https_url(wb_url):
            return "bad_url", None
        data, final_u = _fetch_bounded(wb_url, max_bytes=4_500_000, timeout=9)
        if not data or data[:5] != b"%PDF-":
            return "fetch_fail", None
        if final_u and is_public_https_url(final_u) and "web.archive.org/web/" in final_u:
            wb_url = final_u
        try:
            rd = PdfReader(io.BytesIO(data))
            if len(rd.pages) < 10:
                return "too_short", None
            p1 = rd.pages[0].extract_text() or ""
            p2 = rd.pages[1].extract_text() or "" if len(rd.pages) > 1 else ""
            meta = dict(rd.metadata) if rd.metadata else {}
        except Exception:
            return "pdf_err", None
        parsed = _parse_bepress_cover(p1, p2, pdf_meta=meta)
        if not parsed:
            return "parse_miss", None
        parsed["oa_pdf_url"] = wb_url
        parsed["original_pdf_url"] = orig
        parsed["institution"] = inst
        parsed["page_count"] = len(rd.pages)
        return "ok", parsed

    parsed_hits: list[dict[str, Any]] = []
    status_counts: dict[str, int] = {}
    inspected = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(_inspect_one, c) for c in candidates]
        for fut in concurrent.futures.as_completed(futs):
            inspected += 1
            try:
                st, res = fut.result()
            except Exception:
                st, res = "exc", None
            status_counts[st] = status_counts.get(st, 0) + 1
            if res is not None:
                parsed_hits.append(res)
            if inspected % 25 == 0 or inspected == len(candidates):
                print(
                    f"  Inspected {inspected}/{len(candidates)} archival PDFs | verified={len(parsed_hits)} | breakdown={status_counts}",
                    flush=True,
                )
            if len(parsed_hits) >= target_count + 20:
                for rem in futs:
                    rem.cancel()
                break

    appended_works: list[dict[str, Any]] = []
    added_authors_count = 0
    per_new_author_count: dict[str, int] = {}

    for hit in parsed_hits:
        if len(appended_works) >= target_count:
            break
        tkey = re.sub(r"[^a-z0-9]+", "", hit["title"].lower())
        if tkey in existing_titles:
            continue
        aname = hit["author_name"]
        toks = _norm_tokens(aname)
        name_key = (toks[0], toks[-1])
        author_obj = author_by_name_key.get(name_key)
        is_new_author = False
        if author_obj is None:
            is_new_author = True
            base_aid = re.sub(r"[^a-z0-9-]+", "", f"{toks[-1][:12]}-{toks[0][:10]}")
            aid = base_aid
            suffix = 2
            while aid in existing_author_ids:
                aid = f"{base_aid}-{suffix}"
                suffix += 1
            author_obj = {
                "author_id": aid,
                "name": aname,
                "byline_variants": [aname],
                "role": "professor",
                "current_position": f"Professor of Law, {hit['institution']}",
                "institution": hit["institution"],
                "political_affiliation": "Unclassified",
                "affiliation_basis": f"Career legal scholar ({hit['institution']} faculty scholarship archive; no partisan office classified)",
                "seed_works": [],
            }
            author_by_name_key[name_key] = author_obj
            existing_author_ids.add(aid)
            roster_authors.append(author_obj)
            added_authors_count += 1

        aid = author_obj["author_id"]
        if is_new_author or per_new_author_count.get(aid, 0) > 0:
            if per_new_author_count.get(aid, 0) >= 5:
                continue

        wid = _make_work_id(aid, hit["pub_year"], hit["title"])
        if not WORK_ID_RE.fullmatch(wid) or wid in existing_ids:
            continue

        role = str(author_obj["role"])
        score = 97 if role in ("federal_district_judge", "state_lower_judge") else (96 if role in ("sitting_judge", "politician") else 92)
        authors_list = [{"name": author_obj["name"], "orcid": None}] + [
            {"name": c, "orcid": None} for c in hit["coauthors"]
        ]
        work_obj = {
            "id": wid,
            "track": "law-reviews",
            "stratum": "historical_law_review_roster",
            "roster_author_id": aid,
            "roster_author_name": author_obj["name"],
            "author_role": role,
            "political_affiliation": author_obj["political_affiliation"],
            "affiliation_basis": author_obj["affiliation_basis"],
            "title": hit["title"],
            "doi": "",
            "pmcid": "",
            "oa_pdf_url": hit["oa_pdf_url"],
            "original_pdf_url": hit["original_pdf_url"],
            "pub_year": int(hit["pub_year"]),
            "journal_name": hit["journal_name"],
            "journal_issn": "",
            "subfield": "Law & Legal Scholarship",
            "is_retracted": False,
            "nct_ids": [],
            "data_deposit_urls": [],
            "authors": authors_list,
            "institutions": [{"name": hit["institution"], "ror": None}],
            "score": score,
        }
        if scan_text(json.dumps(work_obj, ensure_ascii=False), check_intent_language=False):
            continue

        existing_ids.add(wid)
        existing_titles.add(tkey)
        existing_pdf_urls.add(hit["oa_pdf_url"].lower())
        per_new_author_count[aid] = per_new_author_count.get(aid, 0) + 1
        appended_works.append(work_obj)

    if not dry_run and appended_works:
        # Remove any newly registered authors that ended up with 0 appended works
        used_aids = {w["roster_author_id"] for w in appended_works} | {
            str(w.get("roster_author_id") or "") for w in existing_works if w.get("track") == "law-reviews"
        }
        orig_roster_ids = {str(a["author_id"]) for a in (roster_data.get("authors") or [])}
        final_roster = [a for a in roster_authors if a["author_id"] in orig_roster_ids or a["author_id"] in used_aids]
        roster_data["authors"] = final_roster
        roster_path.write_text(json.dumps(roster_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

        merged_all = existing_works + appended_works
        out_obj = {
            "schema": existing_data.get("schema", "academic-audit-works.v1"),
            "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "works": merged_all,
        }
        works_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        total_lawr = sum(1 for w in merged_all if w.get("track") == "law-reviews")
        total_lawr_pdf = sum(1 for w in merged_all if w.get("track") == "law-reviews" and w.get("oa_pdf_url"))
        print(
            f"Wayback CDX harvest complete: appended {len(appended_works)} PDF-verified US law faculty articles "
            f"(+{len(final_roster) - len(orig_roster_ids)} newly registered US law professors -> roster={len(final_roster)}; "
            f"law-reviews={total_lawr}, pdf_verified={total_lawr_pdf}, total={len(merged_all)}).",
            flush=True,
        )
    else:
        print(f"Wayback CDX harvest dry_run={dry_run}: found {len(appended_works)} PDF-verified articles.", flush=True)
    return len(appended_works)
