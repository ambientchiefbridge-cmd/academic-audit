# Audit Report: A metastasis map of human cancer cell lines.

- Work ID: `prec-pmc8439149`
- Track: `preclinical-bio`
- Stratum: `stratified_random`
- DOI: `10.1038/s41586-020-2969-2`
- PMCID: `PMC8439149`
- OpenAlex ID: `W3113331104`
- Journal: Nature (`0028-0836`)
- Audited at: `2026-12-16 08:02:06 CST` (`America/Chicago`)
- Model: `antigravity-hourly`

## Target Work & Canonical Source Anchors

All 20 deterministic checks across figures, supplementary Excel workbooks, competing-interest disclosures, peer-review chronology, reviewer citation patterns, bibliography verification, and prompt-residue screening return `REPRODUCED_CLEAN`.

Jin et al. (19 authors across the Broad Institute of MIT and Harvard, Massachusetts Institute of Technology, Massachusetts General Hospital, Harvard Medical School, and Dana-Farber Cancer Institute) profiled barcoded human cancer cell lines in mouse xenografts to construct MetMap and examined `SREBF1` lipid-metabolism dependency in breast cancer brain metastasis. The article names three peer reviewers (Roger Gomis, Jason Locasale, Ultan McDermott) and zero handling editors in JATS XML metadata. It deposits RNA-seq datasets under GEO accessions `GSE148283` and `GSE148372`. A Crossref Publisher Correction (`10.1038/s41586-021-04149-z`, `PMC8599020`, `2021-11-03`) converted the publication license to Creative Commons Attribution 4.0 without modifying data or figures.

Canonical source anchors recorded in `source_snapshot.json` cover 23 live-fetchable resources:

- `pmc_pmc8439149` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8439149&retmode=xml` (`SHA-256: 4c1b1d42fa51224841e892cd45a7a7e1f5fda560d44c18da795f8196b42bcad2`)
- `pmc_pmc8599020_corr` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8599020&retmode=xml` (`SHA-256: fa5de255ea32672c292d1f8b02d802898aded60d8e2f011a73f743593cd1ceb2`)
- `s3_fig1`, `s3_fig2`, `s3_fig3`, `s3_fig4`, `s3_fig5`, `s3_fig15_esm` (`public_url_blob`): PMC Open Data JPEG images for `Fig. 1` through `Fig. 5` (`Fig1_HTML.jpg` through `Fig5_HTML.jpg`) and `Extended Data Fig. 10` (`Fig15_ESM.jpg`)
- `s3_moesm4`, `s3_moesm6`, `s3_moesm7`, `s3_moesm8`, `s3_moesm15`, `s3_moesm16`, `s3_moesm18` (`public_url_blob`): Supplementary Source Data Excel workbooks (`MOESM4_ESM.xlsx`, `MOESM6_ESM.xlsx`, `MOESM7_ESM.xlsx`, `MOESM8_ESM.xlsx`, `MOESM15_ESM.xlsx`, `MOESM16_ESM.xlsx`, `MOESM18_ESM.xlsx`)
- `openalex_ref1`, `openalex_ref12`, `openalex_ref34`, `openalex_ref36` (`openalex_canonical_json`) and matching `_ret` (`openalex_retraction_json`) snapshots for DOIs `10.1038/nature11003`, `10.1038/nbt.3460`, `10.1038/s41467-019-13805-y`, and `10.1093/jnci/djy110`

![Forensic verification workflow and cohort reconciliation for PMC8439149](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Every kernel check in `proof.json` binds to a verbatim quote in `pmc_pmc8439149` verified by `verify_quote_anchor`:

1. Abstract cohort claim (`/pmc-articleset/article/front/article-meta/abstract[1]/p`): "We validated the robustness, scalability and reproducibility of the method and applied it to 500 cell lines" and "We created a first-generation metastasis map (MetMap) that reveals organ-specific patterns of metastasis, enabling these patterns to be associated with clinical and genomic features."
2. Results full cohort count (`/pmc-articleset/article/body/sec[3]/p[1]`): "We applied this method to 503 cell lines spanning 21 lineages to develop a first-generation Metastasis Map (MetMap)"
3. Pool filtering note (`/pmc-articleset/article/back/app-group/app/sec[1]/p[2]/fig/caption`): "MetMap500, 1 large pool containing 498 cell lines was profiled, with 10 cell lines showing low initial abundance."
4. Lipid-metabolism association (`/pmc-articleset/article/body/sec[4]/p[2]/fig/caption`): "An altered lipid-metabolism state associates with brain metastatic potential in basal-like breast cancer."
5. `SREBF1` brain-metastasis phenotype (`/pmc-articleset/article/body/sec[5]/p[4]/fig/caption` and `/pmc-articleset/article/body/sec[5]/p[5]`): "Each group contains five mice. e , BLI and quantification of relative fold change in brain metastasis load in mice receiving intracarotid injection of wild-type or SREBF1-KO JIMT1 cells. Data are mean ± s.e.m. n = 7 (wild-type) and n = 8 (knockout) mice." and "Five weeks following intracardiac injection of SREBF1 -knockout cells, we observed a marked defect in brain metastasis (196-fold reduction), compared with a modest defect in other organs"
6. Experimental methods falsification anchor (`/pmc-articleset/article/body/sec[7]/p`): "No statistical methods were used to predetermine sample size. The experiments were not randomized. The investigators were not blinded to allocation during experiments and outcome assessment."
7. Competing interests and peer-review history (`/pmc-articleset/article/back/notes[4]/p` and `/pmc-articleset/article/front/article-meta/history`): "The other authors declare no competing interests." and "17 12 2018 26 8 2020" (`received_date: 2018-12-17`, `accepted_date: 2020-08-26`, `published_date: 2020-12-09`, `618` days).
8. Correction notice (`pmc_pmc8599020_corr`, `/pmc-articleset/article/body/p[2]`): "This paper was originally published under standard Springer Nature license (© The Author(s), under exclusive licence to Springer Nature Limited). It is now available as an open-access paper under a Creative Commons Attribution 4.0 International license, © The Author(s)."

## Deterministic Forensic Verification

Twenty kernel checks executed without error and returned `REPRODUCED_CLEAN` across six forensic themes (mapped to five canonical `scope_metadata` examined layers: `jats_xml`, `citation_and_references`, `funding_and_coi`, `supplementary_files`, `figures_and_plots`).

| Forensic Layer | Kernel Check Type | Sealed Checks | Outcome |
| --- | --- | --- | --- |
| Figures and Plots | `subpanel_duplication` | 3 (`fig1_vs_fig2`, `fig3_vs_fig5`, `fig5_vs_edfig10`) | `REPRODUCED_CLEAN` |
| Supplementary Files | `spreadsheet_forensics` | 8 (`MOESM4, 6, 7, 8, 15, 16, 18` full plus `MOESM18` microdata) | `REPRODUCED_CLEAN` |
| Funding and COI | `funding_coi` | 1 (`coi_fundref_consistency`) | `REPRODUCED_CLEAN` |
| Editorial and Cartel | `editorial_and_cartel_forensics` | 2 (`review_timeline_chronology`, `reviewer_cartel_stuffing_screen`) | `REPRODUCED_CLEAN` |
| Citations and References | `citation_forensics`, `citation_claim_integrity` | 5 (`ref1`, `ref12`, `ref34`, `ref36`, `ref1_retraction_status_check`) | `REPRODUCED_CLEAN` |
| LLM Residue Screen | `llm_and_reference_forensics` | 1 (`llm_prompt_residue_screen`) | `REPRODUCED_CLEAN` |

Cross-workbook cell-line counts reconcile across all files. In `MOESM21` (`ED Fig. 3d`), `MetMap500` contains `498` lines and `MetMap125` contains `125` lines, forming a union of `503` unique lines (`120` shared and `5` exclusive to `MetMap125`), matching the Results text (`503 cell lines`). After removing `10` low pre-injection abundance lines (`Extended Data Fig. 2d`), `MOESM7` (`metp500.brain`) contains `488` retained rows and `MOESM6` (`metmap500.anno`) contains `493` rows (`488` in `MetMap500`, `120` in both cohorts, and `5` exclusive to `MetMap125`). In `MOESM22` (`ED Fig. 4b`), detected-line means reproduce the manuscript (`subQ` `n = 6`, mean `41.8333` and `IC` `n = 14`, mean `197.4286`). Across all `25` Source Data `.xlsx` files (`MOESM4` to `MOESM28`) screened offline, zero formula overrides and zero calculation-chain inversions appeared. Across all `52` bibliography entries, zero citation overlaps appeared for the three named reviewers (`Gomis`, `Locasale`, `McDermott`), and zero DOIs among all `50` DOI-bearing references carried retraction flags.

## Counterfactual Mechanism & Sensitivity Analysis

Under the figure-duplication model, distinct experiments formatted with uniform Nature axes, tick marks, and font weights can produce high structural similarity or local keypoint overlap even when plotted distributions differ. True panel reuse would persist after cropping interior curves away from shared frame borders and applying high-pass normalized cross-correlation against spatial shifts.

Under the cohort-attrition model, shifting denominators across text and tables (`488`, `493`, `498`, `500`, and `503`) could signal undisclosed exclusions unless every difference maps to an explicit experimental rule. Both transitions here (`498` union `125` equals `503` unique lines, and `498` minus `10` low-abundance barcodes equals `488` analyzed `MetMap500` lines, plus `5` `MetMap125`-only lines equals `493` annotated lines) are accounted for in the captions and Source Data tables.

Direct inspection of `MOESM18_ESM.xlsx` reveals minor Source Data vs. printed-summary differences that leave the core biological result unchanged. The workbook tabs are prefixed `ED Fig. 5b` through `ED Fig. 5e` even though the underlying datasets feed main text Fig. 5b (`13` of `29` lipid-metabolism genes with `adj.p.val < 0.05`, led by `PMVK`, `UBIAD1`, and `SREBF1` rank `12` with `adj.p.val = 0.0187`) through Fig. 5e. On tab `ED Fig. 5d`, WT means equal `1.0` (`n = 5` mice per organ except `n = 10` measurements for bone), and `SREBF1`-KO means give reductions of `193.57`-fold in brain (mean `0.005166` vs. `196`-fold in text), `9.51`-fold in lung (`0.105156`), `21.38`-fold in liver (`0.046770`), `8.20`-fold in bone (`0.121994`), and `6.71`-fold in whole body (`0.149017` vs. `9-21` fold reported across non-brain organs). Three cells in the `whole body` columns share the trailing fractional suffix `.28131021` (`1.28131021` in rows 3 and 5 of WT, and `0.28131021` in row 3 of `SREBF1`-KO). On tab `ED Fig. 5e`, WT mean is `1.00014` (`n = 7`, median `0.908`) and `SREBF1`-KO mean is `0.01674` (`n = 8`, median `0.008175`), giving a mean ratio of `59.74`-fold versus a median ratio of `111.07`-fold (`111`-fold printed label). Because raw individual values in `SREBF1`-KO (`0.00297` to `0.0763`) remain far below WT (`0.539` to `2.47`), alternative centrality choices do not alter the directional `SREBF1`-loss suppression effect.

## Falsification Checks & Alternative Explanations

Four initial automated screening alerts were tested and falsified against underlying source files:

1. Precheck `Fig. 4` HTML `plot_curve` alert (`fig_clones = 1`): Cropping and reading `box_a` and `box_b` confirmed `box_a` (`Fig. 4f`) displays the genome-wide CRISPR dependency rank curve (`18,333` gene rows in `MOESM17 [Fig. 4f]`, `SREBF1` rank `1`, `adj.p.Val = 0.001115`), whereas `box_b` (`Fig. 4a`) displays the somatic mutation rank curve (`2,802` gene rows in `MOESM17 [Fig. 4a]`, `PIK3CA` rank `1`, `adj.p.val = 0.003487`). Distinct axes labels, gene counts, and curve geometry falsify duplication.
2. Extended Data Fig. 2e (`Fig7_ESM.jpg`) `plot_curve` alert: Side-by-side inspection confirmed adjacent scatter panels compare raw vs. normalized counts separately for `MetMap500` (`n = 488`) and `MetMap125` (`n = 125`), ruling out duplicated plots.
3. Spreadsheet screening flags in non-sealed workbooks: Precision flags in `MOESM5` reflect exact zero values for non-metastatic cell lines, matching rows in `MOESM21` `ED Fig. 3e` occur at the pre-injection zero-detection floor, and repeated values in `MOESM24` `ED Fig. 6a` reflect binary `-1 / 0 / 1` copy-number status (`DU4475` carries `-1` in `SCARA5`, `NUGGC`, and `ELP3`, while `JIMT1` carries `-1` in `ADAM28` and `LEPROTL1`).
4. Crossref correction notice (`2021-11-03`): Reading `PMC8599020` in full established that the post-publication notice changed only the licensing terms to CC-BY-4.0 rather than altering experimental figures or numbers. PubPeer checks and `priority_profile.json` showed zero post-publication alerts (`confirmed_links = 0`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the 20 kernel checks executed across JATS XML, OpenAlex reference and retraction metadata, seven Supplementary Source Data Excel workbooks (`MOESM4, 6, 7, 8, 15, 16, 18`), and six S3 JPEG figure files. The JATS full text contains zero inline statistical tables, so `statistical_tables`, `trial_registry`, `version_alignment`, `plagiarism_and_overlap`, and `raw_dataset_reexecution` remain unexamined. Raw sequencing files in `GSE148283` and `GSE148372` and custom analysis scripts were not re-executed. `MOESM3_ESM.pdf` (`25,162,594` bytes) exceeded the `25,000,000`-byte `public_url_blob` limit and was excluded from automated hashing. Boxed subpanel comparisons on `Fig. 4` and `Extended Data Fig. 2e` were excluded from sealed `subpanel_duplication` checks because shared Nature plot frames trigger automated `plot_curve` similarity matches after visual falsification. The `MOESM18` tab naming offsets (`ED Fig. 5b` to `ED Fig. 5e`), `.28131021` decimal suffix matches in `whole body`, `ED Fig. 5d` mean fold-change variance, and `ED Fig. 5e` mean (`59.74`-fold) vs. median (`111.07`-fold) distinction lie outside automated Excel XML and pixel kernels and are documented here as verified observational notes. During this runtime cycle, the `consigliere` MCP server (`get_life_context`, `check_authority`, `log_evidence`) was inactive and unavailable.
