# Audit Report: Predictors of person-centered maternity care: the role of socioeconomic status, empowerment, and facility type.

- Work ID: `appl-pmc5948900`
- Track: `applied-econ`
- DOI: `10.1186/s12913-018-3183-x`
- PMCID: `PMC5948900`
- Journal: BMC health services research

## Target Work & Canonical Source Anchors

The audited article is a cross-sectional survey analysis from western Kenya. It uses women aged 15 to 49 years who delivered in the nine weeks before a 2016 survey. The article reports 894 women who delivered in a health facility, and an analytic sample of N = 877 after 17 observations were excluded for missing key variables. The outcome is a summative person-centered maternity care (PCMC) score built from 30 items, with a possible range of 0 to 90. The analysis uses a descriptive and bivariate table (Table 1), nested ordinary least squares models (Table 2), and interaction models (Table 3).

The canonical source is the PMC JATS full-text record for PMC5948900, retrieved 2027-01-02 and identified by the SHA-256 digest in the source snapshot. All numbers below come from that record. Figures 1 and 2 were not used as numeric sources. Additional files 1 and 2 were not retrieved, so the item-level distributions and the empowerment question wording could not be checked.

## Audited Claims & Verbatim Quotes

The mediation paragraph states: "This decreases by about one point when employment is added to the model, suggesting about 25% [(3.99–2.99)/3.99*100] of the difference in PCMC between the richest and poorest women is accounted by their employment status." Table 2, full model column, prints the same wealth contrast as "Richer/richest 3.99*** [1.88 6.11] 2.04 [-0.085 4.17] 2.90** [0.76 5.05]", so the PM1 value of 3.99 is printed and the full-model value is 2.90.

The Bivariate paragraph states: "Mean PCMC score for unemployed women is 57 compared to 63 for those employed". Table 1 prints 57.4 and 63.7 for these groups.

The Methods and Limitations state the analytic base. The Methods say the analysed women "had complete information on all the relevant variables for this analysis ( N = 877)". The Limitations say "We excluded 17 observations (1.9%) missing on one or more key variables."

Table 1 prints the following blocks. Partner's education: "No school/Primary 308 35.9", "Post-primary/Vocational/Secondary 225 26.2", "College or above 139 16.2", "No partner 187 21.8". Partner's occupation: "Agricultural labor 173 19.7" through "No partner 187 21.3", with "Unemployed/homemaker 20 2.3" and "Other 3 0.3". Trimester of first ANC: "First trimester 261 29.8", "Second trimester 536 61.3", "Third trimester 72 8.2", "No ANC 6 0.7". Number of ANC visits: "Less than 4 281 32.2", "4 or 5 485 55.6", "6 plus 100 11.5", with "No ANC 6 0.7".

A further passage, which the audit did not seal, reads: "the reverse, about 21% of the effect of working is accounted for by wealth [(5.31–4.69)/5.31*100]". Its bracketed formula is quoted here as printed.

## Deterministic Forensic Verification

Six checks are sealed as discrepancies. The first is a claim-consistency check on the full-model wealth coefficient. The text gives 2.99, and Table 2 prints 2.90 for the same contrast. Both values are printed, the gap is 0.09 points, and the two-half-unit tolerance at two decimals is 0.01. The mismatch is not explained by rounding: 2.90 lies in [2.895, 2.905] and 2.99 lies in [2.985, 2.995].

The second is a claim-consistency check on the mean score of employed women. The text gives 63 and Table 1 prints 63.7, which rounds to 64. The gap of 0.7 exceeds the 0.55 sum of half-units.

The other four checks are contingency count-sum checks on Table 1. The printed counts in each block were added and compared with the analytic N of 877 stated in the same table and in the Methods. Partner's education sums to 859 (18 short). Partner's occupation sums to 876 (1 short). Trimester of first ANC sums to 875 (2 short). Number of ANC visits sums to 872 (5 short). In each block the printed percentages reproduce on the block's own sum to the printed decimal and do not reproduce on 877 (derived values are given in the counterfactual section). The Methods state complete information, so the shortfalls are not treated as stated missing data.

Across Table 1 the audit ran 99 category rows for percentages and found 99 that agree with either the printed N or their own block sum. It ran 69 non-reference coefficient rows against the difference of printed group means, using a tolerance of 0.15 points, and all 69 agree. It ran a weighted-mean check for all 30 blocks against the printed overall mean of 59.0; the 26 complete blocks give weighted means between 58.91 and 58.99, within the 0.10 allowance for two half-units of the printed one-decimal means. The four incomplete blocks are reported above. Rows at the edge of the tolerance include Employed (6.4 printed against a mean difference of 6.3) and Number of births, 2.0 (1.6 against 1.5). The lowest weighted mean, 58.913 for health insurance, lies 0.087 from the printed 59.0 and is inside the allowance.

Table 2 and Table 3 were checked by hand rather than sealed. For every printed coefficient the CI midpoint matches the coefficient within rounding, and the stars agree with the t statistic implied by the CI width (SE = (upper minus lower) divided by 3.92). No kernel mode was used for these rows because the regression microdata are not available. The mediated-share arithmetic was checked as follows: (3.99-2.99)/3.99 x 100 = 25.1 percent (derived), which matches the printed 25 percent, and (5.19-4.69)/5.19 x 100 = 9.6 percent (derived), which matches the printed about 10 percent. The bracketed formula for the reverse mediation gives (5.31-4.69)/5.31 x 100 = 11.7 percent (derived), not 21 percent. The value 5.31 appears only inside this formula, not in any table, and no kernel mode evaluates a two-step text formula, so this passage is unsealed and is reported here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the full-model coefficient is 2.90, the mediated share is (3.99-2.90)/3.99 x 100 = 27.3 percent (derived). Allowing for the rounding of both printed values, the share lies between 27.1 and 27.5 percent (derived). With the text's 2.99, the share is 25.1 percent (derived), between 24.8 and 25.3 percent (derived). The printed 25 percent is therefore the value that follows from the text figure, and the table figure gives about 27 percent. The direction of the mediation and the significance marker on the full-model wealth coefficient (**, printed) are unchanged.

For the four count sums, the value that would close each gap is not identifiable from the printed values. Partner's education would need 18 more women spread across its categories. Partner's occupation would close with one more count in a single cell, for example Unemployed/homemaker 20 read as 21 (a one-digit change), but the table does not show which cell is affected. Trimester of first ANC would need two more counts, and number of ANC visits would need five. These alternative values were not taken from any other source and are stated only to show the size of each shortfall.

## Falsification Checks & Alternative Explanations

For the mediation mismatch, the alternatives were examined. A different specification could produce 2.99, but no printed column in Table 2 or Table 3 gives 2.99 for this contrast. The PM column that omits facility and provider characteristics gives 2.04, and the full model gives 2.90. The text's own description of the full model matches the full-model column, so the text refers to the printed full model. The supplementary models were not retrieved, so a supplementary table that prints 2.99 could not be ruled out, and this is the only alternative left open.

For the employed mean, truncating 63.7 would give 63, but the paper states no truncation rule, and the finding does not change the direction of the comparison.

For the four count sums, the alternatives were examined. A missing-data category could explain a shortfall only if the table or text printed a missing count. Neither does, and the Methods state complete information for the analytic sample. A different denominator was tested: the printed percentages reproduce on each block's own sum, which shows the table's internal denominator, but it does not explain the printed N of 877 in the same table. The "No partner" row is a printed category and is already counted in the sums. The shortfalls therefore remain unexplained by the paper.

The table header names a model PM3, while the text calls the same column PM2. This naming difference does not change any printed number and was not sealed. The reverse-mediation formula with 5.31 was also tested under the alternative that 5.31 is a rounded printed value; no printed value rounds to 5.31 in Table 2, so the formula result stays at 11.7 percent (derived).

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached full-text record. It does not include the regression microdata, the supplementary files, or any re-estimation of the models. The Table 2 and Table 3 coefficients were checked only for internal consistency of CIs and stars. The Table 1 checks test arithmetic on printed counts and percentages and do not show which count is wrong. The sealed findings depend on the paper's own statement of complete data for the analytic sample of 877; if that statement does not apply to the descriptive variables, the four count-sum checks would need to be reconsidered. None of the sealed values enters the regression models in Tables 2 and 3, and the paper's main directional findings are not affected by them.
