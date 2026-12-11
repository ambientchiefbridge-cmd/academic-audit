# Audit Report: Transcriptional programs of neoantigen-specific TIL in anti-PD-1-treated lung cancers.

- Work ID: `clin-pmc8338555`
- Track: `clinical-trials`
- DOI: `10.1038/s41586-021-03752-4`
- PMCID: `PMC8338555`
- Journal: Nature

## Target Work & Canonical Source Anchors

This audit covers a first-in-human neoadjuvant anti-PD-1 trial in resectable non-small cell lung cancer, in which single-cell RNA and TCR sequencing was performed on T cells from resected tumour, adjacent normal lung, tumour-draining lymph nodes and one brain metastasis. The article reports transcriptional programs of neoantigen-specific tumour-infiltrating lymphocytes and compares patients with major pathologic response (MPR) against those without. The canonical text used for every quotation and every extracted number is the PMC JATS full text listed first below. The registry record NCT02259621 is cached as a timing anchor and is not the object of any check in this bundle.

- `pmc_pmc8338555` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8338555&retmode=xml` (SHA-256: `9be4e8ed4c440864b5656b41c74a64e76a9c97646c4790a033fc2ffb4b9df965`)
- `ctgov_nct02259621` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02259621` (SHA-256: `067a9565e6bd9f4c9f81709f277c0af8b3631f0f4748f45ad7c185f03795759f`)

## Audited Claims & Verbatim Quotes

Two count statements from the Results section, which is repeated in the caption of the corresponding figure, were selected for recomputation. The first states that 885 non-MPR TIL transcriptomes were compared, and gives their per-individual breakdown as 782 from MD043-011, 62 from MD01-004 and 22 from NY016-014, with 16 unique clonotypes. The second states that 45 MPR TIL transcriptomes were compared, broken down as 39 from MD01-005, 2 from MD043-003 and 4 from NY016-025. The two statements were located with the verified quote tool, and the source locators point to the Results section of the JATS text.

The Results text also defines the response category used to split patients, as a major pathologic response with no more than 10 percent viable tumour at surgery. The trial enrolment statement gives 9 of 20 patients (45 percent) with MPR, and this count was recomputed as 9 divided by 20, which equals 45.0 percent and matches the printed value.

## Deterministic Forensic Verification

Two checks of type `contingency` were run, each as a one-column margin test on the per-individual counts with the printed total as the reported column total. The first check, chk-1, sums the non-MPR breakdown. The three printed counts 782, 62 and 22 sum to 866. The printed total is 885. The margin test therefore returns a column-total mismatch of 19, and the check is recorded as CONTINGENCY_MARGIN_IMPOSSIBILITY. This is the only defect check in the bundle.

The second check, chk-2, sums the MPR breakdown. The printed counts 39, 2 and 4 sum to 45, which matches the printed MPR total exactly, and the check is recorded as REPRODUCED_CLEAN. The 9 of 20 proportion was recomputed separately and matched.

The precheck screen reported no spin-language tells, no fabrication-pattern leads, no correlation-matrix leads and no random-number-stream hits. The registry record for NCT02259621 showed a last update posting more than 30 days after its listed completion date. That is a registry-metadata observation and was not counted as a check.

Two further uncounted observations were recorded. The Results text describes differential expression in "MPR (n = 3) and non-MPR (n = 3) tumours", while the supplementary data description refers to MPR (n = 6) against non-MPR (n = 9). These may describe different units or analyses, and the supplementary data were not available in this bundle, so no arithmetic comparison was made.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the two checks. Each takes the printed per-individual counts, sums them, and compares the sum with the printed total. No printed value was changed to produce either result. The counterfactual analysis is therefore stated in terms of which single change would reconcile the printed figures.

For the non-MPR total, the printed sum is 866 and the printed total is 885, a gap of 19 transcriptomes, or 2.15 percent of the printed total. The gap would close if the MD043-011 count were 801 rather than 782, if the MD01-004 count were 81 rather than 62, or if the NY016-014 count were 41 rather than 22. It would also close if 19 transcriptomes from an unnamed additional source were included in the total. The text lists three sources and states that the total was identified from them, so none of these alternatives is stated in the paper. These values are derived from the printed numbers and are not printed in the paper.

For the MPR total, the printed sum of 45 equals the printed total, and no counterfactual adjustment is needed. A change of one in any single count would produce a mismatch of one, which the same margin test would report.

## Falsification Checks & Alternative Explanations

For the defect check, the falsification fields record that the table-level and in-text pointers were checked. The text cites Supplementary Table 8 for the per-individual counts, and the figure caption repeats the same sentence. The supplementary table itself was not in the cached materials, so it could not be inspected. The principal alternative explanation is that the supplementary table includes an additional source of 19 transcriptomes that the sentence does not name. That explanation cannot be tested here. A second alternative is that the total counts cells after a quality filter that the breakdown does not reflect. The Methods describe quality filtering but do not state whether it changes the per-individual counts, so this alternative was not excluded.

For the MPR check, the methods quotation about the response definition was recorded as the falsification field, and the margin test returned a clean result. The clean result indicates only that the three printed counts sum to the printed total, not that the cell assignment or the response classification is correct.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict is provisional. It rests on a printed-arithmetic mismatch within one Results sentence, which is repeated in the figure caption, and it has not been reviewed by a second reader or confirmed against the supplementary table. Any explanation that the supplementary table supplies would reconcile the printed numbers without implying an error in the analysis, so the finding describes only the internal consistency of the printed text.

The audit covers two count checks and the printed percentage for the trial enrolment. It does not evaluate the differential expression methods, the linear mixed-effect model, the TCR-clustering choices, the functional assays, or the neoantigen predictions. Single-cell data were available only through the controlled-access repository named in the data availability statement, so no cell-level recomputation was attempted. The verdict is limited to the printed counts and does not assess the biological interpretation of the transcriptional programs.
