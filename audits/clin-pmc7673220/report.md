# Audit Report: Greater dapivirine release from the dapivirine vaginal ring is correlated with lower risk of HIV-1 acquisition: a secondary analysis from a randomized, placebo-controlled trial.

- Work ID: `clin-pmc7673220`
- Track: `clinical-trials`
- DOI: `10.1002/jia2.25634`
- PMCID: `PMC7673220`
- Journal: Journal of the International AIDS Society

## Target Work & Canonical Source Anchors

- `pmc_pmc7673220` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7673220&retmode=xml` (SHA-256: `ae5479583cea6a870c03bb5030e991e289affdb0af8c7fb2f3864039a22b0871`)
- `ctgov_nct03234400` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03234400` (SHA-256: `7008b3782d8c19a61aeae487ffae3392eb5366c1c622af256ae2a8f0c89f519d`)

The paper is a secondary analysis of the MTN-020/ASPIRE placebo-controlled trial of the dapivirine vaginal ring, with 2,629 randomized women and 2,491 contributing to the analysis after exclusion of women who acquired HIV-1 or exited before the first returned-ring collection. Returned-ring residual drug was converted to a monthly release rate and grouped as no or low use (0.9 mg per month or less), intermediate use (0.9 to 4 mg per month) and target use (above 4 mg per month). The primary analysis used time-varying Cox models with the placebo arm as the comparator. The registry record fetched for the trial named in the work metadata, NCT03234400, is cited in the discussion as a ring with a higher dapivirine load that is under development; it was not used as a registered-outcome source for this analysis. The supplement (Table S1) was not downloaded. Figure 1 is a distribution plot and was not used for any check.

## Audited Claims & Verbatim Quotes

The primary claim is that residual dapivirine above 0.9 mg released per month was associated with a 48% reduction in HIV-1 acquisition risk (95% CI 21 to 66; p = 0.002), and that exploratory analyses estimated 75% to 91% reduction with more than 4 mg released. Table 1 gives baseline characteristics by ring-use category (placebo N 1240; ring use always 0.9 mg or less N 50; at least one ring above 0.9 but none above 4 N 281; at least one ring above 4 N 920). Table 2 gives incidence, events over person-years, and relative risk reductions with intervals and p-values for each arm and analysis window.

The table caption states "N (%) reported unless otherwise noted", which is the basis for the percentage checks. The HIV status block of Table 1 reads "HIV negative 683 (55.1) 31 (62.0) 169 (60.1) 473 (51.4)" and "HIV positive 12 (0.1) 1 (2.0) 5 (1.8) 16 (1.7)". The partner-knows row reads "Partner knows about ring use 802 (64.7) 29 (58.0) 185 (65.8) 58 (63.9) 0.866". The text describes age, unprotected sex, injectable contraception and oral contraception as "significantly associated with ring use measures"; the printed p-values for mean age (0.051) and age group (0.172) do not reach 0.05, and this statement is reported below without a kernel check.

## Deterministic Forensic Verification

Five contingency checks were run on Table 1, covering 21 categorical rows and 84 printed percentage cells. Three checks passed. Two checks failed, each on one cell. Counts were tested for column totals where the rows form a partition (age group rows and the HIV status rows), and every printed percentage was recomputed as count divided by column N and rounded half-up to one decimal.

- chk-1 (age-group block, partition of each column N): counts sum to 1240, 50, 281 and 920; 12 of 12 percentages reproduce.
- chk-2 (HIV status rows Missing, HIV negative and Participant does not know): 12 of 12 percentages reproduce. The HIV positive row was separated because it fails.
- chk-3 (thirteen further categorical rows, Neisseria gonorrhoeae through NET-EN): 52 of 52 percentages reproduce.
- chk-4 (HIV positive row): 3 of 4 cells reproduce (2.0, 1.8 and 1.7). The placebo cell prints 0.1 percent, but 12 of 1,240 is 0.97 percent, which prints as 1.0. Discrepancy.
- chk-5 (partner-knows row): 3 of 4 cells reproduce (64.7, 58.0 and 65.8). The ring-group cell above 4 mg per month prints 63.9 percent against 58 of 920, which is 6.3 percent. The printed percentage implies a count of 588 (63.9 percent of 920 is 587.9, and the one-decimal rounding range of 587.4 to 588.3 contains only 588). Discrepancy.

Checks that passed and failed are recorded in proof.json. In total 82 of 84 printed percentage cells reproduce. The count-only sums were also tested: the HIV status block sums to 1240, 50, 281 and 920 in each column, and the age block sums to the same totals.

Table 2 was checked by recomputing every printed incidence rate as events divided by person-years (20 rates, all matching to one decimal) and by recomputing a Wald test on the log hazard-ratio scale from each printed relative risk reduction and its interval. The hazard ratio is one minus the printed reduction, and the standard error is taken from the printed interval. For 42 of 48 printed p-values, the Wald p reproduces at the printed decimals once each printed value is allowed its half-unit of rounding. Six p-values do not reproduce under that test, and they were not sealed because the paper does not name the test used for its p-values. The six rows are listed below with the range of Wald p-values obtained by allowing half a unit of the one-decimal printed values:

- Month 12 baseline, under 25, 0.9 to 4 mg per month: printed p = 0.44; Wald range 0.171 to 0.174.
- Month 12 baseline, under 25, target use (above 4 mg per month): printed p = 0.17; Wald range 0.226 to 0.229.
- Under 25, two-month window, non-adherent: printed p = 0.608; Wald range 0.616 to 0.618.
- Month 12 baseline, under 25, two-month window, any adherence: printed p = 0.074; Wald range 0.070 to 0.071.
- Month 12 baseline, under 25, two-month window, target use: printed p = 0.111; Wald range 0.112 to 0.117.
- Month 12 baseline, under 25, three-month window, any adherence: printed p = 0.076; Wald range 0.071 to 0.073.

The kernel for ratios and their intervals compares only the significance decision with the interval, and none of the six gaps changes that decision, so it does not fail on them. Three of the six rows also have a printed reduction slightly off the midpoint of its own interval on the log scale: −20.9% against an implied −23.3%, 55.4% against 54.9%, and 55.2% against 54.7%. These gaps are within that kernel's allowance of 3% of the ratio.

The rows in Table 2 with a printed p-value near a threshold were also listed: the all-available 0.9 to 4 mg window at two months (printed p = 0.052; Wald 0.051 to 0.053) and the under-25 target window at two months (printed p = 0.056; Wald 0.055 to 0.057) both reproduce at their printed values. The Month 12 baseline, under 25, target-use row, which the text gives as "60% (95% CI: −78, 91; p = 0.17)", and the Month 12 baseline, under 25, 0.9 to 4 mg row, are the two rows whose p-value differences are largest.

Event-count sums in Table 2 reproduce: the any-adherence events equal the sum of the 0.9 to 4 and target-use events in each block (for example 21 + 11 = 32 in the all-available block; 5 + 2 = 7 in the Month 12 baseline, under 25 block), and person-years in the any-adherence group differ from the sum of the two subgroups by at most one unit (1,412 against 1,413 in the all-available block; 292 against 291 in the Month 12 baseline, under 25 block), within the rounding of whole-number person-years.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the HIV-positive placebo cell, the printed value is 0.1 and the recomputed value is 12 divided by 1,240, which is 0.97 percent. Excluding the six placebo participants with missing partner status gives a denominator of 1,234 and 0.97 percent, which still prints as 1.0. No denominator of at most 1,240 produces 0.1 percent for a count of 12; a value near 0.1 percent would require a denominator between about 8,000 and 24,000. The printed count 12 is consistent with the block total of 1,240, so the percentage is the value that does not match. A count of 1 would print as 0.1 (1 of 1,240 is 0.08 percent), but the printed count of 12 and the block total of 1,240 are mutually consistent, so the count does not appear to be the value at fault. The most direct reading is that 0.1 was printed in place of 1.0.

For the partner-knows cell, 58 of 920 is 6.3 percent. The printed 63.9 percent is reproduced exactly by a count of 588 of 920 (587.9 before rounding). Dropping one digit from 588 gives 58, the printed count. The printed percentage is inconsistent with the printed count under every denominator printed in the table (1,240, 50, 281 and 920): 58 divided by those totals gives 4.7, 116.0, 20.6 and 6.3 percent. No row total for partner knowledge is printed, so the cell cannot be tested against a sum. Neither discrepancy enters the hazard ratios, which are computed from person-time and event counts in Table 2 and not from the Table 1 percentages. The reported 48% reduction, and its interval of 21 to 66, were not recomputed because the hazard ratios and the covariate-adjusted model are not printed.

Sensitivity of the Table 2 p-values was examined by propagating the printed rounding of the relative risk reductions and the interval limits. For the six rows listed above, the rounding bounds do not close the gap to the printed p-value, so the gap is not a rounding effect. The Month 12 baseline analyses have small numbers of events, and several intervals reach close to 100 percent reduction, so their Wald p-values are sensitive to the printed interval limits, but the rounding bounds used were the printed one-tenth values.

## Falsification Checks & Alternative Explanations

For the two discrepancies, the alternatives considered were: a different denominator (the block totals, the non-missing counts, and the other column totals were tested, and none reproduces the printed value); a different table row for the printed value (the adjacent rows and cells were compared, and the printed percentage matched only the count 588); and a typographical error in the percentage (the discrepancy is a single cell in each case, and it is reported as a single-cell discrepancy). The paper does not state a denominator rule for this table other than "N (%) reported unless otherwise noted", which is the basis for the column totals used here.

For the six Table 2 p-values, the alternatives considered were the test named in the paper (Cox proportional hazards, with time-varying ring use and a site-adjusted model), a different standard-error construction, and a different correction for multiple comparisons. The paper does not name the test used for each p-value and does not state whether a multiplicity correction was applied to the subgroup and window analyses. Because the paper does not state the test, these six p-values are reported here as inconclusive and were not sealed. The remaining 42 p-values, including all analyses in the all-available block and most of the under-25 and Month 12 blocks, reproduce under the same Wald reading, which suggests that the paper's p-values follow that reading in general.

The text describes age and two contraceptive categories as "significantly associated with ring use measures". The printed p-values in Table 1 for mean age (0.051) and age group (0.172) are above 0.05. These p-values are described in the table as comparisons adjusted by site, and the adjusted model is not printed, so the p-values could not be recomputed. The wording is reported without a kernel check.

The Methods print the parent trial's registration as "NCT016170096", which has nine digits; ClinicalTrials.gov identifiers have eight. No kernel tests identifier format, so this is unsealed.

The discussion states that the analyses indicate "greater than 50%" protection at the primary estimate, while the primary estimate in Table 2 is 48% with an interval of 21 to 66. This is a difference in wording and is reported without a kernel check.

## Limitations & Scope of Verdict

This audit covers the baseline Table 1, the Table 2 incidence and relative risk reduction values, and the printed text figures that restate them. The supplement (Table S1) was not downloaded, and the figure distribution plot was not used. No individual-level data are available, so the hazard ratios, the adjusted models, the person-time allocation and the means and standard deviations of continuous variables could not be recomputed. Rate intervals in Table 2 were not tested because no kernel mode checks a single-rate interval.

The verdict is limited to the two printed values in Table 1 that do not match their own counts or percentages. Both are descriptive baseline values, and neither changes a reported hazard ratio or the abstract figures. The six Table 2 p-values were not sealed because the test used by the paper is not stated; the verdict does not address them. The verdict also does not assess the trial design, the choice of exposure cut points, the handling of missing returned rings, or the exploratory analyses' assumed windows of infection timing, which the paper describes as limitations.

Checks run: five contingency checks in total, three passing and two sealed as discrepancies. Recomputed rows: 21 categorical rows and 84 percentage cells, of which 82 reproduced. Table 2: 20 incidence rates recomputed, all matching; 48 p-values compared with a Wald reading, 42 reproduce and six differ and are not sealed.
