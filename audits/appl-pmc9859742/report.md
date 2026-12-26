# Audit Report: Optimizing Uptake of Long-Acting Injectable Pre-exposure Prophylaxis for HIV Prevention for Men Who Have Sex with Men

- Work ID: `appl-pmc9859742`
- Track: `applied-econ`
- DOI: see `work_meta` in `proof.json`
- PMCID: `PMC9859742`
- Journal: AIDS and Behavior (2023)

## Target Work & Canonical Source Anchors

The target is a discrete choice experiment on preferences for PrEP options among 688 gay, bisexual and other men who have sex with men. A conditional logit model with an Efron approximation estimates coefficients for each level of four attributes: total out-of-pocket cost, follow-up visit time, side effects and mode of administration. The paper reports relative attribute importance (Figure 1), level coefficients with 95% intervals in the text (Table 2 and the results paragraph), demographic counts (Table 1), attribute levels (Table 3), subgroup coefficients (Table 4) and simulated uptake (Figure 2).

The canonical source is the PMC JATS full text, `pmc_pmc9859742`. The abstract, the methods, the results text, Tables 1 to 4 and their notes were examined. Figures 1 and 2 were not read for numbers. The appendix with the subgroup analyses and the supplementary material were not retrieved.

## Audited Claims & Verbatim Quotes

Four claim groups were compared with the printed tables.

1. Sample size and demographics: the abstract gives N = 688, and Table 1 gives the same total with block counts and percentages.
2. Level coefficients and their z-scores: Table 2 prints a coefficient, SE, Z-score and p-value for each level. The results text prints a 95% interval for each level.
3. Attribute importance: the abstract gives side-effects 44% and costs 35% of the decision; the results give 43.5%, 35.2%, 12.2% and 9.1%.
4. Subgroup and simulation claims: Table 4 gives subgroup coefficients with SE, and the text gives simulated changes in interest.

Verbatim quotes used for the sealed checks:

- Table 2 (no side effects row): "No side effects 0.76 0.040 12.19 < 0.001 Side effects on starting 0.55 0.041 13.44 < 0.001"
- Results text (side-effects that persist): "side-effects that persist while on PrEP were 0.42 (95% CI 0.25, 0.42) with long-term side-effects as the reference value."
- Table 2 (side effects that persist row): "Side effects that persist 0.34 0.042 7.95 < 0.001"

The verification tool prints the same characters as the source for these passages.

## Deterministic Forensic Verification

Run summary. Each group was run as described, and the count of rows is given.

1. Table 2 Z-scores: 15 level rows were run through the regression kernel with coefficient, SE and Z-score. Fourteen reproduce within rounding. One row fails and is sealed (sealed check 1).
2. Text 95% intervals: the 15 level intervals in the results text were tested against the Table 2 coefficient and SE at printed rounding, using the normal multiplier. Fourteen reproduce. The interval for side effects that persist agrees with the table coefficient 0.34 and not with the text coefficient 0.42; the coefficient mismatch is sealed (sealed check 2).
3. Table 1 counts and percentages: the race block (137 + 120 + 52 + 379 = 688), state block (sum 688) and total sum are exact partitions, and their percentages reproduce on N = 688. The education (sum 685), insurance (683), income (680), relationship (683), PrEP use (680 each), and willingness (687) blocks reproduce on their own block sums. The gender block (sum 680) reproduces on N = 688 but not on its own sum, which the printed note on missing data explains. No percentage failed under the order of denominators: row n, own block, then N.
4. Subgroup counts in Table 4: income 254 + 426 = 680 matches the Table 1 income groups above $75,000 (88 + 166 = 254) and at or below $75,000 (108 + 146 + 172 = 426). PrEP use 274 + 406 = 680 and race 137 + 120 + 52 + 379 = 688 match Table 1. Willingness 254 + 174 = 428 and 224 + 25 + 10 = 259 match Table 1 if "maybe" counts as not willing. No test or star is printed in Table 4, so no coefficient was tested.
5. Attribute importance: the printed coefficient ranges (side-effects 0.76 to 0 reference; cost 0.62 to 0; time 0.21 to 0; mode 0.16 to 0) give shares of 43.4%, 35.4%, 12.0% and 9.1%. The mode share reproduces. The other three are inside rounding only at the edge of the printed coefficients, and the method is not stated, so none is sealed.

Sealed checks:

1. `chk-table2-no-side-effects-z-score`, REGRESSION_CI_STAT_IMPOSSIBILITY. Coefficient 0.76, SE 0.040, printed Z-score 12.19. The ratio is 19.0 with a rounding range of 18.6 to 19.4. The kernel anomaly is coefficient_se_stat_mismatch.
2. `chk-text-vs-table2-side-effects-persist`, CLAIM_CONSISTENCY_MISMATCH. Text 0.42 against Table 2 0.34 for the same logit coefficient and context. Gap 0.08 against a tolerance of 0.01.

Both sealed checks are rated tier 2 (table and text arithmetic), and neither affects the headline. The sealed bundle holds two failing checks and no passing checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the no-side-effects row, the coefficient, SE and Z-score cannot all be correct. The results text gives the same coefficient with an interval of 0.69 to 0.84. That interval is centred on 0.765 and implies an SE of 0.038 to 0.041, which agrees with the printed SE of 0.040 and disagrees with the printed Z-score. The most consistent reading is that the Z-score is the wrong value, although the proof does not assert which printed value is in error. The p-value is below 0.001 under either Z-score, so the significance statement is unchanged.

For the side-effects-that-persist level, the text interval 0.25 to 0.42 is centred on 0.335. The table value 0.34 with SE 0.042 reproduces both that interval and the printed Z-score of 7.95 at rounding (0.34 / 0.042 = 8.10, within the rounding range of 7.88 to 8.31). The text value 0.42 would give a Z-score of 10.0, which the table does not print. The text value sits at the upper limit of its own interval.

The attribute importance shares depend on the largest and smallest coefficient in each attribute. The side-effects share uses the no-side-effects level (0.76) and the reference level (0), so neither sealed mismatch enters it. The rankings of the four attributes therefore do not change under either corrected value.

The simulated uptake numbers in Figure 2 and the text were not sealed. The paper states a 50% baseline but not the simulation design. A two-alternative logit applied to the printed coefficients gives 0.25 percentage points for a $0 to $10 cost change and 5.2 percentage points for side effects on starting versus none. The printed values, 0.5% and 10.7%, are about twice those figures. The factor of two is consistent across both comparisons, which suggests a design difference, but the design is not stated, so no check was sealed.

## Falsification Checks & Alternative Explanations

For the no-side-effects row, the kernel was rerun with a t reference at 600 degrees of freedom, appropriate to 688 respondents. The mismatch remained, because the Z-score test is the ratio of coefficient to SE and does not depend on the reference distribution. A robust or clustered SE for this row alone would explain a mismatch, but the paper does not state one, and its printed SE agrees with the text interval.

For the side-effects-that-persist row, the alternative that the text is correct and the table is wrong was checked. Under that alternative the table would need a coefficient of 0.42 and a Z-score near 10, and the printed Z-score of 7.95 would be wrong too. The text's own interval, centred on 0.335, favours the table value. The alternative that the two values refer to different levels was excluded, because both carry the same label and the same reference level.

The Table 1 percentages in the education, insurance, income, relationship, PrEP use and willingness blocks reproduce on their own block sums rather than on N = 688. The printed note states that missing data explain the shortfall, and the gender block uses N = 688. Under the stated note, neither convention is a finding.

Table 4 subgroup coefficients were not tested for differences, because no SE-based test is printed and the subgroup models are not stated in full. The subgroup counts reconcile with Table 1, so the subgroup sizes are not a source of finding.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the PMC full text: the abstract, the results text, Tables 1 to 4 and their notes. The microdata were not retrieved, so no model was re-estimated. The appendix with subgroup analyses and the supplementary material were not retrieved. Figures 1 and 2 were not read for numbers, and the simulation design is not stated in the paper.

The verdict is FINDING_CONFIRMED on two sealed checks, both of which are tier 2 and do not affect the headline. The two checks are single printed values that disagree with values printed elsewhere in the same paper. The attribute ranking and the stated main conclusions do not depend on either value. The verify output is the reference for the final count of checks.
