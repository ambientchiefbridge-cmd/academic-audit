#!/usr/bin/env python3
"""PMC S3-backed senior-author cross-paper figure and plot reuse sweeper.

Resolves a senior/corresponding researcher in OpenAlex (or from a catalog work_id),
fetches their open-access PubMed Central papers, enumerates original figure files
from PMC's public S3 bucket (pmc-oa-opendata.s3.amazonaws.com), runs D4 + contrast-inverted
+ multi-scale RootSIFT + curve-ink plot matching across papers, and renders A | B |
green-magenta overlay SVGs plus ready-to-paste source_snapshot.json / proof.json snippets.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.parse

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.baseline_and_figures import verify_subpanel_duplication  # noqa: E402
from forensics.portfolio_and_figures import scan_pmc_figure_set  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    _http_get,
    fetch_pmc_media_manifest,
    fetch_pmc_s3_manifest,
    normalize_pmcid,
    sha256_bytes,
)

OPENALEX_BASE = "https://api.openalex.org"
NCBI_IDCONV_URL = "https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/"


def _oa_get_json(url: str, timeout: int = 25) -> dict[str, Any]:
    raw = _http_get(url, timeout=timeout, retries=2)
    return json.loads(raw.decode("utf-8"))


def resolve_openalex_author(
    author_name: str = "",
    openalex_author_id: str = "",
    orcid: str = "",
) -> dict[str, Any]:
    """Resolve an author to OpenAlex ID, display name, ORCID, works_count, and cited_by_count."""
    aid = str(openalex_author_id or "").strip()
    if aid:
        clean_aid = aid.rstrip("/").rsplit("/", 1)[-1].upper()
        if not clean_aid.startswith("A"):
            clean_aid = f"A{clean_aid}"
        data = _oa_get_json(f"{OPENALEX_BASE}/authors/{clean_aid}")
        return {
            "openalex_id": clean_aid,
            "display_name": str(data.get("display_name") or clean_aid),
            "orcid": str(data.get("orcid") or "").removeprefix("https://orcid.org/"),
            "works_count": int(data.get("works_count") or 0),
            "cited_by_count": int(data.get("cited_by_count") or 0),
        }

    clean_orcid = str(orcid or "").removeprefix("https://orcid.org/").strip()
    if clean_orcid:
        url = f"{OPENALEX_BASE}/authors/https://orcid.org/{urllib.parse.quote(clean_orcid, safe='')}"
        data = _oa_get_json(url)
        oa_id = str(data.get("id") or "").rstrip("/").rsplit("/", 1)[-1].upper()
        return {
            "openalex_id": oa_id,
            "display_name": str(data.get("display_name") or clean_orcid),
            "orcid": clean_orcid,
            "works_count": int(data.get("works_count") or 0),
            "cited_by_count": int(data.get("cited_by_count") or 0),
        }

    name = str(author_name or "").strip()
    if not name:
        raise ValueError("Provide --author, --openalex-author, --orcid, or --work-id")
    qs = urllib.parse.urlencode({"search": name, "per-page": "5"})
    data = _oa_get_json(f"{OPENALEX_BASE}/authors?{qs}")
    results = list(data.get("results") or [])
    if not results:
        raise RuntimeError(f"No OpenAlex author found matching {name!r}")
    # Prefer the highest-citation exact/strong author match
    results.sort(key=lambda a: (-int(a.get("cited_by_count") or 0), -int(a.get("works_count") or 0)))
    top = results[0]
    oa_id = str(top.get("id") or "").rstrip("/").rsplit("/", 1)[-1].upper()
    return {
        "openalex_id": oa_id,
        "display_name": str(top.get("display_name") or name),
        "orcid": str(top.get("orcid") or "").removeprefix("https://orcid.org/"),
        "works_count": int(top.get("works_count") or 0),
        "cited_by_count": int(top.get("cited_by_count") or 0),
    }


def _batch_convert_dois_to_pmcids(dois: list[str]) -> dict[str, str]:
    """Batch-map DOIs to PMCIDs via NCBI PMC ID Converter API (50 DOIs per call)."""
    out: dict[str, str] = {}
    cleaned = [re.sub(r"^https?://(?:dx\.)?doi\.org/", "", d.strip(), flags=re.I) for d in dois if d]
    cleaned = list(dict.fromkeys(c for c in cleaned if c))
    for i in range(0, len(cleaned), 50):
        batch = cleaned[i : i + 50]
        qs = urllib.parse.urlencode(
            {
                "ids": ",".join(batch),
                "format": "json",
                "tool": "academic-audit",
                "email": "academic-audit@users.noreply.github.com",
            }
        )
        try:
            data = _oa_get_json(f"{NCBI_IDCONV_URL}?{qs}", timeout=20)
            for rec in data.get("records") or []:
                req_id = str(rec.get("requested-id") or rec.get("doi") or "").strip().lower()
                pmc = normalize_pmcid(str(rec.get("pmcid") or ""))
                if req_id and pmc:
                    out[req_id] = pmc
        except Exception:
            continue
        if i + 50 < len(cleaned):
            time.sleep(0.35)
    return out


def fetch_author_pmc_works(
    openalex_author_id: str,
    topic_keyword: str = "",
    max_papers: int = 35,
    min_year: int = 1995,
    max_year: int = 2026,
) -> list[dict[str, Any]]:
    """Fetch deduplicated open-access PMC research articles for an OpenAlex author."""
    filt = f"author.id:{openalex_author_id},open_access.is_oa:true,publication_year:{min_year}-{max_year}"
    params: dict[str, str] = {
        "filter": filt,
        "select": "id,doi,title,publication_year,cited_by_count,type,ids,primary_location",
        "sort": "cited_by_count:desc",
        "per-page": "100",
    }
    if topic_keyword.strip():
        params["search"] = topic_keyword.strip()
    url = f"{OPENALEX_BASE}/works?{urllib.parse.urlencode(params)}"
    data = _oa_get_json(url, timeout=25)
    raw_works = list(data.get("results") or [])

    # Convert missing PMCIDs from DOIs via NCBI idconv
    missing_dois: list[str] = []
    for w in raw_works:
        pmc = normalize_pmcid(str((w.get("ids") or {}).get("pmcid") or ""))
        doi = str(w.get("doi") or "").removeprefix("https://doi.org/").strip()
        if not pmc and doi:
            missing_dois.append(doi)
    doi_to_pmc = _batch_convert_dois_to_pmcids(missing_dois[:150]) if missing_dois else {}

    seen_pmc: set[str] = set()
    seen_title: set[str] = set()
    works_out: list[dict[str, Any]] = []
    for w in raw_works:
        wtype = str(w.get("type") or "").lower()
        if wtype in ("erratum", "retraction", "paratext", "dataset", "editorial", "letter"):
            continue
        title = " ".join(str(w.get("title") or "").split())
        t_norm = re.sub(r"[^a-z0-9]+", "", title.lower())[:90]
        if not title or t_norm in seen_title:
            continue
        if re.match(r"^(?:corrigendum|erratum|correction|retraction)\b", title, re.IGNORECASE):
            continue
        doi = str(w.get("doi") or "").removeprefix("https://doi.org/").strip()
        pmc = normalize_pmcid(str((w.get("ids") or {}).get("pmcid") or ""))
        if not pmc and doi:
            pmc = doi_to_pmc.get(doi.lower(), "")
        if not pmc or pmc in seen_pmc:
            continue
        seen_pmc.add(pmc)
        seen_title.add(t_norm)
        src_obj = ((w.get("primary_location") or {}).get("source") or {})
        works_out.append(
            {
                "pmcid": pmc,
                "doi": doi,
                "openalex_id": str(w.get("id") or "").rstrip("/").rsplit("/", 1)[-1],
                "title": title,
                "pub_year": w.get("publication_year"),
                "cited_by_count": int(w.get("cited_by_count") or 0),
                "journal_name": str(src_obj.get("display_name") or ""),
            }
        )
        if len(works_out) >= max_papers:
            break
    return works_out


def _resolve_senior_author_from_work_id(root: Path, work_id: str) -> tuple[str, str]:
    """Extract (author_name, orcid) of the last or corresponding author from catalog/works.json or audits/<wid>/proof.json."""
    work_obj: dict[str, Any] | None = None
    proof_path = root / "audits" / work_id / "proof.json"
    if proof_path.is_file():
        try:
            work_obj = (json.loads(proof_path.read_text(encoding="utf-8")).get("work_meta") or {})
        except (OSError, json.JSONDecodeError):
            work_obj = None
    if work_obj is None:
        works_path = root / "catalog" / "works.json"
        if works_path.is_file():
            for w in json.loads(works_path.read_text(encoding="utf-8")).get("works") or []:
                if w.get("id") == work_id:
                    work_obj = w
                    break
    if not work_obj:
        raise KeyError(f"Work ID not found: {work_id}")

    authors = list(work_obj.get("authors") or [])
    if not authors:
        raise ValueError(f"No authors recorded on work {work_id}")
    chosen = None
    for a in reversed(authors):
        if isinstance(a, dict) and (a.get("position") == "last" or a.get("is_corresponding")):
            chosen = a
            break
    if chosen is None:
        chosen = authors[-1]
    if isinstance(chosen, str):
        return chosen.strip(), ""
    return str(chosen.get("name") or "").strip(), str(chosen.get("orcid") or "").removeprefix("https://orcid.org/").strip()


def run_senior_author_lab_sweep(
    root: Path = ROOT,
    author_name: str = "",
    openalex_author_id: str = "",
    orcid: str = "",
    work_id: str = "",
    topic_keyword: str = "",
    max_papers: int = 35,
    max_figures: int = 140,
    output_dir: Path | None = None,
    include_intra_paper: bool = False,
    allow_html_fallback: bool = False,
) -> dict[str, Any]:
    """Run an end-to-end PMC S3 cross-paper figure and plot reuse sweep for a senior author."""
    if work_id and not (author_name or openalex_author_id or orcid):
        author_name, orcid = _resolve_senior_author_from_work_id(root, work_id)

    author_info = resolve_openalex_author(
        author_name=author_name,
        openalex_author_id=openalex_author_id,
        orcid=orcid,
    )
    slug = re.sub(r"[^a-z0-9]+", "_", f"{author_info['display_name']}_{author_info['openalex_id']}".lower()).strip("_")[:60]
    sweep_dir = output_dir or (root / ".desk" / "cache" / "lab_sweep" / slug)
    sweep_dir.mkdir(parents=True, exist_ok=True)
    mf_cache = sweep_dir / "_manifests"
    mf_cache.mkdir(parents=True, exist_ok=True)

    pmc_works = fetch_author_pmc_works(
        openalex_author_id=author_info["openalex_id"],
        topic_keyword=topic_keyword,
        max_papers=max_papers,
    )

    # Enumerate PMC S3 figure URLs concurrently
    def _list_one(w: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, str]], str]:
        pmc = w["pmcid"]
        try:
            s3_mf = fetch_pmc_s3_manifest(pmc, mf_cache)
            figs = list(s3_mf.get("figures") or [])
            jats_url = str(s3_mf.get("jats_xml_url") or "")
            if not figs and allow_html_fallback:
                hmf = fetch_pmc_media_manifest(pmc, mf_cache)
                figs = list(hmf.get("figures") or [])
            return w, figs, jats_url
        except Exception:
            return w, [], ""

    paper_meta_by_pmc: dict[str, dict[str, Any]] = {}
    download_jobs: list[tuple[str, dict[str, str]]] = []
    papers_with_figs = 0

    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(_list_one, w) for w in pmc_works]
        for fut in as_completed(futs):
            w, figs, jats_url = fut.result()
            pmc = w["pmcid"]
            paper_meta_by_pmc[pmc] = {**w, "s3_figure_count": len(figs), "s3_jats_xml_url": jats_url}
            if figs:
                papers_with_figs += 1
                for fig in figs:
                    download_jobs.append((pmc, fig))

    # Deterministic ordering before capping max_figures
    download_jobs.sort(key=lambda item: (item[0], item[1].get("filename", "")))
    download_jobs = download_jobs[:max_figures]

    fig_url_by_path: dict[Path, dict[str, str]] = {}
    paper_id_by_path: dict[Path, str] = {}
    downloaded_paths: list[Path] = []

    def _download_one(pmc: str, fig: dict[str, str]) -> tuple[Path, str, str, str] | None:
        fname = re.sub(r"[^A-Za-z0-9._-]+", "_", str(fig.get("filename") or "fig.jpg"))
        pdir = sweep_dir / pmc
        pdir.mkdir(parents=True, exist_ok=True)
        dest = pdir / fname
        url = str(fig.get("url") or "").strip()
        if not url:
            return None
        try:
            if dest.is_file() and dest.stat().st_size > 256:
                raw = dest.read_bytes()
            else:
                raw = _http_get(url, timeout=25, retries=2)
                if len(raw) <= 256:
                    return None
                dest.write_bytes(raw)
            return dest, pmc, url, sha256_bytes(raw)
        except Exception:
            return None

    with ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(_download_one, pmc, fig) for pmc, fig in download_jobs]
        for fut in as_completed(futs):
            res = fut.result()
            if res is None:
                continue
            dest, pmc, url, digest = res
            downloaded_paths.append(dest)
            paper_id_by_path[dest] = pmc
            fig_url_by_path[dest] = {"url": url, "sha256": digest, "filename": dest.name}

    downloaded_paths.sort()
    scan_res = scan_pmc_figure_set(
        image_paths=downloaded_paths,
        hamming_threshold=10,
        ssim_threshold=0.84,
        min_inliers=12,
        paper_ids=paper_id_by_path,
        cross_paper_only=not include_intra_paper,
        include_plots=True,
        max_verify_pairs=36,
    )

    proof_dir = sweep_dir / "proof_svgs"
    proof_dir.mkdir(parents=True, exist_ok=True)
    enriched_matches: list[dict[str, Any]] = []
    for idx, m in enumerate(scan_res.get("confirmed_duplications") or [], start=1):
        pa_path = Path(m["img_a_path"])
        pb_path = Path(m["img_b_path"])
        pmc_a = m["paper_a_id"]
        pmc_b = m["paper_b_id"]
        meta_a = fig_url_by_path.get(pa_path) or {}
        meta_b = fig_url_by_path.get(pb_path) or {}
        svg_path = proof_dir / f"match_{idx:02d}_{pmc_a}_vs_{pmc_b}.svg"
        try:
            verify_subpanel_duplication(
                img_a_path=pa_path,
                box_a=tuple(m["box_a"]),
                img_b_path=pb_path,
                box_b=tuple(m["box_b"]),
                output_svg_path=svg_path,
                allow_inversion=True,
                allow_scale_warp=True,
                channel_mode=m.get("channel") or "auto",
            )
        except Exception:
            svg_path = None

        sid_a = f"s3_fig_{pmc_a.lower()}_{idx}a"
        sid_b = f"s3_fig_{pmc_b.lower()}_{idx}b"
        is_cross = pmc_a != pmc_b
        enriched_matches.append(
            {
                **m,
                "is_cross_paper": is_cross,
                "paper_a_meta": paper_meta_by_pmc.get(pmc_a) or {},
                "paper_b_meta": paper_meta_by_pmc.get(pmc_b) or {},
                "url_a": meta_a.get("url", ""),
                "sha256_a": meta_a.get("sha256", ""),
                "url_b": meta_b.get("url", ""),
                "sha256_b": meta_b.get("sha256", ""),
                "overlay_svg_path": str(svg_path) if svg_path else "",
                "source_snapshot_entries": [
                    {"id": sid_a, "kind": "public_url_blob", "url": meta_a.get("url", ""), "sha256": meta_a.get("sha256", "")},
                    {"id": sid_b, "kind": "public_url_blob", "url": meta_b.get("url", ""), "sha256": meta_b.get("sha256", "")},
                ],
                "proof_check_template": (
                    {
                        "check_type": "portfolio_reuse",
                        "claimed_verdict": "PORTFOLIO_DATA_OR_FIGURE_REUSE_ANOMALY",
                        "params": {
                            "mode": "cross_paper_figure_duplication",
                            "paper_a_id": pmc_a,
                            "paper_b_id": pmc_b,
                            "img_a_source_id": sid_a,
                            "img_b_source_id": sid_b,
                            "box_a": m["box_a"],
                            "box_b": m["box_b"],
                            "channel_mode": m.get("channel") or "auto",
                            "uncredited_or_contradictory_reuse": True,
                        },
                    }
                    if is_cross
                    else {
                        "check_type": "subpanel_duplication",
                        "claimed_verdict": "SUBPANEL_DUPLICATION_MATCH",
                        "params": {
                            "img_a_source_id": sid_a,
                            "img_b_source_id": sid_b,
                            "box_a": m["box_a"],
                            "box_b": m["box_b"],
                            "channel_mode": m.get("channel") or "auto",
                        },
                    }
                ),
            }
        )

    report = {
        "schema": "academic-audit-lab-sweep.v1",
        "author": author_info,
        "topic_keyword": topic_keyword,
        "pmc_papers_checked": len(pmc_works),
        "papers_with_s3_figures": papers_with_figs,
        "figures_downloaded": len(downloaded_paths),
        "subpanels_segmented": scan_res.get("subpanels_segmented", 0),
        "plot_panels_segmented": scan_res.get("plot_panels_segmented", 0),
        "candidate_pairs_evaluated": scan_res.get("phash_candidate_pairs", 0),
        "confirmed_matches_count": len(enriched_matches),
        "cross_paper_matches_count": sum(1 for m in enriched_matches if m["is_cross_paper"]),
        "matches": enriched_matches,
        "output_dir": str(sweep_dir),
    }
    report_path = sweep_dir / "lab_sweep_report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    report["report_path"] = str(report_path)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sweep a senior author's PMC S3 figure portfolio for cross-paper reuse.")
    parser.add_argument("--author", default="", help="Author full name to resolve in OpenAlex")
    parser.add_argument("--openalex-author", default="", help="OpenAlex author ID (e.g. A5034934480)")
    parser.add_argument("--orcid", default="", help="Author ORCID (e.g. 0000-0002-...)")
    parser.add_argument("--work-id", default="", help="Catalog or audit work_id whose last/corresponding author to sweep")
    parser.add_argument("--topic", default="", help="Optional OpenAlex topic/keyword filter (e.g. alzheimer)")
    parser.add_argument("--max-papers", type=int, default=35)
    parser.add_argument("--max-figures", type=int, default=140)
    parser.add_argument("--include-intra-paper", action="store_true", help="Also report intra-paper sub-panel matches")
    parser.add_argument("--output-dir", default="")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    rep = run_senior_author_lab_sweep(
        root=ROOT,
        author_name=args.author,
        openalex_author_id=args.openalex_author,
        orcid=args.orcid,
        work_id=args.work_id,
        topic_keyword=args.topic,
        max_papers=args.max_papers,
        max_figures=args.max_figures,
        output_dir=Path(args.output_dir) if args.output_dir else None,
        include_intra_paper=bool(args.include_intra_paper),
    )
    if args.json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0

    auth = rep["author"]
    print(
        f"Lab Sweep: {auth['display_name']} ({auth['openalex_id']}) | "
        f"PMC papers={rep['pmc_papers_checked']} (S3 figures in {rep['papers_with_s3_figures']}) | "
        f"figures={rep['figures_downloaded']} | subpanels={rep['subpanels_segmented']} "
        f"(plots={rep['plot_panels_segmented']}) | confirmed={rep['confirmed_matches_count']} "
        f"(cross-paper={rep['cross_paper_matches_count']})"
    )
    for idx, m in enumerate(rep["matches"], start=1):
        print(
            f"  #{idx} [{m['channel']}] {m['paper_a_id']}/{m['img_a']} <-> {m['paper_b_id']}/{m['img_b']} | "
            f"transform={m['verified_transform']} inv={m['is_contrast_inverted']} scale={m['estimated_scale_ratio']}x | "
            f"HP-NCC={m['highpass_ncc']} (ctrl={m['shifted_control_ncc']}) | inliers={m['ransac_inliers']} | "
            f"svg={m['overlay_svg_path']}"
        )
    print(f"Saved full report to {rep['report_path']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
