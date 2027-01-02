# Audit Report: Potential for Controlling Cholera Using a Ring Vaccination Strategy: Re-analysis of Data from a Cluster-Randomized Clinical Trial.

- Work ID: `appl-pmc5021260`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002120`
- PMCID: `PMC5021260`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is a re-analysis of cluster-randomized oral cholera vaccine trial data from a slum in Kolkata, India. Surveillance covered 144,106 individuals for five years after vaccination, and 672 index cases were matched to 672 age-matched index controls. The cached sources are the PMC JATS full text and the ClinicalTrials.gov record NCT00289224. The registered outcomes were not compared with the paper in this bundle.

## Audited Claims & Verbatim Quotes

The audit examined the relative risks in Table 1 (unadjusted and adjusted, six time frames), the crude and adjusted vaccine effectiveness estimates in Tables 2 to 4, the crude overall and indirect estimates in Table 5, and the matching sentences in the Results text. The following quotations were used as source anchors.

- Results text: "Indirect VE was 51% (95% CI 8%-74%, p = 0.02) during 5 y of surveillance".
- Table 2, indirect VE, 5 y row: "51% (8 to 74; 0.0257)".
- Table 3, age 5 years or older, 4 y row: "63% (23 to 88; 0.0076)".
- Table 4, age under 5 years, 5 y row: "66% (-5 to 82; 0.0638)".
- Table 5, overall VE, 5 y row: "-14% (-29 to -1; 0.1962)", with "182/72,978 600 (8.22) 151/68,790 496 (7.21)".
- Methods: "The relative risk was then transformed into VE as (1 - relative risk) × 100%".
- Table 1, unadjusted rows: for example "1.59 269,058 73 0.27 5.85 4.58-7.47".
- Methods: "We calculated the relative risk of being a new cholera case among exposed and non-exposed cohorts".

## Deterministic Forensic Verification

Four defects were sealed as confirmed findings. The first is a text-to-table mismatch: the Results text gives the five-year adjusted indirect p value as 0.02, while Table 2 prints 0.0257, which rounds to 0.03 at two decimals. The claim_consistency matched check fails because the gap of 0.0057 exceeds the combined half-unit tolerance of 0.00505. The second is the Table 3 upper limit of 88% for the crude estimate in the age 5 years or older stratum at 4 years. The printed point estimate (63%) and p value (0.0076) agree with the counts under the Wald method, but the upper limit is 82.1% under Wald and 84.1% under an exact conditional method. The log-ratio kernel flagged the asymmetry. The third is the Table 4 crude estimate for index cases under 5 years at 5 years: the printed point estimate is 66%, but the counts give a rate ratio of 0.438, or VE 56.2%, and the printed interval (-5% to 82%) is centred on 56%. For both log-ratio checks the printed percentages were restated as rate ratios with the definition the paper itself gives, VE = (1 - relative risk) × 100%, so each whole-percent value becomes a two-decimal ratio with the same rounding.

The fourth is the Table 5 crude p value for overall effectiveness against non-cholera diarrhea at 5 years. The table prints p = 0.1962 beside an interval of -29% to -1%, which excludes zero. The printed counts (600 of 72,978 against 496 of 68,790) give a chi-square p of 0.0298; the Yates, Fisher and Wald versions give 0.0322, 0.0312 and 0.0299. The sealed check enters the printed populations as the second column, as an approximation to population minus cases, because the input binding does not accept a subtraction of numbers printed with thousands separators. Cases are under 1% of each group, so the chi-square p moves only from 0.0298 to 0.0311. The contingency check fails either way and the significance decision differs at the 0.05 level.

Six Table 1 unadjusted rate ratios passed the log-ratio midpoint check and were sealed as REPRODUCED_CLEAN checks. The six adjusted rows were also run and passed, but were not sealed. All twelve incidence rates in Table 1 reproduce to two decimals from the counts and population. The population and case columns in Tables 3 and 4 sum exactly to the Table 2 columns for every arm and duration; these count-only sums were not sealed.

Checks run: 12 log-ratio midpoint rows (Table 1), 2 sealed log-ratio defects (Tables 3 and 4), 1 claim_consistency matched check and 1 contingency check (Table 5). Sealed: 10 checks in total, of which 4 are findings and 6 are passing Table 1 rows. The number of checks stated here is taken from the verify output after the final seal.

Discrepancies not sealed, with reasons:

- Table 2, overall crude VE, 5 years: printed 62%; the counts give 61.44%, which is outside the rounding interval by 0.06 points. No kernel mode tests a point estimate from counts.
- Table 3, under-5 crude VE, 3 years: printed 88%; the counts give 87.45%, outside the rounding interval by 0.05 points. The printed interval (45% to 97%) and p (0.0058) match the Wald method. No kernel tests the point from counts.
- Table 3 and Table 4, under-5 crude lower limits: the printed p values match an unadjusted log-risk Wald test on the counts to within 0.0001, but three lower limits differ from that test: 4% against 3.5% (Table 3, 4 years), 4% against 6.3% (Table 3, 5 years) and -9% against -9.8% (Table 4, 4 years). The log-ratio check does not fail on these rows, and no kernel mode tests a limit from counts.
- Other crude p values in Tables 2 to 5: the same Wald test reproduces them to within 0.0001. Chi-square or Fisher versions give somewhat different values, as expected for a different test, so those rows are consistent with the log-binomial method the paper names.
- Adjusted estimates in Tables 2 to 5: these are log-binomial model outputs. The cached source does not fully specify the covariates, and no row-level data are present, so no kernel can recompute them.
- Participant flow: 33,009 two-dose vaccine recipients and 36,354 two-dose placebo recipients sum to 69,363, which leaves 2,537 of the 71,900 participants unaccounted for in the two-dose groups. The text says all participants received at least one dose, but does not say how many received one dose. The shortfall is not ruled out as one-dose recipients, so it is unsealed.
- Citation: the Results text cites Table 3 for the indirect 51% estimate, but that estimate appears in Table 2. Table 3 reports overall VE by age group. This is a citation mismatch with no numeric conflict.
- Supplementary table S1 is not in the cache. The Results text reports more than 11-fold risk within 10 m and 7 days (95% CI 7 to 19), and the Discussion reports 9 to 11 fold within 10 m and 2 weeks. The windows differ, so the sentences are not compared.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the under-5 age-stratified cell at 5 years (Table 4), the printed low-coverage arm has 18 cases among 5,597 people. A printed VE of 66% with a rounding half-unit of 0.5 points requires the high-coverage arm to have between 5.35 and 5.51 cases among 4,965 people. No integer count satisfies this, so no integer case count in the high-coverage arm reproduces the printed point estimate. With the printed counts, the high-coverage arm gives 7 cases and VE 56.2%.

For the age 5 years or older stratum at 4 years (Table 3), the printed counts give a Wald upper limit of 82.1% and an exact conditional upper limit of 84.1%. The printed 88% would require a rate ratio lower limit of 0.12, which neither method produces. The printed point estimate and p value agree with the Wald calculation.

For the indirect 5-year adjusted p value (Table 2), the printed 0.0257 lies outside the range that rounds to 0.02 at two decimals (0.015 to 0.025) by 0.0007. Under truncation, 0.0257 would read 0.02. The paper does not state its rounding convention.

All numbers in this section are computed from printed counts or printed p values. No value was read from a figure.

## Falsification Checks & Alternative Explanations

For the Table 3 and Table 4 findings, the printed intervals were compared with Wald and exact conditional methods. The exact conditional method (Clopper-Pearson on the case split) does not reproduce the printed upper limit of 88% or the printed point of 66%. For the Table 4 finding, no interval method changes a ratio of crude rates. A denominator change was considered, but the printed population column is used consistently in the other crude rows, which reproduce, so a different denominator is not the explanation.

For the text-to-table p value, truncation would reproduce 0.02. The paper does not state a convention, and rounding is the convention used for the paper's other printed values. Because truncation is not a listed non-finding, the check remains sealed. The significance decision is the same under both values.

The Table 1 rows were checked with the log-ratio midpoint test at two-decimal tolerance. Each row passes.

For the Table 5 p value, a different test was considered first. Four two-sided tests on the printed counts give values between 0.0298 and 0.0322, and the Wald version reproduces the neighbouring crude p values in the same table. Covariate adjustment does not apply to the crude column, and the adjusted p in the same row is 0.0149. No standard test on these counts gives 0.1962.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached JATS full text. The adjusted model estimates could not be recomputed because row-level data and the full covariate specification are not available. The supplementary tables are not in the cache and were not examined, and the ClinicalTrials.gov record was not compared outcome by outcome. The four sealed defects concern secondary cells and do not touch the headline estimates of 91% and 93% vaccine effectiveness within 25 m over two years. The verdict is limited to deterministic checks against the printed values.
