# Audit Report: Boosting health provider performance with non-financial incentives: A cluster-randomized controlled trial in Tanzania.

- Work ID: `clin-pmc12425186`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0330989`
- PMCID: `PMC12425186`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2025 PLOS ONE cluster-randomized trial of drug shopkeepers in Tanzania. Shops were randomized at ward level in a parent study, and in this sub-study shops were cross-randomized to receive no customer feedback, private feedback (a report only to the shopkeeper), or public feedback (certificates displayed in the shop). Outcomes are monthly sales per shop to young women customers of all products, HIV self-test kits, and sexual and reproductive health products. The Results report 150 shops in 41 wards recruited, 144 enrolled and analysed, and 2,136 shop-month observations.

The canonical source for this audit is the PubMed Central JATS full-text record listed below, which contains three printed tables. The two ClinicalTrials.gov records (NCT05357144 and NCT05525533) were cached, but no registry comparison was run. The Results also cite supplementary tables (S5 through S10) that were not in the cached source, so the oral contraception and pregnancy test subgroup estimates in the text could not be checked. The publisher's Figure 4 is an image and no values were read from it.

- `pmc_pmc12425186` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12425186&retmode=xml` (SHA-256: `41a6d76940fc0294848684cca61a6f69a2c9cb5fd686612f0b8f8855a9d98b3b`)
- `ctgov_nct05357144` (`clinicaltrials_json`) and `ctgov_nct05525533` (`clinicaltrials_json`): cached ClinicalTrials.gov records, not compared in this audit.

## Audited Claims & Verbatim Quotes

The Abstract and Results make the headline claim. The Results text reads: "Public feedback increased sales by 113 products per shop per month (95% CI: 38, 189), a 58% increase relative to a mean of 194 products across the study population."

The Abstract adds the relative effects for sexual and reproductive health products: "shops receiving non-financial incentives publicly reported an increase in sales to young women customers (58%, 95% CI: 20%, 97%), most notably for sexual and reproductive health products (96%, 95% CI: 4%, 187%)".

The Abstract states the sample size: "Young women customers completed 9,108 anonymous surveys across 99 shops."

The Results describe the flow: "150 drug shops across 41 wards from the parent study were recruited (Fig 3). 144 (96%) were enrolled and included in the analysis: 3 shops did not consent, and 2 shops refused to use data collection systems required for the study."

The power calculation reads: "based on 36 biweekly periods at 120 shops over an 18-month study period."

The Table 3 cells read "113** [58%] (38, 189)" for public products, and "16* [96%] (0.64, 31)" for public sexual and reproductive health products, with the footnote "Coefficients and 95% confidence intervals in brackets. Effect sizes as a percentage of the outcome mean presented in square brackets."

## Deterministic Forensic Verification

Four checks were run through the forensic kernel. All four returned REPRODUCED_CLEAN.

1. `economics_forensics`, mode `cross_table_sample_conservation`: the three Table 1 ward counts sum to 41 (derived: 12 + 15 + 14), equal to the 41 wards named in the Results text (printed). Relative difference 0.0 (derived).
2. `regression_consistency`, Table 3 public products cell: printed coefficient 113, printed interval (38, 189). Midpoint 113.5 (derived), so beta minus midpoint is -0.5 (derived), inside the 1.0 tolerance that integer printing allows. The standard error 38.1951 was derived from the interval width with a t critical value on 143 degrees of freedom, because the clustered standard error is not printed. The derived two-sided p is 0.0036, consistent with the double star.
3. `regression_consistency`, Table 3 public sexual and reproductive health products cell: printed coefficient 16, printed interval (0.64, 31). Midpoint 15.82 (derived), so beta minus midpoint is 0.18 (derived), inside the 0.76 tolerance (derived from the printed rounding). The derived standard error is 7.6795 and the two-sided p is 0.0390, consistent with the single star.
4. `grimmer`, the gift-in-exchange item in Table 2: printed mean 0.94, printed SD 0.25, n = 141. Treating the item as a 0/1 indicator, a sum of 132 reproduces both printed values. The mean is 0.9362 and the sample SD is 0.2453 (derived). Among integer sums from 0 to 141, only 132 reproduces both (derived).

Several further checks were computed by the auditor outside the kernel, all derived from printed values. The percentages in Table 3 match the coefficient divided by the outcome mean (194, 9.90, and 16.61): 24.2, 58.2, 1.7, 15.7, 45.6, and 96.3 percent, each rounding to the printed value. The Abstract's relative confidence limits match the printed coefficients: 38 divided by 194 gives 19.6 percent (printed 20), 189 divided by 194 gives 97.4 percent (printed 97), 0.64 divided by 16.61 gives 3.9 percent (printed 4), and 31 divided by 16.61 gives 186.6 percent (printed 187). The shop-month sub-category means for sexual and reproductive health products (condoms 4.81, emergency contraception 2.53, oral contraception 4.90, pregnancy tests 4.36) sum to 16.60 (derived), within 0.02 of the printed 16.61. The Abstract's 9,108 surveys equal 92 times 99 shops (derived). Because the printed mean is rounded to an integer, the total could lie anywhere from 9,059 to 9,157 (derived), so this agreement is weak.

Three discrepancies were seen and are not counted as findings:

- Participant flow. The Results start from 150 recruited shops, then report 3 shops that did not consent and 2 that refused the data systems. That leaves 145 shops (derived), but 144 were analysed. One shop is not accounted for in the text. The kernel's 15 percent tolerance for this mode would pass a difference of this size, so the kernel result does not settle the point.
- Private feedback, interval midpoint. The printed coefficient for private feedback on the HIV self-test outcome is 0.17 with interval (-1.87, 2.24). The midpoint is 0.185 (derived). Allowing for each printed value to be rounded to two decimals, beta minus midpoint must lie between -0.025 and -0.005 (derived), so the printed triple cannot be exactly symmetric. The kernel's default tolerance of 0.03 passes this cell, and a tolerance of 0.01 flags it. It was not used as a check.
- Figure 4 means versus Table 3. The Results give mean sales of 153 (no feedback), 181 (private) and 239 (public), which are raw differences of 28 and 86 (derived). Table 3 reports adjusted differences of 47 and 113. The Methods say the Table 3 models adjust for the parent-study arm and time trends, so the raw and adjusted values can differ. The models were not re-estimated, so this is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three randomized groups across the phases of the sub-study. Group 1 moves from no feedback to private feedback, Group 2 from no feedback to private and then public feedback, and Group 3 from no feedback to public feedback. The Table 3 coefficients compare each feedback arm with the no-feedback arm. The second phase of the original design was removed after the parent study ended early, as the Table 1 footnote states.

Counterfactual values for the discrepancies above, all derived:

- For the private-feedback HIV self-test cell, centering the interval on the printed 0.17 with the printed lower bound of -1.87 would require an upper bound of 2.21. Keeping the printed upper bound of 2.24 would require a lower bound of -1.90.
- For the participant flow, the analysed count would be 145 if no further exclusion occurred. The text would then need to state the additional reason for excluding one shop.
- For the power calculation, 36 biweekly periods span 504 days, which is about 16.6 months (derived). An 18-month study period of 548 days would contain about 39.1 biweekly periods (derived). The planned N of 4,320 shop-time observations (36 periods times 120 shops) is arithmetically consistent with the 36 periods stated.

Sensitivity to the degrees of freedom: the standard errors used 143 degrees of freedom, the number of shops minus one. A normal approximation in place of the t distribution gives p-values of 0.0031 for public products and 0.0372 for public sexual and reproductive health products (derived), against 0.0036 and 0.0390 under the t distribution. Both sets remain consistent with the printed stars, so the choice does not change any verdict.

Rounding bounds for the headline cells, derived: the midpoint of the public-products interval lies between 113.0 and 114.0, so the printed 113 is within rounding. The midpoint of the public sexual and reproductive health interval lies between 15.57 and 16.07 (derived, from the rounding of 0.64, 31 and 16), so the printed 16 is within rounding.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check cites a Methods or Table sentence. The regression checks cite "We clustered standard errors at the shop level", which is the source of the derived standard errors. The ward-count check cites "Table 1 shows the original design for the study: 41 wards from the parent study were randomized to Groups 1, 2 and 3 respectively". The gift-item check cites "Table 2 also shows descriptive statistics on shopkeeper pro-social motivation and concern for their social image".

Alternative explanations for the private-feedback midpoint mismatch include a rounding or typesetting error in one of the printed numbers, or an interval produced by a different estimator than the coefficient. A standard clustered linear model produces symmetric intervals, so the second explanation is less likely, but the auditor did not have the model output.

For the participant-flow gap, one shop may have been excluded for a reason the text omits, such as closure or a data-quality rule, or one of the printed counts may be a typographical error. Either possibility is consistent with the printed numbers.

For the Figure 4 and Table 3 difference, the adjusted and raw estimates are expected to differ when the models control for arm and time trends. The gap of roughly 19 and 27 product units respectively is therefore not evidence of inconsistency by itself.

The Table 3 footnote prints "**p < 0.001", which is presumably meant as "***". No cell carries three stars, so the typo does not affect any reported decision.

The Results text gives a 58 percent effect for public feedback. That figure equals 113 divided by 194 (derived 58.2 percent), so the text and Table 3 agree.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four checks: one ward-count conservation, two midpoint and star checks on the public-feedback coefficients in Table 3, and one mean and standard deviation feasibility check on a binary survey item in Table 2. It does not assess randomization, the intention-to-treat analysis, the robustness checks, the Benjamini-Hochberg adjustment, or the heterogeneity analyses, which are described in supplementary tables that were not cached.

The standard errors used in the regression checks were derived from the printed intervals with 143 degrees of freedom, not taken from the paper. The checks therefore test midpoint symmetry and star consistency, not the reported standard errors. No shop-level data were available, so no coefficient was re-estimated.

The oral contraception (154 percent) and pregnancy test (75 percent) estimates in the Results cannot be checked from the printed tables, because they appear only in supplementary Table S5. The registry records for the two NCT identifiers were not compared with the reported outcomes.

Four discrepancies were seen and not counted: the participant-flow gap of one shop, the private-feedback HIV self-test midpoint, the raw-versus-adjusted sales differences, and the power calculation's period count against the stated 18-month study. The verdict does not depend on them, but a reviewer may wish to decide whether any meets the bar for a confirmed finding. The figure image was not read.
