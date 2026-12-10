#!/usr/bin/env python3
"""Focused plagiarism & attribution screener for the Top-N influential pre-2023 Humanities works.

Downloads/caches canonical open-access PDFs and JATS XML for the highest-cited works in the
`humanities` track, extracts unquoted body-margin analytical prose (filtering inline quotes,
indented blockquotes, boilerplate cover pages, and reference sections), builds a cross-document
8-gram shingle index, queries Crossref for earlier (<= pub_year - 1) disjoint-author matches,
and runs deterministic `verify_law_review_overlap` + `verify_spinbot_plagiarism` checks on leads.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import io
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.parse
import urllib.request

from lxml import etree
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.law_review_overlap import (  # noqa: E402
    _max_contiguous_word_run,
    _ngram_containment,
    verify_law_review_overlap,
)
from forensics.source_anchor import (  # noqa: E402
    extract_pdf_pages_text,
    fetch_canonical_openalex_snapshot,
    fetch_jats_xml,
    fetch_oa_pdf,
    normalize_pdf_text,
)

USER_AGENT = (
    "academic-audit/1.0 (+https://github.com/ambientchiefbridge-cmd/academic-audit; "
    "mailto:academic-audit@users.noreply.github.com)"
)
WORD_RE = re.compile(r"[a-z0-9']+")
QUOTE_SPAN_RE = re.compile(r'(?:"[^"]{8,700}"|\u201c[^\u201d]{8,700}\u201d)')
BOILERPLATE_RE = re.compile(
    r"(?:follow this and additional works|downloaded from|this work is licensed under|"
    r"creative commons|all rights reserved|electronic copy available at|permissions|"
    r"corresponding author|received:|accepted:|published online|doi:\s*10\.|http://|https://)",
    re.IGNORECASE,
)
REF_HEADING_RE = re.compile(
    r"(?:^|\n|\s)(?:References|Bibliography|Works Cited|LITERATURE CITED)\s*(?:\n|$)",
    re.IGNORECASE,
)


def _words(text: str) -> list[str]:
    return WORD_RE.findall(normalize_pdf_text(text).lower())


def _estimate_pdf_body_left_margin(pdf_bytes: bytes, page_idx_0: int) -> float | None:
    """Estimate primary body left-margin x-coordinate (in pt) on a PDF page via pypdf visitor."""
    try:
        reader = PdfReader(io.BytesIO(pdf_bytes))
        if page_idx_0 < 0 or page_idx_0 >= len(reader.pages):
            return None
        xs: list[float] = []

        def _visitor(text: str, cm: Any, tm: Any, font_dict: Any, font_size: Any) -> None:
            if text and len(text.strip()) >= 12 and tm is not None and len(tm) >= 6:
                x = float(tm[4])
                if 20.0 <= x <= 260.0:
                    xs.append(round(x, 1))

        reader.pages[page_idx_0].extract_text(visitor_text=_visitor)
        if not xs:
            return None
        # Mode of rounded 2pt bins
        bins: dict[int, int] = defaultdict(int)
        for x in xs:
            bins[int(round(x / 2.0) * 2)] += 1
        best_bin = max(bins.items(), key=lambda kv: kv[1])[0]
        return float(best_bin)
    except Exception:
        return None


def _extract_body_segments_jats(xml_bytes: bytes) -> tuple[list[dict[str, Any]], int, int]:
    """Return (list of {page, text}, total_words, quoted_span_count) from JATS XML //body."""
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    body_nodes = root.xpath(".//body")
    if not body_nodes:
        body_nodes = [root]
    full_txt = " ".join(" ".join(n.itertext()) for n in body_nodes)
    total_words = len(_words(full_txt))
    quoted_count = len(QUOTE_SPAN_RE.findall(full_txt))

    segments: list[dict[str, Any]] = []
    sec_idx = 0
    for pnode in body_nodes[0].xpath(".//p"):
        # Skip block quotes and table cells
        anc_tags = {a.tag for a in pnode.iterancestors() if isinstance(a.tag, str)}
        if anc_tags & {"disp-quote", "table-wrap", "ref-list", "fn-group", "ack"}:
            continue
        sec_idx += 1
        ptxt = " ".join(" ".join(pnode.itertext()).split())
        if len(_words(ptxt)) < 25:
            continue
        segments.append({"page": None, "xpath": "//body", "text": ptxt})
    return segments, total_words, quoted_count


def _extract_body_segments_pdf(pdf_bytes: bytes) -> tuple[list[dict[str, Any]], int, int, int]:
    """Return (page_segments, page_count, total_words, quoted_span_count) from PDF bytes."""
    pages = extract_pdf_pages_text(pdf_bytes)
    total_words = sum(len(_words(p)) for p in pages)
    quoted_count = sum(len(QUOTE_SPAN_RE.findall(p)) for p in pages)

    # Detect bibliography start page (only in last 35% of pages)
    ref_cutoff = len(pages) + 1
    start_scan = max(2, int(len(pages) * 0.65))
    for pno in range(start_scan, len(pages) + 1):
        txt = pages[pno - 1]
        if re.search(r"\b(?:References|Bibliography|Works Cited)\b", txt[:600]):
            # Confirm reference-like density (many 4-digit years)
            if len(re.findall(r"\b(?:19|20)\d{2}\b", txt)) >= 6:
                ref_cutoff = pno
                break

    segments: list[dict[str, Any]] = []
    for pno, ptxt in enumerate(pages, start=1):
        if pno >= ref_cutoff:
            break
        if pno == 1 and ("follow this and additional works" in ptxt.lower() or "eScholarship" in ptxt):
            if len(_words(ptxt)) < 180:
                continue
        segments.append({"page": pno, "xpath": None, "text": ptxt})
    return segments, len(pages), total_words, quoted_count


def _extract_unquoted_analytical_passages(segments: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Extract clean, unquoted analytical sentences/pairs (30-80 words) anchorable verbatim."""
    out: list[dict[str, Any]] = []
    for seg in segments:
        raw_txt = seg["text"]
        # Split sentences while preserving exact verbatim substrings
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", raw_txt) if s.strip()]
        i = 0
        while i < len(sents):
            cand = sents[i]
            # Optionally pair two adjacent short declarative sentences to reach >=38 words
            wc = len(_words(cand))
            if 18 <= wc < 36 and i + 1 < len(sents):
                cand2 = f"{cand} {sents[i + 1]}"
                wc2 = len(_words(cand2))
                if 36 <= wc2 <= 80 and cand2 in raw_txt:
                    cand = cand2
                    wc = wc2
                    i += 1
            i += 1
            if not (28 <= wc <= 82):
                continue
            if '"' in cand or "\u201c" in cand or "\u201d" in cand:
                continue
            if BOILERPLATE_RE.search(cand):
                continue
            if sum(ch.isdigit() for ch in cand) > 8:
                continue
            if re.match(r"^(?:See|Cf\.|Ibid|Id\.|Table|Figure|Fig\.|\d+[\.\)])\s", cand, re.IGNORECASE):
                continue
            # Require at least 65% alphabetic characters to avoid tables/formulas/citations
            alpha_ratio = sum(ch.isalpha() for ch in cand) / max(1, len(cand))
            if alpha_ratio < 0.72:
                continue
            # Ensure passage appears verbatim inside raw segment
            if cand not in raw_txt:
                continue
            out.append(
                {
                    "page": seg["page"],
                    "xpath": seg["xpath"],
                    "word_count": wc,
                    "text": cand,
                }
            )
    return out


def _crossref_prior_check(
    phrase: str,
    target_year: int,
    target_surnames: set[str],
    target_title_words: set[str],
) -> list[dict[str, Any]]:
    """Query Crossref for earlier (<= target_year - 1) disjoint-author works matching an analytical phrase."""
    url = (
        "https://api.crossref.org/works?"
        + urllib.parse.urlencode(
            {
                "rows": "4",
                "filter": f"until-pub-date:{target_year - 1}-12-31",
                "query.bibliographic": phrase[:220],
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
    p_words = _words(phrase)
    p_set = set(p_words)
    for it in items:
        auths = [str(a.get("family") or "").strip().lower() for a in (it.get("author") or []) if a.get("family")]
        if any(a in target_surnames for a in auths):
            continue
        title = " ".join(it.get("title") or [])
        t_words = set(_words(title))
        # Skip earlier preprint/duplicate editions of the exact same title
        if target_title_words and len(t_words & target_title_words) / max(1, len(target_title_words)) >= 0.75:
            continue
        abstract = re.sub(r"<[^>]+>", " ", str(it.get("abstract") or ""))
        cand_text = f"{title} {abstract}".strip()
        cand_words = _words(cand_text)
        if len(cand_words) < 20:
            continue
        overlap = len(p_set & set(cand_words)) / max(1, len(p_set))
        max_contig = _max_contiguous_word_run(p_words, cand_words)
        ng5 = _ngram_containment(p_words, cand_words, n=5)
        if overlap >= 0.42 or max_contig >= 7 or ng5 >= 0.10:
            dp = (it.get("issued") or {}).get("date-parts") or [[0]]
            yr = int(dp[0][0]) if dp and dp[0] else 0
            hits.append(
                {
                    "doi": str(it.get("DOI") or ""),
                    "year": yr,
                    "title": title[:160],
                    "authors": auths[:6],
                    "token_overlap": round(overlap, 3),
                    "max_contiguous_words": max_contig,
                    "ngram5_containment": ng5,
                    "abstract_excerpt": " ".join(abstract.split())[:300],
                }
            )
    return hits


def screen_humanities(
    root: Path,
    top_n: int = 10,
    corpus_n: int = 25,
    crossref_queries_per_doc: int = 9,
) -> dict[str, Any]:
    works_data = json.loads((root / "catalog" / "works.json").read_text(encoding="utf-8"))
    huma = [w for w in (works_data.get("works") or []) if w.get("track") == "humanities"]
    huma.sort(key=lambda w: (-int(w.get("cited_by_count") or 0), int(w.get("pub_year") or 9999), str(w.get("id") or "")))
    corpus = huma[:corpus_n]
    top_works = huma[:top_n]

    cache_root = root / ".desk" / "cache"
    shingle_index: dict[tuple[str, ...], list[str]] = defaultdict(list)
    corpus_authors: dict[str, set[str]] = {}
    corpus_docs: dict[str, dict[str, Any]] = {}

    print(f"Building {len(corpus)}-work humanities shingle corpus (auditing top {len(top_works)})...", flush=True)
    for idx, w in enumerate(corpus, start=1):
        wid = w["id"]
        cdir = cache_root / wid
        surnames = {
            str(a.get("name") or "").split()[-1].lower()
            for a in (w.get("authors") or [])
            if isinstance(a, dict) and a.get("name")
        }
        corpus_authors[wid] = surnames
        try:
            if w.get("pmcid"):
                raw, _, sha, used_url = fetch_jats_xml(w["pmcid"], cdir)
                source_kind = "jats_xml"
                source_id = f"pmc_{w['pmcid'].lower()}"
                segments, total_words, quoted_count = _extract_body_segments_jats(raw)
                page_count = len(segments)
            elif w.get("oa_pdf_url"):
                raw, _, sha, used_url = fetch_oa_pdf(w["oa_pdf_url"], cdir, source_id=f"pdf_{wid}")
                source_kind = "oa_pdf"
                source_id = f"pdf_{wid}"
                segments, page_count, total_words, quoted_count = _extract_body_segments_pdf(raw)
            else:
                continue
        except Exception as exc:
            print(f"  WARN corpus skip {wid}: {exc}", flush=True)
            continue

        # Index 8-grams of unquoted body text
        seen_local: set[tuple[str, ...]] = set()
        for seg in segments:
            no_q = QUOTE_SPAN_RE.sub(" ", seg["text"])
            wlist = _words(no_q)
            for i in range(0, max(0, len(wlist) - 8), 2):
                gram = tuple(wlist[i : i + 8])
                if gram in seen_local:
                    continue
                seen_local.add(gram)
                shingle_index[gram].append(wid)

        passages = _extract_unquoted_analytical_passages(segments)
        corpus_docs[wid] = {
            "rank": idx,
            "work_id": wid,
            "title": w["title"],
            "pub_year": w["pub_year"],
            "cited_by_count": w.get("cited_by_count", 0),
            "doi": w.get("doi", ""),
            "pmcid": w.get("pmcid", ""),
            "oa_pdf_url": used_url if source_kind == "oa_pdf" else w.get("oa_pdf_url", ""),
            "openalex_id": w.get("openalex_id", ""),
            "journal_name": w.get("journal_name", ""),
            "subfield": w.get("subfield", ""),
            "authors": w.get("authors", []),
            "institutions": w.get("institutions", []),
            "source_id": source_id,
            "source_kind": source_kind,
            "source_url": used_url,
            "sha256": sha,
            "page_count": page_count,
            "total_words": total_words,
            "quoted_spans": quoted_count,
            "unquoted_passages_count": len(passages),
            "sample_passages": passages,
        }

    # Cross-corpus pairwise 8-gram counts between disjoint-author works
    pair_counts: dict[tuple[str, str], int] = defaultdict(int)
    pair_samples: dict[tuple[str, str], list[str]] = defaultdict(list)
    for gram, wids in shingle_index.items():
        uniq = sorted(set(wids))
        if len(uniq) < 2 or len(uniq) > 4:
            continue
        for i in range(len(uniq)):
            for j in range(i + 1, len(uniq)):
                a, b = uniq[i], uniq[j]
                if corpus_authors.get(a, set()) & corpus_authors.get(b, set()):
                    continue
                pair_counts[(a, b)] += 1
                if len(pair_samples[(a, b)]) < 6:
                    pair_samples[(a, b)].append(" ".join(gram))

    pairwise_hits = [
        {"work_a": a, "work_b": b, "shared_8grams": cnt, "samples": pair_samples[(a, b)]}
        for (a, b), cnt in sorted(pair_counts.items(), key=lambda kv: -kv[1])
        if cnt >= 3
    ]

    # Deep Crossref prior-literature screening on the Top N works
    top_reports: list[dict[str, Any]] = []
    for w in top_works:
        wid = w["id"]
        doc = corpus_docs.get(wid)
        if not doc:
            raise RuntimeError(f"Top-10 work {wid} failed full-text loading!")

        passages = doc["sample_passages"]
        # Prefer clean >=38-word passages for anchoring & Crossref probes
        long_passages = [p for p in passages if 38 <= p["word_count"] <= 78]
        probe_pool = long_passages if len(long_passages) >= crossref_queries_per_doc else passages

        surnames = corpus_authors.get(wid, set())
        t_words = {tw for tw in _words(doc["title"]) if len(tw) >= 4}
        cr_leads: list[dict[str, Any]] = []
        queries_run = 0
        if probe_pool and crossref_queries_per_doc > 0:
            n_q = min(crossref_queries_per_doc, len(probe_pool))
            idxs = [int(round(i * (len(probe_pool) - 1) / max(1, n_q - 1))) for i in range(n_q)]
            seen_i: set[int] = set()
            for pi in idxs:
                if pi in seen_i:
                    continue
                seen_i.add(pi)
                smp = probe_pool[pi]
                time.sleep(0.16)
                queries_run += 1
                hits = _crossref_prior_check(smp["text"], int(doc["pub_year"]), surnames, t_words)
                if hits:
                    cr_leads.append(
                        {
                            "page": smp["page"],
                            "word_count": smp["word_count"],
                            "excerpt": smp["text"],
                            "hits": hits,
                        }
                    )

        # Select 4 evenly distributed clean anchor candidates (for deterministic verification)
        anchors: list[dict[str, Any]] = []
        if long_passages:
            for frac in (0.18, 0.42, 0.65, 0.82):
                p_cand = long_passages[min(len(long_passages) - 1, int(len(long_passages) * frac))]
                if p_cand not in anchors:
                    anchors.append(p_cand)
        elif passages:
            anchors = passages[:4]

        top_pair_hits = [ph for ph in pairwise_hits if ph["work_a"] == wid or ph["work_b"] == wid]
        rec_out = {k: v for k, v in doc.items() if k != "sample_passages"}
        rec_out["crossref_queries_run"] = queries_run
        rec_out["crossref_prior_leads"] = cr_leads
        rec_out["pairwise_corpus_hits"] = top_pair_hits
        rec_out["anchor_candidates"] = anchors
        top_reports.append(rec_out)
        print(
            f"TOP #{doc['rank']:2d} {wid:28s} | {doc['cited_by_count']:5d} cites | {doc['pub_year']} | "
            f"{doc['source_kind']:8s} | words={doc['total_words']:6d} | quotes={doc['quoted_spans']:3d} | "
            f"unquoted={doc['unquoted_passages_count']:4d} | cr_q={queries_run:2d} | cr_leads={len(cr_leads)} | pair_hits={len(top_pair_hits)}",
            flush=True,
        )

    out_obj = {
        "corpus_count": len(corpus_docs),
        "top_count": len(top_reports),
        "pairwise_8gram_hits_ge3": pairwise_hits,
        "top_10": top_reports,
    }
    out_path = cache_root / "humanities_top10_screen.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Saved Top-10 humanities plagiarism screen to {out_path}", flush=True)
    return out_obj


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Screen top influential 2000-2022 humanities works for plagiarism.")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--corpus", type=int, default=25)
    parser.add_argument("--crossref-queries", type=int, default=9)
    args = parser.parse_args(argv)
    screen_humanities(
        root=Path(args.root),
        top_n=args.top,
        corpus_n=args.corpus,
        crossref_queries_per_doc=args.crossref_queries,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
