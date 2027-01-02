# Audit Report: Detectable clonal mosaicism from birth to old age and its relationship to cancer

- Work ID: `nutr-pmc3366033`
- Track: `nutrition-epi`
- DOI: `10.1038/ng.2271`
- PMCID: `PMC3366033`
- Journal: Nature Genetics

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC3366033, cached for this audit and identified by the anchor below. The article uses SNP-microarray data from GENEVA studies to detect large clonal mosaic anomalies (duplications, deletions and copy-neutral uniparental disomy) in peripheral blood. It reports how their frequency changes with age, where they cluster relative to hematological cancer regions, and a hazard ratio for incident hematological cancer across three cohorts.

- `pmc_pmc3366033` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3366033&retmode=xml` (SHA-256: `306ea3eec55496a63bf24487a2a58e6985edf229a0e36d63088ddd687668c7bf`)

Supplementary Tables 1 to 7, the Supplementary Note and the supplementary figures were not retrieved, so any statement that depends on them is marked as not retrieved. The cached XML contains one printed table (Table 1) and seven figure legends; no figure image was read. Where a value below comes from a figure legend, it is identified as printed in that legend. The automated precheck reported one table, seven figures and zero retracted references, and the automated lead scan returned no leads.

![Audit mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The following printed statements were examined. Each quote is taken from the cached XML.

1. Multiple mosaics and hematological cancer: "Five of the 15 mosaic subjects with incident hematological cancer had more than one mosaic anomaly, which is higher than in the remaining subjects within this set of cohort samples (25/134), although not significantly so (p=0.18)." Not sealed: the count 5 is printed as the word "Five" (see the falsification section). Hand recomputation reproduces p = 0.18.
2. Overall frequency: "at least one clonal mosaic anomaly in 0.80%" and "There were 514 mosaic anomalies in 404 of 50,222 subjects analyzed." Checked by sealed check chk-01.
3. Age frequency: "The mosaic frequency is 0.2% in both the 0-14 (15/8535) and 15-29 year old group (16/6739)". Checked by sealed check chk-02.
4. Reproducibility: "For clonal mosaic anomalies in duplicate samples, the reproducibility is 15/22 = 68%". Checked by sealed check chk-03.
5. Hazard ratio: "The hazard ratio estimate for mosaic status is 10.1 (95% CI=5.8 – 17.7) with a p-value of 3 × 10-10". The interval midpoint was checked by sealed check chk-04. The p-value was not sealed (see the falsification section).
6. Copy-number gain: "p-value for gain=0.01, loss=5 × 10-11, aUPD=6 × 10-8; OR (95% CI) for gain = 1.032 (1.005 – 1.061)". The interval midpoint was checked by sealed check chk-05. The p-value for gain was not sealed (see the falsification section).
7. Study sizes: Table 1 prints a sample size for each of 15 studies. The text states "There were 514 mosaic anomalies in 404 of 50,222 subjects analyzed."
8. Time to diagnosis: "the median time of 3.5 years between DNA sampling and hematological cancer diagnosis provides a very rough minimum estimate (range 3.5 months to 10.7 years with N=15; see Figure 7)". The Figure 7 legend prints the 15 times in months.
9. Prior cancer fraction: "This fraction was estimated as 2.8% (95% CI=1.0 – 4.7%) in 291 mosaic subjects".

## Deterministic Forensic Verification

Kernel rows run: 5. Kernel rows passed: 5. Kernel rows sealed: 5 (chk-01 to chk-05, all REPRODUCED_CLEAN).

| Check | Type | Printed values | Recomputed result |
| --- | --- | --- | --- |
| chk-01 | contingency, percentage from count | 404 of 50,222; 0.80% | 404 / 50,222 = 0.8044%, rounds to 0.80% |
| chk-02 | contingency, percentages from counts | 15 of 8,535 and 16 of 6,739; both 0.2% | 0.1757% and 0.2374%, both round to 0.2% |
| chk-03 | contingency, percentage from count | 15 of 22; 68% | 15 / 22 = 68.18%, rounds to 68% |
| chk-04 | log-scale interval midpoint | HR 10.1; CI 5.8 to 17.7 | Geometric midpoint of the interval is 10.13, inside the rounding tolerance of 10.1 |
| chk-05 | log-scale interval midpoint | OR 1.032; CI 1.005 to 1.061 | Geometric midpoint of the interval is 1.0326, inside the rounding tolerance of 1.032 |

The interval midpoint checks were run on the printed ratios. The comparison of 5 of 15 with 25 of 134 is not sealed: the count 5 is printed only as a word, so it cannot be bound to a digit. The CI width for the hazard ratio is 1.12 on the log scale and for the copy-number gain odds ratio is 0.054, both above the 0.05 width at which the kernel treats a midpoint check as substantive.

Hand recomputations that were not sealed, recorded for transparency:

- Copy-number loss and aUPD p-values (5 × 10-11 and 6 × 10-8) fall inside the rounding-feasible range of a Wald test on the log scale, computed from their printed odds ratios and intervals over the full rounding box.
- The age odds ratio (1.05, CI 1.04 to 1.07, p = 2 × 10-16) falls inside the rounding-feasible range (about 2 × 10-28 to 5 × 10-6). It is therefore consistent and not a finding.
- The summary log odds ratio 0.05 and odds ratio 1.06 in the Figure 6 legend are mutually consistent under rounding.
- Cohort sizes in the Glaucoma (NHS 363 and HPFS 285), Lung Cancer (PLCO 1,600) and Prostate Cancer (MEC 6,314) strata sum to 8,562, which matches the stated total. The four event cells (8,323, 90, 134 and 15) also sum to 8,562.
- The leukemia subtypes listed in the text (4, 6, 1, 1, 1 and 2) sum to the 15 incident cases.
- Mosaic type percentages (15.6%, 50.4% and 34.0%) of 514 anomalies are reproduced by integer counts 80, 259 and 175, which sum to 514.
- The sum of the 15 Table 1 study sizes is 50,498, not 50,222 (see below).
- The 2 x 2 comparison of 5 of 15 with 25 of 134 (not sealed, see above): Fisher exact p = 0.185 and uncorrected chi-square p = 0.179, both round to the printed 0.18.

## Counterfactual Mechanism & Sensitivity Analysis

The central text claims are the mosaic frequency by age, the overlap with hematological cancer, and the hazard ratio for incident hematological cancer. The sealed checks support the counts, percentages, and the intervals for the hazard ratio and for the copy-number gain odds ratio. They do not test the estimates themselves, because the underlying individual-level data are not part of the source.

Five items were examined and are not sealed. Each is listed with the reason it could not be sealed and with the computed alternatives.

First, the count total. Table 1 prints a sample size for each study, and their sum is 50,498 (printed values, summed). The text states 50,222 subjects analyzed, a difference of 276 (derived, 0.55% of 50,498). The Table 1 footnote defines its counts as the "Total number of subjects with genotyped samples analyzed in this study", which reads as the same population. The Methods, however, say that low-quality samples were removed, with a mean pass rate of 99.1% for the method from which all mosaics were identified, and that "Sample sizes for analyses vary". A loss of 0.55% is of the size that removal would produce. The number removed is printed only in supplementary material that was not retrieved, if at all, so the gap can be neither confirmed nor ruled out as quality-control removal. The overall frequency is insensitive to this choice: 404 / 50,498 = 0.800% and 404 / 50,222 = 0.804%, and both round to 0.80%.

Second, the hazard ratio p-value. The printed p of 3 × 10-10 does not match a Wald test computed from the printed interval (derived, about 2 × 10-16 to 1 × 10-15 over the rounding box). The paper does not state whether its p-value comes from a Wald, score or likelihood-ratio test, and the model has 15 events. Under the paper's stated method of a stratified Cox model, the choice of test determines the p-value, so the discrepancy is not deterministic. The interval midpoint is consistent with the printed ratio, so the discrepancy concerns the p-value alone. The significance decision is unchanged under any of these tests, because all give p well below 0.05.

Third, the copy-number gain p-value. The printed p of 0.01 does not match a two-sided test computed from the printed interval (derived, 0.019 to 0.028 for a Wald test on the log scale; 0.021 to 0.030 for the odds-ratio form of z). The one-sided value is 0.009 to 0.014, which does round to 0.01. The paper does not state whether its tests are one- or two-sided, although it reports other one-tailed p-values in the same section. The discrepancy therefore depends on an unstated tail choice and is not sealed. Under either reading the age effect for copy-number gain is below 0.05.

Fourth, the time values in the text. The text states a median of 3.5 years and a range up to 10.7 years. The Figure 7 legend prints 15 times in months. Their median is 42.9 months, which is 3.575 years, and their maximum is 130.5 months, which is 10.875 years. Both miss the printed text values when a year is taken as 12 months. If the legend counts a month as 30 days and the text a year as 365.25 days, the same times are 3.52 and 10.72 years, which round to the printed 3.5 and 10.7 (derived). One month-length convention reproduces both values, so this is explained and is not a finding.

The prior cancer fraction of 2.8% (95% CI 1.0 to 4.7%) in 291 blood-DNA mosaic subjects is called an estimate in the text. No whole count out of 291 gives 2.8%: 8 gives 2.7% and 9 gives 3.1% (derived). Three of 107 gives 2.80%, but the paper does not state a base of 107. The value is therefore not sealed.

## Falsification Checks & Alternative Explanations

The sealed checks were rerun under the alternatives the paper does not rule out where an alternative exists. For percentages from counts, the denominator is the printed n, and the counts are printed. The p = 0.18 comparison could not be bound and is not part of the sealed set; its hand recomputation is listed in the deterministic section.

The leukemia-type description states that the 15 cases are "about evenly divided between mature B-cell neoplasms and myeloid malignancies". The printed counts give 9 B-cell neoplasms (six CLL, two non-Hodgkin lymphomas and one myeloma) and 6 myeloid malignancies (four myeloid leukemias, one MDS and one MPD). This is a qualitative description of printed counts and is not sealed. It is recorded here so that a reader can compare it with the counts.

Apart from the time values, which a 30-day month explains, the unsealed items remain open. Each is listed with its printed values, derived values and the unstated method that prevents a deterministic finding: the Table 1 total (quality-control removal not quantified), the hazard ratio p-value (test not stated), the copy-number gain p-value (tail choice not stated), and the 2.8% estimate (estimation method in the unretrieved Supplementary Note).

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the five sealed checks. It does not cover the unsealed items above, which remain open for review. It does not test the analyses themselves, because individual-level data, the supplementary tables and the supplementary note were not available. It does not assess whether the anomaly calls are correct. The audit is limited to internal consistency of the printed numbers and to arithmetic recomputation from printed counts and intervals. Where a statement depends on a supplementary table, the statement was not checked.
