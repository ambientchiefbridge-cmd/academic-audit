# Audit Report: Two randomised controlled phase 2 studies of the oral neutrophil elastase inhibitor alvelestat in alpha-1 antitrypsin deficiency.

- Work ID: `clin-pmc12713387`
- Track: `clinical-trials`
- DOI: `10.1183/13993003.01019-2025`
- PMCID: `PMC12713387`
- Journal: The European Respiratory Journal

## Target Work & Canonical Source Anchors

- `pmc_pmc12713387` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12713387&retmode=xml` (cached full text of the version of record)
- ClinicalTrials.gov records NCT03636347 (ASTRAEUS, cached) and NCT03679598 (ATALANTa, cached), used for enrolment and registered primary outcomes only.

The paper reports two double-blind, placebo-controlled, 12-week phase 2 trials of the oral neutrophil elastase inhibitor alvelestat in severe alpha-1 antitrypsin deficiency. ASTRAEUS randomised 99 participants: 120 mg twice daily (n = 22), 240 mg twice daily (n = 40) or placebo (n = 36), with one participant withdrawing consent before dosing. ATALANTa randomised 63 participants to 120 mg twice daily or placebo, with a prespecified split by augmentation status. The primary efficacy end-points are change in blood biomarkers of neutrophil elastase activity (ASTRAEUS) and within-group percentage change in desmosine/isodesmosine (ATALANTa). The supplementary tables and figures were not retrieved and are not assessed.

## Audited Claims & Verbatim Quotes

The audit covers the five printed tables, the Results text for both trials, the abstract's headline statements, and the two registry enrolment records. Key quoted passages: Table 1 former-smoker row, "Former smoker 14 (63.6) 28 (70.0) 65 (66.3) 6 (18.8) 13 (41.9)#". ATALANTa text, "63 randomised (table 1, supplementary table E7b and supplementary figure E3b)". ATALANTa desmosine text, "increasing by 3.67±5.5% (p=0.51)". Table 4 desmosine row, "0.0054±0.019 p=0.78 3.67±5.56 p=0.51 0.35±0.11 0.0084±0.014 9.92±4.97". ATALANTa between-group text, "The between-group difference of 2.65±7.12% was not significant (p=0.71)".

## Deterministic Forensic Verification

Five checks were sealed, and all five fail. Each sealed check is a claim against the printed values only.

1. Table 1, ASTRAEUS former-smoker row (one-row contingency, three arms). The 120 mg (14 of 22 = 63.6%) and 240 mg (28 of 40 = 70.0%) cells reproduce. The placebo cell, 65 (66.3%) with a placebo n of 36, does not: a count of 65 cannot occur in 36 people, and 65/36 = 180.6%.
2. Table 1, ATALANTa former-smoker row (one-row contingency, two arms). The placebo cell, 13 of 31 = 41.9%, reproduces. The alvelestat 120 mg cell, 6 (18.8%) with a printed header n of 30, does not: 6/30 = 20.0%. The printed 18.8% equals 6/32 = 18.75%, rounded half-up, and Table 3 prints n = 32 for that arm.
3. ATALANTa randomised count (claim consistency, flow mode). The text gives 63 randomised and cites Table 1. The Table 1 arm headers are 30 and 31, which sum to 61. The registry enrolment for ATALANTa is also 63, and Table 3 prints 32 + 31 = 63.
4. ATALANTa primary end-point standard error (claim consistency, matched mode). The text gives 3.67±5.5% for the alvelestat 120 mg arm, and Table 4 gives 3.67±5.56 for the same quantity. The mean and p = 0.51 agree. The gap of 0.06 exceeds the 0.055 allowed by the printed rounding of 5.5 (one decimal) and 5.56 (two decimals).
5. Table 3, ASTRAEUS drug-related adverse events (one-row contingency, three arms). The 120 mg (15 of 22 = 68.2%) and 240 mg (25 of 40 = 62.5%) cells reproduce. The placebo cell, 59 (60.2%), does not: 59 people cannot occur in an arm of 36. The same cell prints 196 related events, while the placebo arm has 118 events of any kind.

Rows run: Table 1 ASTRAEUS former-smoker row (3 cells), Table 3 drug-related row (3 cells), Table 1 ATALANTa former-smoker row (2 cells), the ATALANTa randomised total (3 numbers), and the ATALANTa desmosine standard error (2 numbers). Rows recomputed by hand and consistent, not sealed as checks: the remaining Table 1 sex, genotype and augmentation counts; the other Table 3 percentages and severity-event totals; Table 5 totals; the ASTRAEUS discontinuation percentages and the 98 dosed; the six serious events in four participants. Rows sealed: 5 (3 contingency, 2 claim consistency), covering 8 printed percentage cells, one printed total (63) and one printed standard error pair (5.5 and 5.56). Check count in the verifier: 5.

Rows that miss or sit near a threshold and were not sealed:

1. Between-group desmosine difference, ATALANTa: the text gives 2.65±7.12% (p = 0.71). The printed arm values give 3.67 - 9.92 = -6.25, with a standard error of about 7.46 if the arms are independent (t = -0.84, two-sided p about 0.40 at 60 df). The paper says that the mixed model produced LSM differences, which would imply that the two values should agree. The model scale for the relative change is not stated, so the row is inconclusive.
2. Desmosine absolute change, ATALANTa, p = 0.78: the arm values 0.0054 (SE 0.019) and 0.0084 (SE 0.014) give a difference of -0.0030 with SE 0.0236 if the arms are independent (t = -0.13, two-sided p about 0.90). The printed p differs, but the between-arm SE and model covariance are not printed, so this is inconclusive.
3. Table 2 and Table 4 p values are reported against placebo, and the between-arm standard errors are not printed. No test can be recomputed from the printed values. Table 2 is a Per Protocol Set and Table 4 a Full Analysis Set, so their baselines are not the same population (for example, Aα-Val360 at baseline is 15.74 in Table 1 for ASTRAEUS alvelestat 120 mg, 14.99 in Table 2).
4. Registry comparison: the ATALANTa record lists treatment-emergent adverse events as a primary outcome, while the paper's stated ATALANTa primary end-point is desmosine. The lexical comparison is a lead only, not a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the counts, percentages, means, standard errors, p values and n values stated in the paper and in the cached registry records. Derived values are the sums, the percentages recomputed as count over denominator, the arm differences, and the t statistics and p values computed from the printed standard errors under the stated assumption. No values were read from figure images.

For item 1 (ASTRAEUS placebo cell), the printed 66.3% is reproduced exactly by 65/98 = 66.33%, where 98 is the pooled ASTRAEUS dosed population. A count of 65 is impossible in a placebo arm of 36, so the printed count cannot be right for that arm, whichever percentage was intended. The sensitivity of this finding does not depend on rounding.

For item 5 (drug-related events, placebo), the printed 60.2% is reproduced by 59/98, the same pooled ASTRAEUS denominator as in item 1. The placebo cell may therefore hold the total of all three arms, for participants (15 + 25 + 19 = 59) and for events (41 + 87 + 68 = 196). The paper does not state this.

For item 2 (ATALANTa alvelestat cell), the printed 18.8% is reproduced only by a denominator of 32 (6/32 = 18.75%, which rounds half-up to 18.8). A denominator of 31 gives 19.4%, and the header n of 30 gives 20.0%. The result therefore depends on the denominator. Table 3 prints 32 for this arm, which is the only printed denominator that reproduces the cell.

For item 3 (ATALANTa flow), the disagreement is 2 patients. Table 3 gives 32 and 31, Table 1 gives 30 and 31, and the text and registry give 63. The alvelestat 120 mg arm is the only one that differs.

For item 4 (standard error), the printed mean and p agree, and the disagreement lies in the standard error alone. The rounding intervals implied by the printed values are [5.45, 5.55] for 5.5 and [5.555, 5.565] for 5.56. These do not overlap, so the two printed values cannot be the same quantity at their printed precision. The kernel's allowance (0.055) is the sum of the two half-units, and the gap (0.06) exceeds it.

## Falsification Checks & Alternative Explanations

For items 1, 2 and 5, the alternative denominators were tested: the arm's header n, the pooled dosed population (98 for ASTRAEUS, 63 for ATALANTa) and the Table 3 safety n (32 for ATALANTa alvelestat 120 mg). Only the pooled ASTRAEUS denominator (65/98 = 66.3% and 59/98 = 60.2%) and the Table 3 safety n of 32 (6/32 = 18.8%) reproduce a printed percentage. Neither is stated by the paper as the denominator for these cells. The table footnotes were checked: the '#' footnote ('n=1 subject current smoker') sits on the ATALANTa placebo cell 13 (41.9) and does not explain either discrepancy.

For item 3, the alternative explanations were that Table 1 describes baseline only and that two randomised patients lacked baseline data. The paper does not state either. The augmentation split in Table 5 also sums to 61 (28 + 33), so Table 1 and Table 5 agree with each other and disagree with the 63 in the text. The Table 1 caption describes the table as 'patients included in the studies'. Neither the caption nor the text states that two randomised participants were excluded.

For item 4, the alternative explanations were a different standard error (for example, from a different model or population) and a rounding error in the text. The mean (3.67), the p value (0.51), the arm and the population match. No other standard error for this arm is printed, so the mismatch cannot be attributed to a different quantity.

The row for the between-group difference and the absolute-change row were not sealed, because the model scale and between-arm covariance are not stated. The registry records were compared by enrolment and by outcome name only. The enrolment counts (99 and 63) agree with the text.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on five checks. Each finding is a discrepancy in the printed numbers. None is a verdict on the efficacy claims or on the trial conduct. The supporting information (Tables E1 to E15 and Figures E1 to E4) was not retrieved, so the populations, the mixed-model specification and the Table 4 denominators could not be checked against the source. The p values for the between-group comparisons are reported against placebo, and the between-arm standard errors are not printed, so those tests were not recomputed. Table 3's discontinuation rows use a different definition from the text's discontinuation counts and were not compared on a like-for-like basis. The headline finding relates to the 240 mg dose; none of the five sealed discrepancies affects the 240 mg efficacy comparison, so the headline impact is recorded as not affected.
