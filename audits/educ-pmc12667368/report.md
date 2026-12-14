# Audit Report: Biological Principles Successfully Guide Students' Generative Mechanistic Reasoning.

- Work ID: `educ-pmc12667368`
- Track: `education-policy`
- DOI: `10.1187/cbe.24-12-0298`
- PMCID: `PMC12667368`
- Journal: CBE—Life Sciences Education

## Target Work & Canonical Source Anchors

- `pmc_pmc12667368` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12667368&retmode=xml` (SHA-256: `30897b7a8f838cb5362ad80667a7e4c69ca413e3aaf59dae4eca6ba791f2f9e8`)

The target is a 2025 education article in CBE—Life Sciences Education. Its quantitative content is limited to one table of counts: Table 5 cross-tabulates 42 audio-recorded small-group discussions by whether students used the principle of flux to guide their reasoning (27 discussions, 15 discussions) and by whether the discussion was domain-plausible or partially domain-plausible. The discussions come from an introductory physiology course during summer 2020, from 14 volunteer students who formed five groups. The published record gives a received date of 2025-01-02, an accepted date of 2025-09-30, and a publication date of 2025-12-01. The canonical source is the PMC JATS XML listed above. Table 5 is encoded as text in that XML, so its cell counts were read directly from the source rather than from an image.

## Audited Claims & Verbatim Quotes

The audited claim is the comparison reported in Table 5 and in the Results paragraph on RQ2. The table text reads: "17 (63%) 10 (37%) 27 Did Not Use Flux To Guide 4 (27%) 11 (73%) 15 Total 21 21 42". The printed test statistic is stated as "χ 2 = 5.081, p = 0.02" (Table 5 and the Results paragraph for RQ2). The Methods state: "We used a χ 2 test to determine whether the proportion of discussions that were fully domain-plausible and used flux to guide reasoning was significantly greater". The sample size is stated as: "Three to five groups recorded their discussions each week, which resulted in the 42 discussions analyzed in this study." The Results also state: "27% of discussions ( n = 4) where students did not use flux to guide their reasoning were fully domain-plausible." All quotations were obtained with the desk quote tool against the cached PMC XML.

## Deterministic Forensic Verification

Two checks were run. Both carry the REPRODUCED_CLEAN verdict.

1. Contingency check (chk-1) on the 2x2 table [[17, 10], [4, 11]]. Row totals 27 and 15, column totals 21 and 21, and grand total 42 all match the printed margins. The printed row percentages (63, 37, 27, 73, at 0 decimals) were recomputed from the counts: 17/27 = 62.96, 10/27 = 37.04, 4/15 = 26.67, and 11/15 = 73.33. Each rounds to the printed value. The printed p = 0.02 was compared with the uncorrected Pearson chi-square p-value for this table.
2. Test-statistic check (chk-2) on the printed chi-square of 5.081 with 1 degree of freedom and a two-sided tail. The uncorrected Pearson statistic recomputed from the table is 5.0815 (exact value 5.081481). The corresponding two-sided p-value is 0.024183, which rounds to the printed 0.02.

Values printed in the paper: all cell counts, margins, percentages, the chi-square value 5.081, and p = 0.02. Values derived by me from the printed counts: expected cell counts (13.5 for the domain-plausible and partially domain-plausible cells in the used-flux row, and 7.5 in the did-not-use row), the Pearson statistic 5.0815, the two-sided p 0.02418, and the one-sided p 0.01209. Rounding bounds: the printed statistic 5.081 corresponds to a true value in the interval 5.0805 to 5.0815, and the two-sided p over that interval is 0.024182 to 0.024196, which rounds to 0.02 in every case. No value in this section was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed p = 0.02 is reproduced by the uncorrected Pearson chi-square with a two-sided tail. The same 2x2 counts give different p-values under other tests, all derived by me from the printed counts. A Yates-corrected chi-square gives 3.7333 and p = 0.05334. A two-sided Fisher exact test gives p = 0.05163, and the one-sided Fisher exact test gives p = 0.02581. The one-sided uncorrected chi-square gives p = 0.01209. Under the two-sided Fisher and Yates tests, the p-value is above 0.05, so the "significantly greater" statement would not hold at alpha 0.05. Under the one-sided uncorrected test, the p-value would be 0.012 rather than the printed 0.02. The printed value therefore matches exactly one of the tests considered, namely the uncorrected two-sided Pearson test, and the paper's significance claim depends on that choice.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested against the printed values. First, a continuity correction: the Yates-corrected p of 0.05334 does not reproduce the printed p, so the printed value is not explained by that correction. Second, an exact test: the two-sided Fisher p of 0.05163 does not reproduce the printed value. Third, tailedness: the Methods phrase "significantly greater" suggests a one-sided test, but the printed p matches a two-sided test, and the one-sided uncorrected value is 0.012. Fourth, a counting error: the margins, the percentages, and the total of 42 are internally consistent and agree with the stated sample of 42 discussions.

The chi-square test treats the 42 discussions as independent units. The Methods state that the 14 students formed five groups and that the groups were recorded across the term, so discussions from the same group and student are not independent. This is a limitation of the test, not a numeric discrepancy, and it was not quantified here.

Discrepancies seen but not counted: the Methods sentence describes the compared proportions as "the proportion of discussions that were fully domain-plausible and used flux" versus the "fully domain-plausible discussions that did not use flux," whereas Table 5 compares the domain-plausible and partially domain-plausible columns within each flux-use row. The 2x2 table supports the reported statistic under the row-wise reading, but the sentence is not worded to match it. The printed p matches the two-sided uncorrected test, and the Methods do not state the tail or the correction, so the tailedness and correction ambiguities were recorded here rather than as a mismatch. The Results paragraph for RQ2 also describes the percentages and the statistic without restating the tail.

## Limitations & Scope of Verdict

The verdict covers the printed counts and the printed chi-square of Table 5 only. Tables 1 through 4 are coding frameworks and transcript excerpts, which contain no numeric statistics, and they were not recomputed. The bar chart of code frequencies described in the RQ1 results was not read. The supplementary PDF listed in the precheck (cbe-24-ar51-s001.pdf) was not opened, and no raw transcripts or coding files were available, so inter-rater agreement and the discussion-level codes could not be checked. The verdict does not assess the coding reliability, the choice of rubric, or the causal interpretation in the Discussion. The two checks support only the statement that the printed statistic and percentages are arithmetically consistent with the printed counts under the uncorrected two-sided test named in the Methods. The sensitivity of the significance decision to test choice is reported above as a scope note.
