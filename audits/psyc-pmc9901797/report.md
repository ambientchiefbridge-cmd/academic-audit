# Audit Report: Gender discrimination among women healthcare workers during the COVID-19 pandemic: Findings from a mixed methods study.

- Work ID: `psyc-pmc9901797`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0281367`
- PMCID: `PMC9901797`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited article is a convergent parallel mixed-methods survey of women health care workers in the United States, collected in an online survey between December 1, 2020 and January 14, 2021. The analytic sample is 716 women, drawn from 752 surveyed women after 36 (4.8%) with missing data on at least one variable were excluded. The outcome is a single six-point item on how often a respondent was treated unfairly because of gender in the past year. The quantitative analysis uses unadjusted and adjusted ordinal logistic regression, reported as odds ratios in Table 2.

The canonical source is the PubMed Central JATS XML for PMC9901797 (`pmc_pmc9901797`, SHA-256 `f91ef0f399f75e1102f3fa5b48bb705d416c7e3e564f98acc4c4ff37623b907c`). The two tables and the Results text were read from that XML. The article's figure images and the supplementary file pone.0281367.s001.docx were not retrieved for this audit, so no check relies on them.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the Table 1 categorical blocks (race, ethnicity, marital status, occupation, and childcare needs among the 201 women with a child), the Results text that restates those counts and percentages, the 36 of 752 exclusion, and the Table 2 odds ratios. Quotations were taken from the cached JATS XML with the verification tool, and every numeric token in a bound check appears inside its quotation. Representative quotations are: "Among the 716 women who completed all measures, 521 (72.80%) were White, 102 (14.20%) Asian, 69 (9.60%) Black, 53 (7.4%) Latina, and 11 (1.50%) identified as another race"; "Most women (n = 515; 71.90%) did not have a child who required childcare"; and the Table 1 row "Race White 521 (72.8%) Asian 102 (14.2%) Black 69 (9.6%) Other 11 (1.5%)".

## Deterministic Forensic Verification

Thirteen checks were sealed: eight contingency checks on printed counts and percentages, and five conservation checks on the same count blocks. Of these, ten are clean and three fail. The clean checks cover the marital status block (383 + 287 + 46 = 716), the occupation block (seven rows summing to 716), the ethnicity block (53 + 663 = 716), the childcare block (45 + 74 + 82 = 201, with two-decimal text percentages 22.39, 36.82 and 40.80), the 36 of 752 exclusion (4.8%), and the Table 1 race percentages at one decimal on N = 716 (72.8, 14.2, 9.6, 1.5).

Three checks fail. The first is a conservation failure: the four race counts (521, 102, 69 and 11) sum to 703 (derived), while the analytic sample is 716. The Table 1 footnote places unspecified race inside the Other category, so the categories are presented as a complete partition, and the paper declares no race-specific missing data. Thirteen women (716 - 703, derived) therefore have no printed race category. The second is a two-decimal percentage check on the four race figures in the Results text. Exact values on N = 716 are 72.765% (521 women), 14.246% (102), 9.637% (69) and 1.536% (11), which round to 72.77, 14.25, 9.64 and 1.54 at two decimals. The printed 72.80, 14.20, 9.60 and 1.50 match only the one-decimal Table 1 values with a zero appended. The third is the printed 71.90% for the 515 women with no childcare need. The exact value is 71.927% (derived), which rounds to 71.93%. The 71.90% matches 100 minus the one-decimal value 28.1, which is the most likely source. The largest gap in the set is 0.05 percentage points.

## Counterfactual Mechanism & Sensitivity Analysis

The race discrepancy is shown in the diagram above. The sum 703 is derived from the printed counts, and 716 is printed in the Results. No single integer denominator reproduces all four two-decimal race percentages. The printed 72.80 requires a denominator of about 715.7, the printed 14.20 requires about 718.3, the printed 9.60 is reproduced only at 719, and the printed 1.50 only at 731 to 735. A denominator of 716 reproduces the one-decimal printed values, so the one-decimal Table 1 percentages are consistent with the paper's stated N.

For the 515 count, the printed denominator 716 gives 71.927% (derived). With the count 515, no integer denominator gives 71.90 at two decimals; the printed value would need a denominator between about 716.2 and 716.3. The difference is 0.027 percentage points (derived), well outside the half-unit at two decimals (0.005). The one-decimal Table 1 value 28.1 for the 201 women with a child gives 100 - 28.1 = 71.9, which is the consistent explanation for the printed figure.

Headline impact. None of the three discrepancies changes a result the paper reports as a finding. They concern descriptive counts and percentages. The regression results in the Abstract and Results were not contradicted by any sealed check, and every Table 2 odds ratio is consistent with its confidence interval when run through the ratio and interval check. Those runs are not sealed as separate checks.

## Falsification Checks & Alternative Explanations

For each failing check, the benign alternatives were rerun. For the race partition, a multi-select design would allow sums above 716, not below it, so it does not account for a shortfall. Missing race for some women would be an undeclared exclusion; the paper states that all 716 analysed women completed all measures, so that explanation is inconsistent with the text. For the two-decimal percentages, no alternative denominator reproduces all four printed values. For the 71.90% figure, the derived complement of the one-decimal value explains the printed number exactly, and this is recorded as the cause rather than a counted rounding tolerance, because the contingency rule compares to the exact value at the printed precision.

The Table 2 significance stars were checked against the printed confidence intervals. The Wald p value derived from each interval (log scale, z = ln(OR)/SE with SE = (ln U - ln L)/3.92, derived) gives p = 0.00056 for the unadjusted Non-clinical worker estimate (OR 3.02, CI 1.61 to 5.65), which is below .001 and would carry three stars under the footnote; the printed mark is two stars. Across the rounding bounds of the printed limits the derived p stays between 0.00053 and 0.00059. The adjusted Non-clinical worker estimate (3.08, 1.60 to 5.90) gives p = 0.00073 (range 0.00069 to 0.00077, derived), also below .001, against a printed two stars. The adjusted age estimate (0.98, 0.96 to 0.99) gives a midpoint p of 0.010, on the boundary between one and two stars, so its mark cannot be classified from the printed values. These three rows are not sealed. A star is a footnote category rather than a printed p value, and the ratio and interval check accepts both Non-clinical worker rows at the printed threshold of p < .01. The mismatch appears only against the footnote's lower limit for two stars, and it depends on a Wald approximation that the paper does not state. The remaining stars in Table 2 that were checked agree with their intervals on the same derivation, except that the adjusted age estimate sits on the one and two star boundary, as stated above.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, with three failing checks: the race counts that do not sum to 716 (conservation), four two-decimal race percentages in the Results text, and one two-decimal childcare percentage. Every failure is a descriptive count or percentage in Table 1 or the Results text, and none changes a regression estimate or the qualitative conclusions the abstract reports. The verdict covers the cached JATS XML only. Figure images, the supplementary S1 File and the questionnaire were not retrieved, so no check tests them, and the Table 2 star marks are unsealed for the reasons stated above.

Not sealed, with reasons: the Table 2 star rows listed in the falsification section (a star is a range rather than a printed p value, and the comparison depends on an unstated Wald approximation). The 56.01% gender discrimination figure reproduces only from a count of 401 of 716 (derived), which the paper does not print, so no check was sealed. The adjusted odds ratio for Black women (0.52, 0.30 to 0.92) matches between the Results text and Table 2 by reading; it was not sealed as a separate check. The mean and standard deviation of the gender discrimination item, and the age and racial discrimination scale statistics, have no printed counts to recompute.

Thirteen checks are sealed: ten clean and three failing.
