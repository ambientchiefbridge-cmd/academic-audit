# Audit Report: Somatic likelihood tiering: an interpretable post-calling triage protocol for tumor-only whole-exome variant review.

- Work ID: `ml-pmc13561304`
- Track: `ml-compbio`
- DOI: `10.1093/bib/bbag487`
- PMCID: `PMC13561304`
- Journal: Briefings in bioinformatics

## Target Work & Canonical Source Anchors

The target paper specifies somatic likelihood tiering (SLT), a post-calling triage protocol for tumor-only whole-exome sequencing candidate queues. The canonical source is the PMC JATS XML record at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13561304&retmode=xml`, pinned in the source snapshot by SHA-256 `18d9c942dd63ce527d1f08f009084321f82b2bd22224bcc7e7a795e6cf2066dd` (source id `pmc_pmc13561304`, kind `jats_xml`). The cached record contains six tables and seven figures. The main text reports one primary benchmark, SEQC2 HCC1395 with 455 truth variants (439 SNVs and 16 indels), two cell-line truth-set positioning frames (COLO829 with 445 truth alleles and NCI-H1770 with 1203), and two clinical matched-normal concordance cohorts (HdM-BLCA-1 with 27 FFPE bladder tumors and LUAD-TW with 113 lung adenocarcinomas, of which 32 had coding reference variants).

The supplementary tables (S1 through S42) and supplementary figures are cited throughout the main text but are not contained in the cached record. Any value that depends only on a supplementary table was not checked. Values in this report are labelled as printed (read from a table or the text), derived (computed here from printed values), or read from a figure image. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the printed precision, recall and F1 values for five operating points on the SEQC2 HCC1395 benchmark, together with the printed counts that define them. Each quote below was obtained with `desk.py quote` against the cached record.

1. "SLT-A produced a 101-variant high-priority shortlist with 78 truth variants" (Results, SEQC2 benchmark). The same passage prints PPV 77.2% and NNR 1.29 for SLT-A.
2. "SLT-A/B contained 157 calls and 99 truth variants" (Results, SEQC2 benchmark). Table 1 Panel A prints PPV 63.1% and sensitivity 21.8% for this threshold.
3. "DeepSomatic PASS contained 443 calls, 378 true positives, 65 false positives, sensitivity 83.1%, PPV 85.3%, and F1 0.842" (Method comparison). The paper labels this row as potentially in-sample for HCC1395.
4. "posterior ≥0.8 called 125 variants with 84 truth variants (PPV 67.2%, sensitivity 18.5%)" (Posterior absence and evidence-layer recovery). Table 2 prints F1 0.290 for this row.
5. "Of DeepSomatic PASS calls mappable to SLT annotations, 391 calls included 364 true positives (PPV 93.1%)" (Method comparison). Table 2 prints F1 0.861 for the mappable subset.

Two further passages were examined and are discussed in the verification and limitations sections. The first is the Discussion sentence "The cross-batch BostonGene NormalDB collapsed SLT-A/B sensitivity to 0.5%-3.9%". The second is the Results sentence "SLT-A recovered 4187 of 23 068 matched-normal reference calls (18.2%; patient-level bootstrap 95% CI 14.0%-23.5%) from 61,270 first-pass candidates", which anchors the HdM-BLCA-1 clinical rows.

## Deterministic Forensic Verification

Five checks were run with the `stem_metrics_forensics` kernel in the `classification_metric_algebra` mode. The printed confusion-matrix true negatives are not reported, so the kernel's confusion-matrix branch was not exercised. Each check therefore tests whether the printed F1 equals the harmonic mean of the printed precision and recall within the kernel tolerance of 0.008. All five returned REPRODUCED_CLEAN.

- SLT-A: printed precision 0.772, recall 0.171, F1 0.281. Harmonic value 0.27998 (printed inputs), difference 0.00102.
- SLT-B: printed precision 0.631, recall 0.218, F1 0.324. Harmonic value 0.32405, difference 0.00005.
- DeepSomatic PASS: printed precision 0.853, recall 0.831, F1 0.842. Harmonic value 0.84186, difference 0.00014.
- PureCN posterior at 0.8: printed precision 0.672, recall 0.185, F1 0.290. Harmonic value 0.29013, difference 0.00013.
- DeepSomatic mappable PASS: printed precision 0.931, recall 0.800, F1 0.861. Harmonic value 0.86054, difference 0.00046.

Derived values, computed here and not kernel outputs, are listed next. Exact F1 from the printed counts is 0.28058 for SLT-A (78 true positives, 101 calls, 455 truth variants), 0.32353 for SLT-B (99, 157, 455) and 0.84187 for DeepSomatic PASS (378, 443, 455). Wilson 95% intervals for SLT-A precision, computed from 78 of 101, are 68.14% to 84.32%, which matches the printed 68.1% to 84.3%. The Wilson 95% interval for SLT-C sensitivity, 352 of 455, is 73.30% to 80.97%, which matches the printed 73.3% to 81.0%.

Table 6 Panel B subgroup rows were summed against their printed totals. For HdM-BLCA-1 the purity bins sum to 27 patients, 23,068 matched-normal reference calls, 61,270 SLT-A candidates, 4,187 SLT-A recoveries, 2,549,545 SLT-C candidates and 16,683 SLT-C recoveries. The ploidy bins reproduce the same totals. For LUAD-TW the purity bins sum to 32 patients, 267 reference variants, 15,709 SLT-A candidates, 131 SLT-A recoveries, 201,260 SLT-C candidates and 232 SLT-C recoveries. These reconciliations are arithmetic on printed numbers and were not run through a kernel.

Printed clinical percentages reproduce from printed counts within rounding. Examples are 4,187 of 23,068 giving 18.15% (printed 18.2%) and 131 of 267 giving 49.06% (printed 49.1%). Bootstrap intervals cannot be recomputed from aggregate counts because the patient-level data are not in the cached record.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single relation that the verified checks test. The printed F1 is compared with the harmonic mean of the printed precision and recall. The comparison passes when the absolute difference is at most the kernel tolerance of 0.008.

Sensitivity of the verdict to the printed F1 value was computed for SLT-A. A printed F1 of 0.290 in place of 0.281 would differ from the harmonic value 0.27998 by 0.01002 and would exceed the tolerance. The verified printed value of 0.281 lies 0.00102 from the harmonic value. Rounding bounds on F1 derived from the printed precision and recall span 0.27928 to 0.28069 for SLT-A, and 0.86004 to 0.86105 for the DeepSomatic mappable row. Each printed F1 lies inside its own rounding band.

Denominator sensitivity was also computed for SLT-A. If the F1 were computed on the 439 SNV truth variants instead of the 455 total truth variants, the value would be 2 x 78 / (99 + 439) = 0.28996, which prints as 0.290. The printed 0.281 matches the 455-variant denominator. This indicates that Table 2 F1 uses all 455 truth variants, while Table 1 Panel B reports SNV-only sensitivity.

A second discrepancy concerns Table 1 Panel B. Class-level call counts do not sum to the Panel A totals. SNV plus indel calls are 99 for SLT-A against 101 total, 152 against 157 for SLT-B, 1,969 against 2,246 for SLT-C, and 4,165 against 4,471 for SLT-D. The truth-positive counts reconcile exactly (78, 99, 352 and 430). The unreconciled calls carry no truth positives. The paper does not state their variant class, so the discrepancy was recorded without an explanation.

## Falsification Checks & Alternative Explanations

Each check's methods quote is a verbatim passage from the main text, listed in the audited claims section. The alternative explanations tested were as follows.

Rounding in the printed precision and recall could account for a small F1 difference. The rounding bounds show that each printed F1 lies inside the band implied by its own rounded inputs, so rounding does not explain a mismatch.

A different denominator could change the F1. The SNV-denominator alternative gives 0.290 for SLT-A, which does not match the printed 0.281, so the 455-variant denominator is the one consistent with the printed value.

The DeepSomatic rows are labelled potentially in-sample by the authors because HCC1395 is part of the documented DeepSomatic training material. The kernel checks confirm only the internal arithmetic of the printed row. They do not test whether the training overlap affects the printed numbers, and this was not assessed.

The PureCN posterior row uses a posterior threshold on a score that the authors describe as not a calibrated probability. The F1 check applies only to the printed counts and does not evaluate calibration.

The clinical cohort rows are recall and concordance against a matched-normal Mutect2 reference, which the authors state is not independent clinical sensitivity. This report does not treat those rows as independent validation.

The Discussion sentence "The cross-batch BostonGene NormalDB collapsed SLT-A/B sensitivity to 0.5%-3.9%" was checked against Table 6 Panel A. The BostonGene SLT-A/B rows report sensitivity of 8.3% for COLO829 and 12.6% for NCI-H1770, and truth overlap among calls of 1.2% and 3.4%. Table 6 Panel B reports SLT-A recall of 2.5% and 3.3% in purity strata. No printed main-text value equals 0.5%, and the range does not match the printed rows. A supplementary source, Table S13 or Figure 4C, may contain the quoted range, but that source was not in the cached record. The sentence was recorded as a discrepancy and was not counted in the verdict.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic consistency of five printed F1 values on the SEQC2 HCC1395 benchmark. It also covers my own reconciliation of printed subgroup totals in Table 6 Panel B and of printed clinical percentages against printed counts. The verdict does not cover the supplementary tables, the figures (no figure value was used), the bootstrap intervals, the ML baseline, the FFPE base-quality claims, the NormalDB size grid, or the matched-normal concordance validity. No pipeline code was executed, and the reproducibility smoke test was not run.

Two discrepancies were noted and are not counted in the verdict. The first is the Discussion range of 0.5% to 3.9% for BostonGene SLT-A/B sensitivity, which no printed main-text value matches. The second is the Table 1 Panel B class-level call count gap, in which 2, 5, 277 and 306 calls are unaccounted for in the SLT-A, SLT-B, SLT-C and SLT-D rows.

Scope statements from the paper were recorded as written. The paper states that its operating claims are SNV-calibrated and that the clinical cohorts are matched-normal concordance analyses. Those scope statements are consistent with the printed tables reviewed here. The verdict is REPRODUCED_CLEAN for the five checked F1 values only, and it does not extend to the paper's broader claims about clinical utility or workflow performance.
