# Audit Report: Perceived barriers to the uptake of health services among first-year university students in Johannesburg, South Africa

- Work ID: `educ-pmc7822246`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0245427`
- PMCID: `PMC7822246`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a cross-sectional study of first-year students at three universities in Johannesburg, South Africa, published in PLoS ONE. The canonical source is the NCBI PMC JATS XML record for PMC7822246, retrieved through the E-utilities efetch endpoint (SHA-256 `b2ea3338b385e59725aea75202b8a376e705031ed7b9132bb986e07fc63c906f`, as recorded in the snapshot). The questionnaire was self-administered on paper, and students were recruited through a convenience sample on campus. The Methods state that 811 students were enrolled and that 792 were analysed after exclusions of 5 records, 11 duplicates, and 3 records with incomplete consent. Table 1 reports 434 female and 352 male students. The Table 1 footnote states that 6 students had missing or other gender, which accounts for the difference between 786 gender-coded students and the 792 analysed. Tables 1 and 2 are the only tabulated sources used here. The three figures and the supplementary file were not read.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims against their own counts. Quotes were extracted with `desk.py quote` from the JATS XML, so spacing inside the table strings follows the flattened XML.

1. Table 1, HIV testing by gender: "Ever had an HIV test Yes 416 (52.5%) 230 (53.0%) 184 (52.3%)" and "Never tested 242 (30.6%) 136 (31.3%) 103 (29.3%)". The Refused row for each gender is also printed.
2. Table 1, facility visits in the last six months: "Visited health facility in the last 6 months Yes 400 (50.5%) 249 (57.4%) 150 (42.6%) No 392 (49.5%) 185 (42.6%) 202 (57.4%)".
3. Table 2, attitudes of health workers as a barrier: "Attitudes of health workers 88 (25.0%) 175 (40.3%) <0.001 1.61 (1.25-2.08)". The Table 2 header reads "Male (n = 352) Female (n = 434)".
4. Methods, test used for the gender comparisons: "compare these using the Chi-square test for proportions".
5. Results text: "Compared to males (n = 352), females were more likely to view attitudes of health workers (40.3% vs. 25.0%; RR 1.61 95% CI 1.25-2.08)".

## Deterministic Forensic Verification

Three contingency checks were run with the repository kernel (`verify_contingency`). Each check compares printed counts, row totals, and printed percentages with values derived from the counts. Check chk-3 also compares a printed p-value.

- chk-1 (2 x 3 table, female and male by Yes, Never tested, Refused, from Table 1): derived row totals 434 and 352 match the sums of the printed counts. Five printed percentages reproduce at one decimal place: 230/434 = 53.0%, 136/434 = 31.3%, 68/434 = 15.7%, 184/352 = 52.3%, and 103/352 = 29.3%. The derived values are 52.995, 31.336, 15.668, 52.273, and 29.261 percent.
- chk-2 (2 x 2 table, female and male by visited or not, from Table 1): row totals 434 and 352 match. All four printed percentages reproduce: 249/434 = 57.4%, 185/434 = 42.6%, 150/352 = 42.6%, and 202/352 = 57.4%. The derived values are 57.373, 42.627, 42.614, and 57.386 percent.
- chk-3 (2 x 2 table, male and female by attitudes of health workers reported as a barrier, from Table 2): 88/352 = 25.0% and 175/434 = 40.3% reproduce (derived 25.000 and 40.323). The printed p-value "<0.001" is consistent with every recomputed variant: uncorrected chi-square p = 5.98 x 10^-6, Yates-corrected p = 8.54 x 10^-6, and Fisher exact p = 6.86 x 10^-6.

Values classed by origin. Printed: all counts, percentages, p-values, RRs, and CIs quoted above. Derived: row totals (sums of printed counts), recomputed percentages, chi-square and Fisher p-values, and Wald log-scale intervals. Read off a figure image: none.

Discrepancies noticed but not counted:

- Table 2 confidence intervals are wider than the Wald log-scale intervals for the same 2 x 2 counts. For attitudes, the Wald interval is 1.30 to 2.00 against the printed 1.25 to 2.08. For cost of care, it is 0.78 to 1.36 against the printed 0.75 to 1.41. The printed intervals are symmetric on the log scale about the point estimates, so no arithmetic impossibility arises. The derived log-scale standard errors are about 1.19 times (attitudes) and 1.13 times (cost of care) the Wald values. The Methods name a log-binomial model but not a variance estimator. For a saturated model with one binary exposure, the sandwich and model-based variances both reduce to the Wald form, so I could not reproduce the printed width with the variance choices I computed. This is recorded as an unexplained width difference, not a finding.
- The text RR of 0.74 (95% CI 0.64-0.86) for males versus females on facility visits does reproduce under the Wald formula (0.743, 0.642 to 0.859). Table 2 intervals do not, so the paper's two reported interval conventions differ.
- Table 2 p-values differ from all three recomputed variants for several rows. Cost of care: printed 0.847 against 0.830 (uncorrected), 0.900 (Yates), and 0.859 (Fisher). Inability to leave studies: printed 0.017 against 0.0084, 0.011, and 0.0103. Every such row keeps its significance decision at alpha 0.05 under all variants, so none is counted.
- Table 1, health insurance block: the header reads Female then Male, but the second column (labelled Female) sums to 352 (109 + 213 + 0 + 30) and its percentages use 352 as the denominator (for example 109 (31.0%) and 213 (60.5%)). The third column (labelled Male) sums to 434. The columns therefore appear reversed relative to the header in this block, while the age, ethnicity, and HIV-status blocks follow the header. This is a labelling discrepancy in one block and is not counted.
- Table 1, male refused cell: 65/352 derives to 18.47% and is printed as 18.4%, a difference of 0.07 point. It is inside the 0.2-point tolerance in the brief, so it is not counted. For that reason the cell was left out of chk-1, since the kernel applies exact rounding without tolerance.
- Table 1, female students in the "Preference for" block, 192/434 derives to 44.24% and is printed as 44.3%, a difference of 0.06 point. Not counted for the same reason.
- The Table 2 attitudes p-value is printed as "<0.001" in the table and as "p = 0.001" in the abstract. Both statements mark the difference as significant, so this is not counted.
- The precheck returned no cloned-tuple leads, and I found no whole-row duplication in Table 1 or Table 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a recount of the printed counts. The kernel flags a printed percentage when exact rounding of the derived value does not reproduce it. For a printed p-value it checks each recomputed variant against the printed operator and rounding, and it records a decision flip only when the significance decision changes. Used on the three checks, no percentage is flagged, and the printed p-value of chk-3 is consistent with all three variants.

Sensitivity thresholds: under the brief's rule, a one-decimal percentage flags only when the derived and printed values differ by more than 2 x 0.05 = 0.10 point. The male refused cell differs by 0.07 point and would not flag under that rule. The kernel applies exact rounding with no tolerance and would flag it, so the cell is excluded from chk-1 and recorded above as an uncounted discrepancy. For three-decimal p-values the threshold is 2 x 0.0005 = 0.001. The printed p = 0.017 for inability to leave studies differs from the recomputed variants by 0.006 to 0.009, which exceeds that threshold, but no variant changes the significance decision at alpha 0.05, so it is not counted.

Counterfactual for the Table 2 interval width: a log-scale standard error of about 0.130 for attitudes (derived from the printed interval as (ln 2.08 - ln 1.25) / 3.92) would reproduce the printed interval, against the Wald value of 0.109 from the printed counts. This is a derived figure, not a verified check.

## Falsification Checks & Alternative Explanations

The methods_quote field for each check is the Methods sentence naming the Chi-square test for proportions. The statement does not specify a continuity correction, an exact test, or a variance estimator, so each recomputed variant is treated as a possible match.

The gender-stratified columns sum to 786 rather than 792. The six students with missing gender explain the difference, and the Table 1 footnote states this. This is why chk-2 does not enter the printed All-column totals (400 yes, 392 no), which include the six students, while the female and male cells sum to 399 and 387.

Alternative explanations for the Table 2 interval width include a robust or cluster-based variance, a model with covariates, or a different denominator. None is stated in the paper, and none was verifiable from the tables. The printed intervals are log-symmetric and contain the point estimates, so no arithmetic impossibility is recorded.

Alternative explanations for the Table 2 p-values include a different test, a continuity correction, or a rounding choice. None of the three recomputed variants matches every printed p-value, but none of the mismatches changes a significance decision.

The labelling of the health insurance block may reflect a header typo or a column-order error. The counts in the block sum to 352 in the column labelled Female, which the printed percentages also indicate, so the mismatch is confined to the labels and does not affect the chk-1 or chk-2 counts.

## Limitations & Scope of Verdict

The verdict covers three contingency checks drawn from Tables 1 and 2: the gender-by-HIV-test table, the gender-by-facility-visit table, and the attitudes barrier in Table 2. It does not confirm the Table 2 confidence intervals, most Table 2 p-values, or the statistics reported only in text, including the institution-type comparison (p = 0.061) and the HIV-testing RR by institution type (RR 1.40), because no table holds their inputs. The HIV-test-recency RR of 0.91 was not checked because one of its cells is zero, which breaks the Wald form. The supplementary file listed by the precheck was not inspected, and the three figures were not read. Raw survey data are not available for this audit. The verdict is limited to the arithmetic of the printed tables and makes no statement about the sampling or the study design.
