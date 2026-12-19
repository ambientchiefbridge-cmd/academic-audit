# Audit Report: A phase-II randomized controlled pilot study of nicotinamide riboside supplementation in older adults with amnestic mild cognitive impairment.



- Work ID: `clin-pmc13386481`
- Track: `clinical-trials`
- DOI: `10.1002/alz.71605`

## Target Work & Canonical Source Anchors

- `pmc_pmc13386481` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13386481&retmode=xml` (SHA-256: `b2b4018b7f303a627b596ffe4078290aa97d372478382d34e7a5d3218e33575a`)
- `ctgov_nct03482167` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03482167` (SHA-256: `2baa6abacd13218b566c0e6dfab3d8a930d1f31dad2ba8a4fe349c5f2d3866df`)

The target is a phase-II, 12-week, double-blind, randomized, placebo-controlled pilot trial of nicotinamide riboside (NR, 500 mg twice daily) in 52 adults aged 65 and over with amnestic mild cognitive impairment. Three participants were withdrawn before treatment, so 49 started treatment (placebo 25, NR 24; Table 1). Forty-two completed the intervention (placebo 20, NR 22). The primary outcome is change in cognitive function at week 12. Secondary outcomes are total cerebral blood flow, blood pressure and arterial stiffness. Exploratory outcomes include regional blood flow and blood NAD metabolites.

The auditable inputs are the JATS full text (cached as PMC13386481_fullText.xml) and the ClinicalTrials.gov record NCT03482167. The five tables were transcribed from the JATS. Figure 1 (the participant flow diagram) was not read. The Supporting Information (Tables S1 to S6, Table M1 and the supplemental methods) was not retrieved.

Row counts for this bundle: 3 sets of count rows from Table 1 (sex, ethnicity and race) were sealed as contingency checks, covering 2 rows for sex, 2 for ethnicity and 4 for race. The remaining Table 1 rows, 39 interaction rows across Tables 2 to 5, and the text statements were checked off-kernel and are not sealed.

## Audited Claims & Verbatim Quotes

The Results state that 42 participants completed the study (NR 22, placebo 20) and that blood NAD+ increased twofold in the NR group. The Table 1 rows that the sealed checks use are "Female sex—no. (%) 18 (72) 13 (54) 31 (63)" and "Male sex—no. (%) 7 (28) 11 (46) 18 (37)". The Table 1 header reads "Placebo ( n = 25) NR ( n = 24) Total ( n = 49)". The footnote states "Race or ethnicity were reported by the participant", and the sealed checks use it as the methods quote.

The Results give the baseline plasma pTau-217 as "0.35 ± 0.066 pg/mL". The Table 1 total column reads "0.35 ± 0.040". The Results also state that the delayed-recall component of the Logical Memory subtest had the largest effect size (d = 0.607, p = 0.062), which matches the Table 3 row labelled Logical memory II.

## Deterministic Forensic Verification

Sealed checks (contingency, 3 checks). Each check tests one binary or categorical Table 1 variable across the placebo and NR arms and in total. The count cells, arm and total denominators, and printed percentages were bound to verbatim JATS tokens. Row and column sums and the percentage for each cell were recomputed with the printed denominators.

Sex (chk-1). The female counts are 18 of 25 placebo (72 percent), 13 of 24 NR (54.2 percent, printed 54) and 31 of 49 total (63.3 percent, printed 63). The male counts are 7 of 25 (28 percent), 11 of 24 (45.8 percent, printed 46) and 18 of 49 (36.7 percent, printed 37). The arms sum to 25 and 24, and the sexes sum to 31 and 18, which equals 49.

Ethnicity (chk-2). Hispanic or Latino counts are 1 of 25 (4 percent), 1 of 24 (4.2 percent, printed 4) and 2 of 49 (4.1 percent, printed 4). Not Hispanic or Latino counts are 24 of 25 (96 percent), 23 of 24 (95.8 percent, printed 96) and 47 of 49 (95.9 percent, printed 96). The unknown category is zero in every column and is not included in the table.

Race (chk-3). Asian counts are 2 of 25 (8 percent), 0 of 24 and 2 of 49 (4.1 percent, printed 4). Black or African American counts are 7 of 25 (28 percent), 1 of 24 (4.2 percent, printed 4) and 8 of 49 (16.3 percent, printed 16). White counts are 16 of 25 (64 percent), 22 of 24 (91.7 percent, printed 92) and 38 of 49 (77.6 percent, printed 78). More than one race counts are 0 of 25, 1 of 24 (4.2 percent, printed 4) and 1 of 49 (2.0 percent, printed 2). Each arm sums to its printed n (25 and 24).

All three sealed checks carry the verdict REPRODUCED_CLEAN, with 26, 26 and 50 bound tokens respectively.

APOE genotype (not counted, recorded for review). The placebo column (0, 6, 2, 9, 8, 0) sums to 25 and the NR column (0, 4, 0, 10, 9, 1) sums to 24. The printed percentages in both columns reproduce. The total column does not. Its epsilon3/epsilon3 cell is printed as 21 with 39 percent, but the arm cells give 9 plus 10, which is 19, and 19 of 49 is 38.8 percent. Its epsilon3/epsilon4 cell is printed as 18 with 35 percent, but the arm cells give 8 plus 9, which is 17, and 17 of 49 is 34.7 percent. The total column therefore sums to 52 against n = 49, and the implied counts are 19 and 17. The printed carrier total of 20 (41 percent) agrees with 17, because 2 plus 17 plus 1 equals 20. Because one column of this variable fails its own reconciliation, the APOE genotype rows are not counted as sealed checks.

APOE epsilon4 carrier row (untested). The printed carrier counts 10 (40 percent), 10 (42 percent) and 20 (41 percent) reproduce arithmetically: 10 of 25 is 40 percent, 10 of 24 is 41.7 percent, and 20 of 49 is 40.8 percent. The non-carrier counts are not printed, so the binary table cannot be bound.

Interaction p-values and effect sizes in Tables 2 to 5 (off-kernel, 39 rows). No test statistic or degrees of freedom is printed, so the kernel cannot recompute any p-value in these tables. Each row was therefore compared off-kernel between its printed p-value and its printed Cohen d, using d = 2 times the square root of (F divided by the error degrees of freedom), equivalently F = (d/2) squared times the error degrees of freedom, over error df of 20, 30 and 45. Thirty-five of 39 rows fall inside the range implied by their d values, allowing 0.05 for rounding and for the unknown degrees of freedom. The four rows outside that range are listed below.

Carotid compliance (Table 5) has d = 2.270 with p = 0.505. The implied p for d = 2.270 is about 0.0001 or lower at every degrees-of-freedom value tested, and the naive standardized difference from the printed means and SEMs is 0.10. A d of 0.227 gives implied p values of 0.62, 0.54 and 0.45 at df 20, 30 and 45, which contains the printed 0.505. This row is recorded as a probable single-cell decimal typo that the other cells contradict, not as a finding.

Ventral anterior cingulate (v. ACC, Table 4) has d = 0.579 with p = 0.836. The implied p is 0.21, 0.12 and 0.06 at df 20, 30 and 45. The printed p of 0.836 is the same value as the medial prefrontal row directly above it. Both implied and printed values are above 0.05, so the significance decision is unchanged. Recorded without a finding.

Medial prefrontal (Table 4) has d = 0.003 with p = 0.836. The implied p is about 0.99. Both values are non-significant. Recorded without a finding.

CVLT-III trials 1 to 5 (Table 3) has d = 0.209 with p = 0.426. The implied p is 0.49 to 0.65, and both values are non-significant. Recorded without a finding.

Table 1 total SD. The total SD of 8 for age lies inside the range implied by the arm means and SDs (6.9 to 8.0), but only at the upper end. This is feasible and is not recorded as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 1 counts to the sealed checks and the recorded discrepancies. The sealed checks use printed cell counts only. The main sensitivity question is the APOE total column. Under the kernel's rounding convention, a percentage is flagged when the derived and printed values differ by more than two half-units, which is more than 1 percentage point for integer printed percentages. The APOE total column differs from its printed percentage by 3.9 points for epsilon3/epsilon3 (42.9 against 39) and by 1.7 points for epsilon3/epsilon4 (36.7 against 35), so both would be flagged. Using the implied counts 19 and 17, both cells fall inside the rounding bound.

For the interaction rows, the value that would make the printed p-value consistent with the printed d is not unique. For the carotid compliance row, a d near 0.23 would reproduce p = 0.505. The printed mean changes give a naive d of 0.10, which supports a value near 0.2 rather than 2.27.

## Falsification Checks & Alternative Explanations

Each sealed contingency check carries the required falsification field methods_quote, which quotes the Table 1 footnote sentence "Race or ethnicity were reported by the participant". The footnote does not state how missing values were handled, so an alternative explanation for any future mismatch would be a denominator other than the arm n.

Alternative explanations for the APOE total-column mismatch were considered. One explanation is that the total column is correct and one or both arm columns are wrong. That explanation is rejected because the arm columns reproduce their own percentages and the carrier total of 20 agrees with the implied count 17. A second explanation is that some genotype counts were excluded from the total but not from the arms. The paper does not state such an exclusion, and the implied counts sum exactly to 49. A third explanation is a transcription error in the JATS table, which cannot be resolved from the cache.

Alternative explanations for the Table 4 repeated p-value (0.836) include a copy error and a different test for the two rows. The paper does not say which, so both are listed.

The text gives pTau-217 SD 0.066, which equals the placebo cell of Table 1 (0.38 ± 0.066), not the total cell (0.35 ± 0.040). The most likely explanation is that the text reports the placebo dispersion. This is recorded without a finding.

The Table 1 footnote says "Data are mean ± SEM". The age values are consistent with SD. If they were SEMs with n = 25, the implied SD would be about 35 years, which is not plausible for participants aged 65 and over. The footnote and the values therefore disagree, and the footnote is the likelier error. This is recorded without a finding.

Registry comparison. The registry lists enrollment as 64 (actual). The paper reports 64 screened and 52 randomized, so the registry figure matches screening rather than randomization. The registry also lists a secondary outcome of cerebrovascular reactivity, which the paper describes as not measurable in most participants. The paper's Methods list carotid compliance as pre-specified, but the registry's secondary outcomes do not include it. These differences are recorded for review only.

Internal arithmetic that is consistent. Table 1 gives 31 women and 18 men at n = 49. This is consistent with the randomized split of 33 women and 19 men if the three withdrawn participants were two women and one man, but the paper does not state the sex of the withdrawals. The NR arm's NAD+ ratio of 48.52 over 23.36 is 2.08, consistent with the Results' twofold claim. The participant counts of 42 completers (20 and 22) match the table sample sizes for Tables 3 and 5.

## Limitations & Scope of Verdict

The verdict covers three sealed contingency checks on Table 1 baseline sex, ethnicity and race counts, all of which reproduce their printed totals and percentages. It does not cover the interaction p-values, the effect sizes, the mixed-model estimates, or the Supporting Information. The interaction p-values have no printed test statistics, so they can be compared with the printed d only off-kernel and within a range that depends on degrees of freedom the paper does not print.

The verdict is REPRODUCED_CLEAN on the sealed checks alone. It does not clear the APOE genotype total column, which fails its own reconciliation and is recorded above without a finding. It does not clear the carotid compliance d value, which is probably a typographical error and would change a significance decision if read literally. The orchestrator should weigh these recorded discrepancies alongside the verdict.

The audit uses only the printed values and cannot assess the primary outcome analysis. The findings do not address the clinical interpretation of the trial or the choice of NR dose.
