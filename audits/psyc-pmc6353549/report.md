# Audit Report: The impact of the Family Medicine Model on patient satisfaction in Turkey: Panel analysis with province fixed effects.

- Work ID: `psyc-pmc6353549`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0210563`
- PMCID: `PMC6353549`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6353549` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6353549&retmode=xml` (SHA-256: `b6a05fb6332750811165672190edc59b97a6644db5169c9ac820c12dce21516b`)

The article reports a province fixed-effects panel analysis of 69,028 primary health care patients observed in 2010, 2011 and 2012 across Turkish provinces. It estimates the association of the Family Medicine Model with two principal components of patient satisfaction: provider behaviour and organization of care. The audit uses the JATS XML of the article as the only source. The printed observation count of 69,028 in Table 2 matches the figure in the Abstract. Supplementary files were not downloaded and were not audited.

## Audited Claims & Verbatim Quotes

The audited numbers are in two tables. Table 1 reports counts and column percentages for the 2010 control provinces, the 2010 intervention provinces, and all provinces in 2010, 2011 and 2012. The 2010 control column is the group that had fully implemented the model in 2010; its printed total of 8,886 appears in the family medicine row. The verbatim passages used as sources include the sex rows ("Male 4,498 50.6 4,944 48.7 ... Female 4,388 49.48 5,210 51.1"), the residence rows ("Urban 6,251 69.9 6,135 60.4 12,350 64.9 ... Rural 2,671 30.1 4,019 39.6 6,690"), and the family medicine row ("Yes 8,886 46.7 22,286 100 27,779 100").

Table 2 reports regression coefficients with 95% confidence intervals. The intervention row includes "1.90 * (1.37–2.37) 1.10 * (0.45–1.75) 1.18 * (0.83–0.52) 0·84 * (0.41–1.27)". En dashes in the source are shown as hyphens in the desk quote output and are restored here. The column headings repeat "Clinical Behaviour" and "Organization of Care" under two principal-component headings, and the cell layout does not state which pair of columns is which specification. The mapping used in this audit is inferred from the Abstract and from the pattern of the year rows (the first column of each pair has no year coefficients), and that inference is stated in the limitations.

The Abstract states that the first principal component captured "satisfaction with provider behavior" and the second "satisfaction with the organization of care", and reports "p-values<0.05" for the effect on both dimensions. The significance statement was read against the stars and intervals in Table 2 and is not a kernel check.

## Deterministic Forensic Verification

The audit ran 14 kernel checks. Nine are substantive reconciliations of Table 1 counts against printed percentages and column totals, and all nine reproduce. Five checks fail: four in Table 1 and one in Table 2. Every check uses only printed counts, totals and percentages. Derived values are marked as derived below, printed values are the values in the source, and no value was read from a figure image.

Substantive checks that reproduce (sealed as REPRODUCED_CLEAN): 2011 sex (`chk-1`, 11,196 and 11,090 of 22,286, printed 50.2 and 49.8); 2012 sex (`chk-2`, 13,873 and 13,906 of 27,779, printed 49.9 and 50.1); 2011 education (`chk-3`, four rows of 22,286); 2012 education (`chk-4`, four rows of 27,779); 2011 residence (`chk-5`); 2012 residence (`chk-6`); 2010 control education (`chk-7`, four rows summing to 8,886, printed 8.0, 49.4, 27.5 and 15.1); 2010 control male (`chk-8`, 50.6); and 2010 control rural (`chk-9`, 30.1). Derived values: 4,498 / 8,886 = 50.62 per cent; 2,671 / 8,886 = 30.06 per cent; 713 + 4,389 + 2,445 + 1,339 = 8,886.

Findings sealed as FINDING_CONFIRMED (provisional, tier 2 or 3):

1. `chk-10`, 2010 control urban row total (tier 2, table arithmetic). The printed control urban and rural counts are 6,251 and 2,671. Their sum is 8,922, which differs from the printed control total of 8,886 (which is also the sum of the printed sex rows, 4,498 + 4,388). The printed 2010 urban row total is 12,350; the printed intervention urban count is 6,135, and 6,251 + 6,135 = 12,386. The row total is therefore 36 higher than the printed value. The transposition explanation is stated, not proven: if the control urban count were 6,215, the control column would sum to 8,886 (6,215 + 2,671), the urban row would sum to 12,350 (6,215 + 6,135), and the printed 69.9 per cent would reproduce (see `chk-11`).

2. `chk-11`, 2010 control urban percentage (tier 2). The printed count 6,251 over the printed control total 8,886 gives 70.35 per cent (derived, 70.3466), which rounds to 70.3, not the printed 69.9. The printed one-decimal interval for 69.9 is [69.85, 69.95). The counts that reproduce 69.9 with denominator 8,886 are the integers from 6,207 to 6,215. Of those, 6,215 is the only value that also makes the control column and the urban row sum to the printed totals. Using the alternative denominator 8,922 (the sum of the printed control urban and rural counts) gives 70.06 per cent, which rounds to 70.1, so the printed 69.9 does not reproduce under that denominator either.

3. `chk-12`, 2010 control female percentage (tier 3, minor). The printed count 4,388 over 8,886 gives 49.38 per cent (derived, 49.3810), which rounds to 49.38 at the printed two decimals. The printed value is 49.48. The printed two-decimal interval for 49.48 is [49.475, 49.485), so the difference of 0.10 percentage points is far outside half a unit. The column percentages 50.6 and 49.48 sum to 100.08, while the counts sum to 100 per cent. The denominators 8,868 and 8,869 both give 49.48 for the female count. Under 8,868 (a transposition of the last two digits of 8,886) the male percentage would be 50.72 per cent, which does not match the printed 50.6, so that alternative does not close the discrepancy. A female count of 4,397 would also give 49.48 over 8,886, but the control sex counts would then sum to 8,895, not 8,886.

4. `chk-13`, Table 2 intervention row, third estimate (tier 2, containment). The printed estimate is 1.18 and the printed 95% CI is (0.83, 0.52). The lower limit exceeds the upper limit, and the interval does not contain its own estimate. The kernel tested containment only, since no standard error or t value is printed. The upper limit is not printed correctly under symmetry about the estimate: 2 × 1.18 − 0.83 = 1.53 (derived). The printed 0.52 looks like a dropped digit from a value near 1.52 or 1.53, but this is an inference, not a printed value. The lower limit of 0.83 is above zero, so the significance decision for this coefficient is unchanged by the printed error.

5. `chk-14`, 2010 control residence column total (tier 2, table arithmetic). The printed urban and rural counts, 6,251 and 2,671, sum to 8,922 against the printed control total of 8,886, a gap of 36. This is the column side of the same urban cell as `chk-10`, and an urban count of 6,215 would close both.

Counts for the sibling variables of each table, which the rules require before a conservation check is counted: the sex split fails in the 2010 control column (`chk-12`) and in the 2010 intervention column (female 51.1 against a derived 51.31, not sealed, see below). The residence split fails in the 2010 control column (`chk-10`, `chk-11`, `chk-14`). The education split reproduces in every column that could be checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two tables and the five sealed failures. The sensitivity analysis is limited to the values the kernel could bind, and the cases it could not bind are listed below as unsealed.

Rows that cannot be bound by the gates: the 2010 intervention column (denominator 10,154) and the 2010 all-provinces column (denominator 19,040) are not printed as single tokens. The printed intervention total appears only as "10.154" in the family medicine row, which the binder reads as 10.154 and not 10,154. Two printed counts summed to 10,154 cannot be bound because the binder does not accept comma-grouped operands. These rows were recomputed by hand, using the derived denominators 10,154 (4,944 + 5,210) and 19,040 (8,886 + 10,154):

- 2010 intervention sex, male 48.7 (derived 48.69, reproduces) and female 51.1 (derived 51.31, does not reproduce; difference 0.21 percentage points, beyond half a unit of 0.05). The printed pair sums to 99.8.
- 2010 intervention residence: urban 60.4 (derived 60.42) and rural 39.6 (derived 39.58) reproduce.
- 2010 intervention education: 10.5 (derived 10.54), 46.8 (46.83), 29.1 (29.08) and 13.6 (13.55) reproduce.
- 2010 all provinces: male 49.6 (derived 49.59), female 50.4 (50.41), illiterate 9.4 (9.36), primary 48.0 (48.03), high school 28.4 (28.35), bachelor or postgraduate 14.3 (14.26), urban 64.9 (64.86) and rural 35.1 (35.14) reproduce against the printed urban total of 12,350. Under the printed control urban count of 6,251, the all-provinces urban total would be 12,386 and its percentage 65.05, which would round to 65.1, not the printed 64.9. This is consistent with the transposition explanation in finding 1.
- Family medicine row: 8,886 / 19,040 gives 46.67 per cent (printed 46.7) and 10,154 / 19,040 gives 53.33 per cent (printed 53.3).

Table 2 symmetry: a t-based or normal-based interval for a linear coefficient is symmetric about its point estimate. Hand computation of the midpoints of the printed intervals shows the following deviations larger than rounding (half a unit at the printed decimals on each limit): intervention, provider-behaviour component, first column (1.90 against midpoint 1.87); year 2011, second column (0.45 against 0.495); year 2012, second column (1.04 against 0.975); age, first column (printed interval 0.01 to 0.16, midpoint 0.085 against a printed estimate of 0.01); and high school education, second column (−0.16 against −0.145). These are not sealed, because the kernel tests interval containment only when no standard error or t value is printed, and symmetry is not a kernel mode.

Table 2 stars: four education coefficients carry the p<0.05 star although the printed interval includes zero: primary education 0.10 (−0.02–0.22), high school −0.15 (−0.30–0.01) and −0.16 (−0.30–0.01), and bachelor or postgraduate −0.18 (−0.36–0.01). For the last three, the dash is also the range separator, so a dropped minus sign before 0.01 cannot be excluded. No standard error or p value is printed, so these are not sealed.

Sample totals: the Table 1 yearly totals sum to 19,040 + 22,286 + 27,779 = 69,105, 77 more than the 69,028 observations in Table 2. The paper does not state that the two samples are the same, so this is not sealed.

## Falsification Checks & Alternative Explanations

For each finding, the kernel was rerun under the benign alternatives the paper does not rule out. The paper states that the classification of urban and rural residence was altered between 2010 and 2011/2012, and that four categories were used to classify residence in 2010. That footnote explains a difference between 2010 and the later years, not a difference within 2010 that is visible in the printed row and column totals. The footnote does not state missing or excluded individuals, so a fourth category excluded from the table is not treated as a benign explanation of the 36-person gap in `chk-10`.

For `chk-10`, the alternative explanation that the control urban row is correct and the printed control column total is wrong is ruled out by the printed family medicine row (8,886), which matches the sex and education sums. The alternative that the urban row total is wrong is consistent with the transposition explanation. For `chk-11`, the alternative denominator 8,922 and the alternative count of 6,215 were both computed; only 6,215 reproduces both the printed percentage and the printed totals. For `chk-12`, the alternative denominator 8,868 and the male-cell cross-check are reported above. For `chk-13`, the regression output is printed without standard errors or t values, so an alternative degrees-of-freedom or clustering assumption cannot change the containment result, which depends only on the printed interval and estimate. The paper's table notes state that standard errors are clustered at the province level; that note does not alter the printed interval.

Sibling and sensitivity checks: the 2011 and 2012 columns, which have printed denominators of 22,286 and 27,779, reproduce in every row. The 2010 control education split reproduces in every row. The 2010 control residence and sex splits contain the four Table 1 findings above and no others. Under the alternative denominators tested for the female percentage (8,868 and 8,869), the male percentage no longer reproduces at 8,868, and the printed count 6,251 reproduces 69.9 only over denominators from 8,937 to 8,949, none of which is a printed control total (8,886 or 8,922).

## Limitations & Scope of Verdict

The verdict covers the printed numbers in Table 1 and the intervention row of Table 2 only. The intervention-column and all-provinces 2010 rows of Table 1 could not be bound to the source by the gates, because their denominators are not printed as single tokens. Those rows are reported above from hand computation and are not sealed. The verdict does not evaluate the regression model, the principal-component construction, the choice of fixed effects, or the causal interpretation in the Discussion, and it does not evaluate the Abstract's wording beyond the sample size.

The column structure of Table 2 is inferred. Each principal-component heading spans two columns, and the column labels do not say which specification each column represents. The inference that the first column of each pair has no year coefficients is based on the pattern of dashes in the year rows.

Supplementary files were not downloaded and were not audited. The source text was taken from the cached JATS XML. Where the source prints a middle dot as a decimal separator (for example 0·84), the value was read as printed and the number was not bound to a kernel check in any row that needed one. Where the source prints a dash as a range separator, the en dash was retained in the quote.

Statements in this report about the printed values describe only the source text, the verbatim passages cited, and the deterministic outputs of the kernel and the hand computations listed above. The findings concern the arithmetic and internal consistency of the printed tables.
