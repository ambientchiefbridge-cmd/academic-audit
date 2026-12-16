#!/usr/bin/env python3
"""Standalone verification script for prec-pmc4855534 (Krall et al., Nature Communications 2016)."""
from __future__ import annotations

import io
import json
from pathlib import Path
import sys

from PIL import Image
import pypdf

ROOT = Path(__file__).resolve().parents[2]
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.baseline_and_figures import (  # noqa: E402
    verify_blot_splice_and_scale_bar,
    verify_subpanel_duplication,
)
from forensics.bio_reagent_forensics import verify_bio_reagent_forensics  # noqa: E402
from forensics.document_provenance import verify_document_provenance  # noqa: E402
from forensics.editorial_and_cartel_forensics import verify_editorial_and_cartel_forensics  # noqa: E402
from forensics.llm_and_reference_forensics import verify_llm_and_reference_forensics  # noqa: E402
from forensics.pdf_vector_forensics import verify_pdf_vector_forensics  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    fetch_jats_xml,
    fetch_oa_pdf,
    fetch_public_url_blob,
)


def main() -> int:
    cache_dir = ROOT / ".desk" / "cache" / "prec-pmc4855534"
    cache_dir.mkdir(parents=True, exist_ok=True)

    xml_bytes, _, _, _ = fetch_jats_xml(
        "PMC4855534",
        cache_dir,
        url_override="https://pmc-oa-opendata.s3.amazonaws.com/PMC4855534.1/PMC4855534.1.xml",
    )
    pdf_bytes, _, _, _ = fetch_oa_pdf(
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC4855534.1/PMC4855534.1.pdf",
        cache_dir,
        "oa_pdf",
    )
    s1_bytes, _, _ = fetch_public_url_blob(
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC4855534.1/ncomms11457-s1.pdf",
        cache_dir,
        "supp_s1_pdf",
    )
    fig6_bytes, fig6_path, _ = fetch_public_url_blob(
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC4855534.1/ncomms11457-f6.jpg",
        cache_dir,
        "fig_6_jpg",
    )
    fig7_bytes, fig7_path, _ = fetch_public_url_blob(
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC4855534.1/ncomms11457-f7.jpg",
        cache_dir,
        "fig_7_jpg",
    )

    asns_bytes, _, _ = fetch_public_url_blob(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_183356.4&rettype=fasta&retmode=text",
        cache_dir,
        "ncbi_asns_mrna",
    )
    phgdh_bytes, _, _ = fetch_public_url_blob(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_006623.4&rettype=fasta&retmode=text",
        cache_dir,
        "ncbi_phgdh_mrna",
    )
    psat1_bytes, _, _ = fetch_public_url_blob(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_021154.5&rettype=fasta&retmode=text",
        cache_dir,
        "ncbi_psat1_mrna",
    )

    # Extract page-11 Supplementary Fig. 6 panels corresponding to Fig. 6a and Fig. 7b
    reader = pypdf.PdfReader(io.BytesIO(s1_bytes))
    p11 = reader.pages[10]
    p11_paths = {}
    tmp_dir = cache_dir / "_repro_tmp"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    for im in p11.images:
        if im.name in ("Image117.jp2", "Image123.jp2"):
            pil_im = Image.open(io.BytesIO(im.data)).convert("RGBA")
            bg = Image.new("RGBA", pil_im.size, (255, 255, 255, 255))
            rgb = Image.alpha_composite(bg, pil_im).convert("RGB")
            dest = tmp_dir / f"{Path(im.name).stem}.png"
            rgb.save(dest)
            p11_paths[im.name] = dest

    s1_asns_res = verify_subpanel_duplication(
        img_a_path=p11_paths["Image117.jp2"],
        box_a=(80, 150, 241, 271),
        img_b_path=p11_paths["Image123.jp2"],
        box_b=(88, 157, 264, 281),
    )

    summary = {
        "editorial_timeline": verify_editorial_and_cartel_forensics(
            mode="review_timeline_impossibility",
            received_date="2015-09-04",
            accepted_date="2016-03-22",
            published_date="2016-04-29",
            article_kind="empirical",
        ),
        "llm_residue": verify_llm_and_reference_forensics(
            mode="llm_prompt_residue",
            paper_full_text=xml_bytes.decode("utf-8", errors="replace"),
            paper_title="Asparagine promotes cancer cell proliferation through use as an amino acid exchange factor",
        ),
        "qpcr_asns": verify_bio_reagent_forensics(
            mode="nucleotide_reagent_mismatch",
            reagent_kind="primer_pair",
            claimed_gene="ASNS",
            forward_seq="CAGAAGATGGATTTTTGGCTG",
            reverse_seq="TGTCCAGGAAGAAAAGGCTC",
            canonical_target_sequence=asns_bytes.decode("utf-8", errors="replace"),
        ),
        "qpcr_phgdh": verify_bio_reagent_forensics(
            mode="nucleotide_reagent_mismatch",
            reagent_kind="primer_pair",
            claimed_gene="PHGDH",
            forward_seq="GCAAAGAGGAGCTGATAGCG",
            reverse_seq="TTCTCAGCTGCGTTGATGAC",
            canonical_target_sequence=phgdh_bytes.decode("utf-8", errors="replace"),
        ),
        "qpcr_psat1": verify_bio_reagent_forensics(
            mode="nucleotide_reagent_mismatch",
            reagent_kind="primer_pair",
            claimed_gene="PSAT1",
            forward_seq="TGCCGCACTCAGTGTTGTTAG",
            reverse_seq="GCAATTCCCGCACAAGATTCT",
            canonical_target_sequence=psat1_bytes.decode("utf-8", errors="replace"),
        ),
        "main_pdf_provenance": verify_document_provenance(
            raw_bytes=pdf_bytes,
            filename="PMC4855534.1.pdf",
            claimed_origin_year=2016,
        ),
        "supp_pdf_xobjects": verify_pdf_vector_forensics(
            mode="pdf_xobject_or_mask_tamper",
            pdf_bytes=s1_bytes,
        ),
        "main_fig6a_vs_fig7b_asns": verify_blot_splice_and_scale_bar(
            mode="loading_control_strip_reuse",
            img_a_path=fig6_path,
            box_a=(55, 149, 205, 180),
            img_b_path=fig7_path,
            box_b=(495, 120, 623, 143),
            uncredited_or_distinct_conditions=False,
        ),
        "supp_fig6_p11_asns_same_condition_comparison": {
            "ssim": s1_asns_res.get("ssim"),
            "ncc": s1_asns_res.get("ncc"),
            "highpass_ncc": s1_asns_res.get("highpass_ncc"),
            "ransac_inliers": s1_asns_res.get("ransac_inliers"),
            "distinct_conditions_verified": False,
        },
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
