# Audit Report: Cluster analysis identifies high-risk phenotypic groups for revision following 1-3 level lumbar fusion in a disadvantaged inner-city population.

- Work ID: `appl-pmc13213315`
- Track: `applied-econ`
- DOI: `10.1016/j.xnsj.2026.100892`
- PMCID: `PMC13213315`
- Journal: North American Spine Society journal

## Target Work & Canonical Source Anchors

The audited article is a retrospective, single-centre cohort study of patients who underwent a 1-3 level lumbar fusion for stenosis between 2022 and 2024, using two-step cluster analysis to identify three demographic and social patient phenotypes. The canonical source is the PMC JATS XML recorded in the source snapshot. The precheck found two tables (Table 1, demographics of clusters; Table 2, cluster outcomes), two figures and no supplement, and no trial registration number.

The analysed cohort is N = 459. The Methods state that 462 patients were screened and that "3 patients out of 462 were excluded due to missing data", which implies complete-case analysis with 459 patients. The cluster sizes printed in both tables are 198 (cluster 1), 99 (cluster 2) and 162 (cluster 3), and they sum to 459.

## Audited Claims & Verbatim Quotes

The audit tested whether each printed count, denominator and percentage agrees, whether the stratum counts sum to the cluster sizes, and whether the printed chi-squared p-values reproduce from the printed counts. The verbatim sources, extracted with `desk.py quote`, are:

1. Methods exclusion statement: "A total of 3 patients out of 462 were excluded due to missing data" (`.//sec[@id='sec0002']`).
2. Results sex: "316 of 459 (69.0%) patients were female" (`.//sec[@id='sec0003']`).
3. Results race: "423/459, 92.4%" as the non-White share (`.//sec[@id='sec0003']`).
4. Results, revision: "Cluster 1 was significantly more likely to require revision surgery (9.1% vs. 2.0% vs. 3.1%, p = .01)" (`.//sec[@id='sec0003']`).
5. Results, return to OR: "Cluster 1 also trended towards increased 90 d return to OR (12.1% vs. 9.1% vs. 3.1%, p = .053)" (`.//sec[@id='sec0003']`).
6. Results, persistent opioid use: "persistent opioid use (16.2% vs. 9.1% vs. 8.6%, p = .056)" (`.//sec[@id='sec0003']`).
7. Table 1 cluster 1 commercial insurance: "13 (3.3%)" (`.//table-wrap[@id='tbl0001']`).
8. Table 2 cluster 3 90-day ER visit: "27 (6.7%)" (`.//table-wrap[@id='tbl0002']`).
9. Methods test: "compared using the chi-squared test" (`.//sec[@id='sec0002']`).

## Deterministic Forensic Verification

Six contingency checks are counted in the verdict, all run with the `contingency` kernel (`verify_contingency`): four cluster-column margin checks (sex, race, insurance and psychiatric medication) and two chi-squared p-value checks. All six are clean. Count and percentage pairs in Table 1, Table 2 and the Results text were also recomputed; the mismatches found there are recorded below as uncounted discrepancies. Printed values are the counts, cluster sizes, percentages and p-values in the article. Derived values are the exact shares, the complementary non-event counts used in the p-value checks (cluster size minus events), and the sums of stratum counts.

| Check | Content | Kernel verdict (counted) |
|---|---|---|
| chk-t1-sex-cluster-margin | Sex counts per cluster sum to 198, 99, 162 | REPRODUCED_CLEAN |
| chk-t1-race-cluster-margin | Race counts per cluster sum to 198, 99, 162 | REPRODUCED_CLEAN |
| chk-t1-insurance-cluster-margin | Insurance counts per cluster sum to 198, 99, 162 | REPRODUCED_CLEAN |
| chk-t1-psych-cluster-margin | Psychiatric medication counts per cluster sum | REPRODUCED_CLEAN |
| chk-t2-revision-p | Revision surgery 18/198, 2/99, 5/162, printed p = .01 | REPRODUCED_CLEAN (recomputed 0.0105) |
| chk-t2-persistent-opioid-p | Persistent opioid 32/198, 9/99, 14/162, printed p = .056 | REPRODUCED_CLEAN (recomputed 0.0556) |

Recorded discrepancies, not counted. Of 14 Results and Abstract pairs over N = 459, six do not match at that denominator. The exact shares are as follows. 316/459 gives 68.845 percent against the printed 69.0. 423/459 gives 92.157 against 92.4. 25/459 gives 5.447 against 5.5. 55/459 gives 11.983 against 12.1. 119/459 gives 25.926 against 26.0. 149/459 gives 32.462 against 32.4. The other eight Results values in that batch (for example 88/459 = 19.2, 47/459 = 10.2 and 244/459 = 53.2) are consistent.

The Table 1 mismatch is the cluster 1 commercial insurance cell, 13 of 198, which gives 6.566 percent against the printed 3.3. The Table 2 mismatch is the cluster 3 ER visit, 27 of 162, which gives 16.667 percent against the printed 6.7. The 90-day return-to-OR sentence gives 12.1, 9.1 and 3.1 percent, while the Table 2 counts (13/198, 1/99 and 5/162) give 6.6, 1.0 and 3.1 percent. The printed 12.1 and 9.1 are the percentages of the 90-day readmission row (24/198 and 9/99) rather than of the return-to-OR row.

The non-White group is defined here as all race categories other than White. The Table 1 counts for Black (149), American Indian (3), Asian (7) and Other (244) sum to 403, which is 87.8 percent of 459. The text prints 423 non-White patients and 92.4 percent. The race rows reproduce the printed White total of 56 (31 + 7 + 18), so 459 minus 56 gives 403.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram lists each recorded discrepancy beside the value recomputed from its count; none of these values is counted in the verdict. The counterfactual that would reproduce the printed figure was enumerated for each. For the Results values 69.0, 12.1, 5.5, 26.0 and 32.4, no whole-number count out of 459 gives the printed value, so the printed count or percentage must differ from the stated denominator. For Table 1 cell 13 of 198 (printed 3.3) and Table 2 cell 27 of 162 (printed 6.7), no whole-number count gives the printed value at the stated cluster size; the nearest counts for printed 3.3 at N = 198 are 6 (3.03) and 7 (3.54), and the nearest for printed 6.7 at N = 162 are 10 (6.17) and 11 (6.79).

For the printed 92.4 percent the count 424 out of 459 reproduces the value (92.37 percent). For the printed 69.0 percent with count 316, the denominator 458 reproduces the value (69.0). Denominator 458 also reproduces the printed 423/458 (92.4) and 119/458 (26.0). Several other printed values are reproduced by denominators in the range 451 to 460 (for example 25/455 = 5.5). These alternative denominators are a sensitivity result only; they are not stated in the article, and the Methods describe one complete-case denominator of 459.

For the 90-day return to OR, the printed 12.1 is reproduced by 24 of 198, and the printed 9.1 by 9 of 99. The Table 2 counts for return to OR (13, 1 and 5) are not reproduced by those percentages.

The two chi-squared p-values reproduce: revision surgery gives 0.0105 from the printed counts (printed .01), and persistent opioid use gives 0.0556 (printed .056). The Methods do not state the test variant, so the chi-squared uncorrected variant was used, which the kernel reports as `chi2_uncorrected`.

## Falsification Checks & Alternative Explanations

The verdict counts only the six clean checks. Each cites the Methods sentence on the chi-squared test as its methods quote, which is the falsification field required for a clean result. The percentage mismatches were reviewed as possible defects and were not counted, because each has a benign reading that the printed values cannot exclude.

The first benign reading is a different denominator. Several flagged Results values are reproduced by denominators between 451 and 460; for example 458 reproduces 316/458 = 69.0, 423/458 = 92.4 and 119/458 = 26.0. The article states one complete-case denominator of 459, but a per-variable denominator after a small number of missing values cannot be excluded from the printed numbers.

The second benign reading is a transcription slip in a single cell. Table 1 prints 13 (3.3%) for cluster 1 commercial insurance, where 13/198 is 6.6 percent, and Table 2 prints 27 (6.7%) for cluster 3 ER visits, where 27/162 is 16.7 percent; the second differs only by a missing leading digit. One-cell slips of this kind do not change any count used in the p-value checks.

The third benign reading is a row mix-up in the prose. The 90-day return-to-OR sentence gives 12.1 and 9.1 percent, which equal the 90-day readmission row (24/198 and 9/99) rather than the return-to-OR counts (13/198 and 1/99).

For the non-White total, the text prints 423 (92.4 percent) while the race rows give 459 minus 56 White patients, or 403. The Results text states that 92.6 percent of the "Other" race category identified as Spanish/Hispanic/Latino, so the article does use ethnicity data alongside race. A definition that counts Hispanic White patients as non-White would yield a figure above 403, but the article prints no ethnicity breakdown within the White row, so this reading could not be tested and the difference is left unresolved rather than counted.

The two chi-squared checks show that the revision and persistent opioid p-values reproduce from the printed counts, so the reported significance decisions for those outcomes do not depend on the flagged percentages.

## Limitations & Scope of Verdict

The audit covers the arithmetic of the printed counts, cluster sizes, percentages and two chi-squared p-values, as presented in the JATS XML. It does not assess the cluster analysis itself, the regression models in Figure 2, the mean-based outcomes in Table 2 (operative time, blood loss, length of stay, follow-up time), or the Table 1 mean-based rows (age, BMI, ADI, CCI). It does not check the one-way ANOVA results or the Tukey post-tests, because the Methods do not print enough values for recomputation.

The two figures were not examined, and no value was read from a figure image. No supplement or underlying data file was available. The other Table 2 p-values (for example .053 for 90-day return to OR, and values from .4 to .8 for the non-significant outcomes) were not reproduced, because the test variant or the complete-case counts for them were not confirmed. The article also reports the "Other" race category as effectively Hispanic or Latino (92.6 percent of that category), which is not a printed count and was not checked.

The verdict is REPRODUCED_CLEAN on the six counted checks: four margin sums and two chi-squared p-values. The percentage mismatches in Table 1, Table 2 and the Results text are recorded as observations with their benign readings and are not treated as defects. The verdict does not certify those printed percentages, and it makes no statement about the intent behind any printed value.
