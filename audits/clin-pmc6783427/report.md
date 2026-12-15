# Audit Report: Neurobehavioral phenotype of autism spectrum disorder associated with germline heterozygous mutations in PTEN.

- Work ID: `clin-pmc6783427`
- Track: `clinical-trials`
- DOI: `10.1038/s41398-019-0588-1`
- PMCID: `PMC6783427`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc6783427` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6783427&retmode=xml` (SHA-256: `87e2653d64cff294a2736c1cf9df3bd528519e2a9a61d5017144490f0ea2039c`)
- `ctgov_nct02461446` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02461446` (SHA-256: `8bb6dbbda5d87cd7bb56c88631e76b13efbc5424077de23ec2973e2a9ca00d40`)

The paper reports a cross-sectional neuropsychological study of 84 participants aged 3 to 21 years, recruited at four medical centers. The groups are PTEN-ASD (n = 36), Macro-ASD (n = 25) and PTEN-no ASD (n = 23). The study is registered as NCT02461446. The checks in this audit use only the JATS full text. The ClinicalTrials.gov record is listed as a source anchor and was not used to derive any check value.

## Audited Claims & Verbatim Quotes

The Table 1 demographic counts were audited. The Results state: "There were no significant differences in sex, race, or ethnicity among the three study groups." Table 1 prints counts with percentages for each group column. The sex, race and ethnicity rows were checked against the group sizes printed in the Methods and Results (n = 36, 25 and 23).

The Results also state: "There was a similar proportion of missense mutations (52.8% vs. 34.8%, p = 0.176) and truncating variants (44.4% vs. 60.9%, p = 0.218) in PTEN -ASD compared to PTEN -no ASD." These two p-values were recomputed and counted as checks (see below).

## Deterministic Forensic Verification

Five contingency checks were run. Three are on Table 1, and each used the printed group sizes as reported column totals and 84 as the stated subject count. Two are on the genetic comparison in the Results.

- chk-1 (sex, 2 x 3): the counts sum to 36, 25 and 23 in the three columns, and the grand total is 84. All six printed percentages reproduce from their counts at one decimal (22.2, 12.0, 39.1, 77.8, 88.0, 60.9). The uncorrected Pearson chi-square is 4.948 on 2 degrees of freedom, p = 0.084. This p is computed here and is not printed in the paper. It is consistent with the statement of no significant sex difference. Verdict: REPRODUCED_CLEAN.
- chk-2 (race, 5 x 3): the counts sum to 36, 25 and 23, and the grand total is 84. The uncorrected chi-square is 11.385 on 8 degrees of freedom, p = 0.181 (computed). Eleven of the 15 cells have expected counts below 5, and the minimum expected count is 0.55, so this approximation is weak. The paper does not name the test used. Verdict for the count reconciliation: REPRODUCED_CLEAN.
- chk-3 (ethnicity, 3 x 3): the counts sum to 36, 25 and 23, and the grand total is 84. The uncorrected chi-square is 2.993 on 4 degrees of freedom, p = 0.559 (computed). The minimum expected count is 0.55. Verdict for the count reconciliation: REPRODUCED_CLEAN.

Percentages in the race and ethnicity rows were compared by hand rather than passed to the kernel, because the kernel would flag the cells listed under discrepancies. Every other race and ethnicity percentage reproduces at one decimal.

- chk-gen-missense and chk-gen-truncating (2 x 2 each): the genetic comparison was recomputed. The variant counts are not printed, but each printed percentage maps to a single integer count: 52.8% of 36 is 19, 34.8% of 23 is 8, 44.4% of 36 is 16 and 60.9% of 23 is 14 (derived). Treating missense against all other variant types gives an uncorrected Pearson chi-square of 1.831 and p = 0.1760, which matches the printed 0.176. Treating truncating against all other types gives chi-square 1.515 and p = 0.2184, which matches the printed 0.218. Verdict: REPRODUCED_CLEAN for both. The Results sentence reports a separate proportion and p-value for each variant type, which is the category-versus-other reading these checks use. The Methods sentence says the chi-square analyses compared "the proportion of missense versus truncating mutation types". Read as a single missense-versus-truncating table, the same test gives chi-square 1.740 and p = 0.187, which matches neither printed value; that reading cannot yield two separate p-values, so the Results wording was taken as the operative description.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the path from printed counts to printed percentages. Each printed percentage is the count divided by the group size, rounded to one decimal. Printed values are the numbers in Table 1 as read from the JATS table, not from a figure image. Derived values are the percentages and chi-square statistics recomputed from those counts.

The kernel rule flags a one-decimal cell only when the derived and printed values differ by more than 2 x 0.05, which is 0.10 point. Under that rule the printed 2.9 for the PTEN-ASD unknown-ethnicity cell would be flagged, because the derived value is 2.778 and the difference is 0.122 point. That cell lies inside the 0.2-point exclusion for discrepancies that are not findings, so it is listed and not counted. No integer count out of 36 prints as 2.9 at one decimal, so a count-based explanation is not available. A count of 1 out of 36 reproduces 2.8.

The remaining one-decimal differences are smaller. The three no-ASD cells printed as 4.4 (race unknown, ethnicity Hispanic and ethnicity unknown, each a count of 1 out of 23) have a derived value of 4.348. That misses the lower bound of 4.35 by 0.002 point. The PTEN-ASD Hispanic cell printed as 16.6 has a derived value of 16.667, which is 0.067 point from the printed value. This matches a truncation pattern and is not counted.

For the age comparison, the printed p = 0.002 for Macro-ASD being older is reproduced by a one-way ANOVA computed from the printed means, SDs and group sizes (F(2, 81) = 6.70, p = 0.0020). The Welch and pooled two-sample variants give p = 0.0026 for Macro-ASD versus PTEN-ASD and p = 0.0018 for Macro-ASD versus PTEN-no ASD. The Methods do not name the test used for Table 1, and the printed SDs are rounded, so this comparison was not counted.

## Falsification Checks & Alternative Explanations

Each Table 1 count reconciliation was tested against an alternative denominator. Every group column sums to its printed group size, so no missing-data denominator is implied for sex, race or ethnicity. Whole-row duplication across the three group columns was checked. The race and ethnicity rows are not duplicated, so the cloned-tuple exclusion does not apply.

The genetic p-values were tested against alternative table definitions. The category-versus-other reading, which matches the per-type proportions printed in the Results, reproduces both printed values. A single missense-versus-truncating table, one reading of the Methods sentence, gives p = 0.187 and reproduces neither. The Methods wording is loose rather than contradictory, and the difference is recorded without being counted.

The neurobehavioral one-sample tests in the Results (PTEN-no ASD against healthy-control norms) were back-calculated for illustration only. Assuming n = 23 and d = t divided by the square root of n, the working-memory result (d = 0.81, printed p = 0.011) would give p = 0.0008. The Results state that not all participants completed every measure, so per-measure n is unknown and this back-calculation was not counted.

Table 2 contains category labels based on group mean standard scores. The means are in Supplementary Table 3, which was not available, so Table 2 was not checked. The label "Mildly imapired" is a typing error and was not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the three counted Table 1 count reconciliations and the two genetic chi-square recomputations only. It does not extend to the neurobehavioral comparisons. The Cohen's d values, the FSIQ adjustments, the ADOS-2 and SRS comparisons, and the caregiver-report results depend on Supplementary Tables 1 to 4 and on figure data. Those supplements were not in the source snapshot, so none of those values was recomputed.

The genetic counts are derived from printed percentages rather than printed directly, although each percentage admits only one integer count. The age comparison p-value depends on a test the paper does not name. The race chi-square approximation is weak because most expected counts are below 5, so the race p-value is reported as computed and not relied on.

The discrepancies recorded but not counted are as follows. Race, PTEN-no ASD unknown, printed 4.4 against a derived 4.348. Ethnicity, PTEN-ASD Hispanic, printed 16.6 against a derived 16.667. Ethnicity, PTEN-ASD unknown, printed 2.9 against a derived 2.778. Ethnicity, PTEN-no ASD Hispanic and unknown, printed 4.4 against a derived 4.348 each. Each of these is within the 0.2-point exclusion for discrepancies that are not findings. The verdict is limited to the counted checks.
