#!/usr/bin/env python3
"""Automated historical (>10-year-old) law review PDF plagiarism & attribution screener.

Downloads verified `oa_pdf_url` entries for `law-reviews` works into `.desk/cache/<work-id>/`,
extracts unquoted analytical prose passages (excluding primary legal authorities and quoted spans),
screens for pairwise 8-gram cross-document overlap and earlier Crossref literature matches, and
reports candidate unattributed overlaps alongside verified footnote-attributed controls.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.law_review_forensics import count_on_file_with_author, extract_bluebook_citations  # noqa: E402
from forensics.law_review_overlap import _max_contiguous_word_run, _ngram_containment  # noqa: E402
from forensics.source_anchor import extract_pdf_pages_text, fetch_oa_pdf  # noqa: E402
from forensics.stat_consistency import verify_nhst  # noqa: E402

USER_AGENT = "academic-audit/1.0 (+https://github.com/ambientchiefbridge-cmd/academic-audit; mailto:academic-audit@users.noreply.github.com)"
WORD_RE = re.compile(r"[a-z0-9']+")
NHST_T_RE = re.compile(r"\bt\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(-?\d+(?:\.\d+)?)\s*,\s*p\s*([=<>])\s*(0?\.\d+)", re.IGNORECASE)
NHST_F_RE = re.compile(r"\bF\s*\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*,\s*p\s*([=<>])\s*(0?\.\d+)", re.IGNORECASE)
NHST_CHI2_RE = re.compile(r"(?:\u03c72|chi2|chi-square)\s*\(\s*(\d+(?:\.\d+)?)\s*\)\s*=\s*(\d+(?:\.\d+)?)\s*,\s*p\s*([=<>])\s*(0?\.\d+)", re.IGNORECASE)
LEGAL_CITE_NOISE_RE = re.compile(
    r"(?:\b\d+\s+(?:U\.S\.|S\.\s*Ct\.|F\.2d|F\.3d|F\.\s*Supp\.|U\.S\.C\.)\b|\bRestatement\b|\bFed\.\s*R\.\b)",
    re.IGNORECASE,
)
FOOTNOTE_ARTICLE_RE = re.compile(
    r"([A-Z][A-Za-z.' -]{2,35}),\s+([A-Z][^,]{12,95}),\s+\d+\s+[A-Z][A-Za-z.&' ]{3,35}\s+L\.\s*(?:Rev|J)\.?\s+\d+\s*\((\d{4})\)"
)


def _words(text: str) -> list[str]:
    return WORD_RE.findall(text.lower())


def _extract_unquoted_sentences(pages: list[str]) -> list[dict[str, Any]]:
    """Extract distinctive unquoted analytical sentences (>= 22 words) from PDF body pages."""
    out: list[dict[str, Any]] = []
    for pno, ptxt in enumerate(pages, start=1):
        # Skip Bepress cover page (page 1 when it contains "Follow this and additional works")
        if pno == 1 and "follow this and additional works" in ptxt.lower():
            continue
        # Remove double-quoted segments before scanning unquoted body text
        no_quotes = re.sub(r'"[^"]{10,600}"', " ", ptxt)
        for sent in re.split(r"(?<=[.!?])\s+", no_quotes):
            s = sent.strip()
            wc = len(_words(s))
            if wc < 24 or wc > 85:
                continue
            if LEGAL_CITE_NOISE_RE.search(s):
                continue
            if sum(c.isdigit() for c in s) > 8:
                continue
            # Prefer declarative prose over footnote lists
            if re.match(r"^(?:See|Id\.|Supra|Infra|\d+\s+)", s, re.IGNORECASE):
                continue
            out.append({"page": pno, "word_count": wc, "text": s})
    return out


def _crossref_prior_check(phrase: str, target_year: int, target_surnames: set[str]) -> list[dict[str, Any]]:
    """Query Crossref for earlier (<= target_year - 1) works matching a distinctive analytical phrase."""
    url = (
        "https://api.crossref.org/works?"
        + urllib.parse.urlencode(
            {
                "rows": "3",
                "filter": f"until-pub-date:{target_year - 1}-12-31",
                "query.bibliographic": phrase[:180],
            }
        )
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=14) as resp:
            items = (json.loads(resp.read().decode("utf-8")).get("message") or {}).get("items") or []
    except Exception:
        return []
    hits: list[dict[str, Any]] = []
    p_words = set(_words(phrase))
    for it in items:
        auths = [str(a.get("family") or "").lower() for a in (it.get("author") or [])]
        if any(a in target_surnames for a in auths):
            continue
        title = " ".join(it.get("title") or [])
        abstract = re.sub(r"<[^>]+>", " ", str(it.get("abstract") or ""))
        cand_words = set(_words(f"{title} {abstract}"))
        overlap = len(p_words & cand_words) / max(1, len(p_words))
        if overlap >= 0.45 and len(abstract) > 80:
            dp = (it.get("issued") or {}).get("date-parts") or [[0]]
            hits.append(
                {
                    "doi": str(it.get("DOI") or ""),
                    "year": int(dp[0][0]) if dp and dp[0] else 0,
                    "title": title[:120],
                    "authors": auths,
                    "token_overlap": round(overlap, 3),
                }
            )
    return hits


def _nhst_scan_pdf(full_text: str) -> tuple[int, int]:
    """Scan empirical law-review PDFs for NHST t/F/chi2 test statistics and return (scanned, flagged)."""
    norm = full_text.replace("\u2212", "-")
    scanned = 0
    flagged = 0
    for m in NHST_T_RE.finditer(norm):
        scanned += 1
        try:
            res = verify_nhst("t", float(m.group(2)), float(m.group(4)), m.group(3), df1=float(m.group(1)), p_decimals=max(2, len(m.group(4)) - 1))
            if res.get("verdict_code") != "REPRODUCED_CLEAN":
                flagged += 1
        except Exception:
            pass
    for m in NHST_F_RE.finditer(norm):
        scanned += 1
        try:
            res = verify_nhst("f", float(m.group(3)), float(m.group(5)), m.group(4), df1=float(m.group(1)), df2=float(m.group(2)), p_decimals=max(2, len(m.group(5)) - 1))
            if res.get("verdict_code") != "REPRODUCED_CLEAN":
                flagged += 1
        except Exception:
            pass
    for m in NHST_CHI2_RE.finditer(norm):
        scanned += 1
        try:
            res = verify_nhst("chi2", float(m.group(2)), float(m.group(4)), m.group(3), df1=float(m.group(1)), p_decimals=max(2, len(m.group(4)) - 1))
            if res.get("verdict_code") != "REPRODUCED_CLEAN":
                flagged += 1
        except Exception:
            pass
    return scanned, flagged


def _openalex_prior_and_self_check(
    phrase: str,
    title: str,
    target_year: int,
    target_surnames: set[str],
    author_name: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Query OpenAlex for earlier disjoint-author legal scholarship and same-author prior works."""
    prior_leads: list[dict[str, Any]] = []
    self_leads: list[dict[str, Any]] = []
    try:
        q_url = (
            "https://api.openalex.org/works?"
            + urllib.parse.urlencode(
                {
                    "search": phrase[:140],
                    "filter": f"publication_year:<{target_year}",
                    "per-page": "3",
                }
            )
        )
        req = urllib.request.Request(q_url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            results = json.loads(resp.read().decode("utf-8")).get("results") or []
        p_words = set(_words(phrase))
        for it in results:
            auths = [
                str((a.get("author") or {}).get("display_name") or "").split()[-1].lower()
                for a in (it.get("authorships") or [])
                if (a.get("author") or {}).get("display_name")
            ]
            cand_title = str(it.get("display_name") or "")
            ov = len(p_words & set(_words(cand_title))) / max(1, min(len(p_words), 12))
            if ov >= 0.35 and not any(a in target_surnames for a in auths):
                prior_leads.append(
                    {
                        "openalex_id": str(it.get("id") or ""),
                        "doi": str(it.get("doi") or ""),
                        "year": int(it.get("publication_year") or 0),
                        "title": cand_title[:120],
                    }
                )
    except Exception:
        pass

    if author_name and title:
        try:
            s_url = (
                "https://api.openalex.org/works?"
                + urllib.parse.urlencode(
                    {
                        "search": f"{author_name} {title[:80]}",
                        "filter": f"publication_year:<{target_year}",
                        "per-page": "4",
                    }
                )
            )
            req = urllib.request.Request(s_url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=12) as resp:
                results = json.loads(resp.read().decode("utf-8")).get("results") or []
            t_words = {w for w in _words(title) if len(w) >= 4}
            for it in results:
                auths = [
                    str((a.get("author") or {}).get("display_name") or "").split()[-1].lower()
                    for a in (it.get("authorships") or [])
                    if (a.get("author") or {}).get("display_name")
                ]
                if not any(a in target_surnames for a in auths):
                    continue
                cand_title = str(it.get("display_name") or "")
                c_words = {w for w in _words(cand_title) if len(w) >= 4}
                if t_words and c_words and (len(t_words & c_words) / max(1, len(t_words))) >= 0.45:
                    self_leads.append(
                        {
                            "openalex_id": str(it.get("id") or ""),
                            "doi": str(it.get("doi") or ""),
                            "year": int(it.get("publication_year") or 0),
                            "title": cand_title[:120],
                        }
                    )
        except Exception:
            pass

    return prior_leads, self_leads


def _role_matches(actual: str, requested: str) -> bool:
    rf = requested.strip().lower()
    if rf in ("", "all"):
        return True
    ar = str(actual or "").lower()
    if rf == "lower_judges":
        return ar in ("federal_district_judge", "state_lower_judge")
    if rf in ("sitting_judge", "all_judges"):
        return ar in ("sitting_judge", "federal_district_judge", "state_lower_judge")
    return ar == rf


def _extract_cited_prior_articles(pages: list[str], target_year: int) -> list[dict[str, Any]]:
    """Extract cited pre-publication secondary law review articles from footnotes."""
    seen: set[str] = set()
    cited: list[dict[str, Any]] = []
    for ptxt in pages:
        for m in FOOTNOTE_ARTICLE_RE.finditer(ptxt):
            auth, title, yr_s = m.group(1).strip(), m.group(2).strip(), m.group(3)
            yr = int(yr_s)
            if yr >= target_year or yr < 1965:
                continue
            key = f"{auth.lower()}|{yr}|{title[:30].lower()}"
            if key in seen:
                continue
            seen.add(key)
            cited.append({"author": auth, "title": title, "year": yr})
            if len(cited) >= 12:
                return cited
    return cited


def screen_law_reviews(
    root: Path,
    limit: int = 12,
    affiliation: str = "all",
    role: str = "all",
    crossref_queries_per_doc: int = 2,
) -> dict[str, Any]:
    works_data = json.loads((root / "catalog" / "works.json").read_text(encoding="utf-8"))
    lawr = [
        w for w in (works_data.get("works") or [])
        if w.get("track") == "law-reviews"
        and w.get("oa_pdf_url")
        and int(w.get("pub_year") or 9999) <= 2015
        and (affiliation == "all" or str(w.get("political_affiliation") or "").lower() == affiliation.lower())
        and _role_matches(str(w.get("author_role") or ""), role)
    ]
    selected = lawr[:limit]

    # Build 8-gram inverted index and 3-cite Bluebook authority sequence index across screened PDFs
    shingle_index: dict[tuple[str, ...], list[tuple[str, int]]] = defaultdict(list)
    cite3_index: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    doc_summaries: list[dict[str, Any]] = []
    cache_root = root / ".desk" / "cache"

    for w in selected:
        wid = w["id"]
        cdir = cache_root / wid
        mirrors = [w["original_pdf_url"]] if w.get("original_pdf_url") and w["original_pdf_url"] != w["oa_pdf_url"] else []
        try:
            raw, _, sha, used_url = fetch_oa_pdf(w["oa_pdf_url"], cdir, source_id=f"pdf_{wid}", mirror_urls=mirrors)
            pages = extract_pdf_pages_text(raw)
        except Exception as exc:
            print(f"SKIP {wid}: PDF fetch/parse error: {exc}", flush=True)
            continue

        unquoted = _extract_unquoted_sentences(pages)
        for pno, ptxt in enumerate(pages, start=1):
            if pno == 1 and "follow this and additional works" in ptxt.lower():
                continue
            no_q = re.sub(r'"[^"]{10,600}"', " ", ptxt)
            wlist = _words(no_q)
            seen_local: set[tuple[str, ...]] = set()
            for i in range(0, max(0, len(wlist) - 8), 2):
                gram = tuple(wlist[i : i + 8])
                if gram in seen_local:
                    continue
                seen_local.add(gram)
                shingle_index[gram].append((wid, pno))

        # Sample distinctive unquoted analytical sentences across early/mid/late sections
        surnames = {str(a.get("name") or "").split()[-1].lower() for a in (w.get("authors") or []) if a.get("name")}
        if w.get("roster_author_name"):
            surnames.add(str(w["roster_author_name"]).split()[-1].lower())
        cr_leads: list[dict[str, Any]] = []
        if unquoted and crossref_queries_per_doc > 0:
            step = max(1, len(unquoted) // max(1, crossref_queries_per_doc))
            samples = [unquoted[min(len(unquoted) - 1, i * step)] for i in range(min(crossref_queries_per_doc, len(unquoted)))]
            for smp in samples:
                time.sleep(0.2)
                hits = _crossref_prior_check(smp["text"], int(w["pub_year"]), surnames)
                if hits:
                    cr_leads.append({"page": smp["page"], "excerpt": smp["text"][:160], "hits": hits})

        cited_prior = _extract_cited_prior_articles(pages, int(w["pub_year"]))
        full_pdf_text = "\n".join(pages)
        bb_cites = extract_bluebook_citations(full_pdf_text)
        dedup_keys: list[str] = []
        for c in bb_cites:
            ck = str(c.get("canonical_key") or "")
            if ck and (not dedup_keys or dedup_keys[-1] != ck):
                dedup_keys.append(ck)
        seen_c3: set[tuple[str, str, str]] = set()
        for idx_c in range(max(0, len(dedup_keys) - 2)):
            tri = (dedup_keys[idx_c], dedup_keys[idx_c + 1], dedup_keys[idx_c + 2])
            if len(set(tri)) == 3 and tri not in seen_c3:
                seen_c3.add(tri)
                cite3_index[tri].append(wid)
        nhst_scanned, nhst_flagged = _nhst_scan_pdf(full_pdf_text)
        on_file_count = count_on_file_with_author(full_pdf_text)
        oa_prior_leads: list[dict[str, Any]] = []
        self_recyc_leads: list[dict[str, Any]] = []
        if unquoted and crossref_queries_per_doc > 0:
            time.sleep(0.15)
            oa_prior_leads, self_recyc_leads = _openalex_prior_and_self_check(
                unquoted[0]["text"],
                str(w.get("title") or ""),
                int(w["pub_year"]),
                surnames,
                str(w.get("roster_author_name") or ""),
            )
        rec = {
            "work_id": wid,
            "author": w.get("roster_author_name"),
            "role": w.get("author_role"),
            "political_affiliation": w.get("political_affiliation"),
            "pub_year": w.get("pub_year"),
            "journal_name": w.get("journal_name"),
            "title": w.get("title"),
            "oa_pdf_url": used_url,
            "sha256": sha,
            "page_count": len(pages),
            "unquoted_analytical_sentences": len(unquoted),
            "bluebook_citations_count": len(bb_cites),
            "on_file_with_author_mentions": on_file_count,
            "nhst_candidates_scanned": nhst_scanned,
            "nhst_flagged_count": nhst_flagged,
            "cited_prior_law_review_articles": cited_prior,
            "crossref_prior_leads": cr_leads,
            "openalex_prior_leads": oa_prior_leads,
            "self_recycling_leads": self_recyc_leads,
        }
        doc_summaries.append(rec)
        print(
            f"SCREENED {wid:26s} | {str(w.get('political_affiliation')):12s} | {str(w.get('author_role')):22s} | {w.get('pub_year')} | "
            f"pages={len(pages):3d} | unquoted={len(unquoted):4d} | cited_prior={len(cited_prior):2d} | cr_leads={len(cr_leads)}",
            flush=True,
        )

    # Aggregate pairwise 8-gram hits between distinct authors
    pair_counts: dict[tuple[str, str], int] = defaultdict(int)
    pair_examples: dict[tuple[str, str], list[str]] = defaultdict(list)
    by_wid = {d["work_id"]: d for d in doc_summaries}
    for gram, occs in shingle_index.items():
        wids = sorted({wid for wid, _ in occs})
        if len(wids) < 2 or len(wids) > 4:
            continue
        for i in range(len(wids)):
            for j in range(i + 1, len(wids)):
                a, b = wids[i], wids[j]
                if by_wid[a]["author"] == by_wid[b]["author"]:
                    continue
                pair_counts[(a, b)] += 1
                if len(pair_examples[(a, b)]) < 5:
                    pair_examples[(a, b)].append(" ".join(gram))

    pairwise_hits = [
        {"work_a": a, "work_b": b, "shared_8grams": cnt, "samples": pair_examples[(a, b)]}
        for (a, b), cnt in sorted(pair_counts.items(), key=lambda x: -x[1])
        if cnt >= 4
    ]
    fn_pair_counts: dict[tuple[str, str], int] = defaultdict(int)
    fn_pair_samples: dict[tuple[str, str], list[list[str]]] = defaultdict(list)
    for tri, wids in cite3_index.items():
        uniq = sorted(set(wids))
        if len(uniq) < 2 or len(uniq) > 5:
            continue
        for i in range(len(uniq)):
            for j in range(i + 1, len(uniq)):
                a, b = uniq[i], uniq[j]
                if by_wid[a]["author"] == by_wid[b]["author"]:
                    continue
                fn_pair_counts[(a, b)] += 1
                if len(fn_pair_samples[(a, b)]) < 5:
                    fn_pair_samples[(a, b)].append(list(tri))
    pairwise_fn_hits = [
        {"work_a": a, "work_b": b, "shared_3cite_windows": cnt, "samples": fn_pair_samples[(a, b)]}
        for (a, b), cnt in sorted(fn_pair_counts.items(), key=lambda x: -x[1])
        if cnt >= 2
    ]
    report = {
        "screened_count": len(doc_summaries),
        "pairwise_8gram_hits": pairwise_hits,
        "pairwise_footnote_sequence_hits": pairwise_fn_hits,
        "documents": doc_summaries,
    }
    out_path = cache_root / "law_review_screen_summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Screened {len(doc_summaries)} PDFs; pairwise_8gram_hits(>=4)={len(pairwise_hits)}; saved to {out_path}")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Screen cached >10-year-old law review PDFs for overlap leads.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--affiliation", default="all")
    parser.add_argument("--role", default="all")
    parser.add_argument("--crossref-queries", type=int, default=2)
    args = parser.parse_args(argv)
    screen_law_reviews(
        root=Path(args.root),
        limit=args.limit,
        affiliation=args.affiliation,
        role=args.role,
        crossref_queries_per_doc=args.crossref_queries,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
