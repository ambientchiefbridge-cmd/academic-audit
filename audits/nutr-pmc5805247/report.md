# Audit Report: Patient-reported adherence to statin therapy, barriers to adherence, and perceptions of cardiovascular risk.

- Work ID: `nutr-pmc5805247`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0191817`
- PMCID: `PMC5805247`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5805247` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5805247&retmode=xml` (SHA-256: `38137eff09bb297500e6d960846332fe86a521c348ca02e7b0f1b50f543edcbe`)

The paper reports a 2010 cross-sectional telephone survey of adult Kaiser Permanente Northern California members who were dispensed a statin in 2009. Survey answers are linked to pharmacy proportion-of-days-covered (PDC) data. The body text prints 730 completed interviews, an 81% response rate, and exclusions of 139, 189, 72 and 31 respondents. The Methods state that all analyses are weighted by sampling proportions. The sample size used in the logistic regression is not printed in the body text, so this audit has no unweighted analytic count. The only source audited is the cached JATS XML at the anchor above. Figures 1 to 3 were not opened, and the supplement flagged by precheck was not examined.

## Audited Claims & Verbatim Quotes

The Results state: "OR = 0.51, 95% CI: 0.26-0.996 for those with self-reported risk of heart attack in next 10 years of 7-10 vs. 0-2". Table 2 prints adjusted odds ratios of poor adherence (PDC<80%) with 95% intervals for four rows: DM or other ASCVD but no CAD 1.16 (0.88-1.51); CAD 1.13 (0.87-1.48); perceived 10-year risk 3-6 0.66 (0.41-1.04); and perceived risk 7-10 0.51 (0.26-0.996). The Methods state that the analysis "used multivariate logistic regression to examine the characteristics associated with non-adherence (PDC<80%)".

Table 1 prints the following percentages: age groups 4.9, 41.5 and 53.6; statin PDC groups 7.6, 15.6 and 76.9; clinical risk categories 52.0, 30.2 and 17.8; and perceived risk groups 25.5, 59.1 and 15.4. All values in this paragraph are printed in the source.

## Deterministic Forensic Verification

Four rows were run, all of type log-ratio CI midpoint on the adjusted odds ratios of Table 2, with decimals set to 2 and ci_level set to 0.95. For each row, the printed ratio and both printed endpoints were allowed a half-unit of 0.005. The log-scale midpoint, computed as exp((ln low + ln high) / 2), was compared with the printed-rounding range of the ratio. A row passes when the two ranges overlap. All bounds below are derived by this audit from printed values.

| Row | Printed OR (CI) | Midpoint range (derived) | Printed-rounding range (derived) | Overlap | Result |
|---|---|---|---|---|---|
| DM or other ASCVD | 1.16 (0.88, 1.51) | 1.1476 to 1.1579 | 1.155 to 1.165 | 1.155 to 1.1579 | pass |
| CAD | 1.13 (0.87, 1.48) | 1.1295 to 1.1399 | 1.125 to 1.135 | 1.1295 to 1.135 | pass |
| Perceived 3-6 | 0.66 (0.41, 1.04) | 0.6474 to 0.6585 | 0.655 to 0.665 | 0.655 to 0.6585 | pass |
| Perceived 7-10 | 0.51 (0.26, 0.996) | 0.5027 to 0.5150 | 0.505 to 0.515 | 0.505 to 0.515 | pass |

Rows near a threshold: the 3-6 row overlaps only over 0.655 to 0.6585, a narrow band. The 7-10 row's midpoint range reaches the top of its printed-rounding range at 0.5150. The 0.996 endpoint is printed to three decimals while the other endpoints print to two, so the same half-unit was applied to it, which is the wider treatment.

Derived, not printed: for the 7-10 row, the interval implies a standard error of ln(OR) of about 0.3426 and a two-sided Wald p of about 0.049. This is consistent with the table's asterisk for p<0.05. No standard error or exact p is printed, so this was not run as a separate check.

Table 1 partition sums (arithmetic only, not run as denominator checks because no counts are printed): age 100.0, statin PDC groups 100.1, clinical risk 100.0, and perceived risk 100.0. Each is within the rounding tolerance for a three-category partition.

Rows run: 4 midpoint rows, 2 weighted reconciliation rows (recorded below, not counted), and 4 Table 1 partition sums (arithmetic only). Rows sealed as checks: 4.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each row, a midpoint defect would require the printed ratio to fall outside the midpoint range above. Under the half-unit rule, the 1.16 row would fail if the printed value were below 1.155 or above 1.1579 when the printed value is taken as the midpoint of the interval, and the 0.51 row would fail if the printed value were below 0.5027 or above 0.5150. These bounds are computed here and are not asserted as findings.

Weighted reconciliation, recorded but not counted. Weighting the Table 2 unadjusted clinical-category rates (23.4, 19.0, 24.4) by the Table 1 shares (52.0, 30.2, 17.8) gives 22.25% (rounding range 22.20 to 22.30). The overall PDC below 80% share from Table 1 (7.6 plus 15.6, rounding range 23.1 to 23.3) is 23.2%. The gap of about 0.9 percentage point lies outside the rounding range. The perceived-risk sibling variable gives 22.95% (range 22.90 to 23.00), a gap of at least 0.1 point and about 0.2 point at the central values. Both sibling splits therefore miss the overall share. These are not counted as checks. The Methods state that all analyses are weighted by sampling proportions, so the Table 2 unadjusted rates are treated as survey-weighted, and the weighted-mean conservation check applies only to raw unweighted means.

Values in this section are printed (the Table 1 and Table 2 entries), derived (midpoints, bounds, weighted averages and gaps), or none read from a figure image.

## Falsification Checks & Alternative Explanations

The midpoint check assumes that the intervals are symmetric on the log-odds scale, as Wald intervals are. The paper does not name its interval method. An asymmetric interval, such as a profile-likelihood interval, could produce a midpoint mismatch without any reporting error. All four rows passed, so this alternative does not create a recorded defect, but it limits how far the result can be read.

The weighted reconciliation gap could arise if the Table 2 unadjusted rates used different weights from the Table 1 shares, or if the overall share used a different base. The paper does not print the weights used for Table 2. If the overall share is taken against the 699 respondents remaining after the 31 final-analysis exclusions, the printed 23.2% would still have to be reconciled with the sibling rows; the paper does not state a base for this figure. The gap is therefore recorded as unresolved and was not counted.

The Table 2 asterisk for p<0.05 on the 7-10 row is consistent with the printed interval, so no decision mismatch is recorded. The text describes the 76.9% PDC group as ">80%", while Table 1 labels it "80%+". This is a wording difference only and is not counted.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN rests on four substantive midpoint checks on the adjusted odds ratios in Table 2. It does not cover the survey weights, the unprinted regression sample size, Figures 1 to 3, or the supplement flagged by precheck, none of which were examined. The weighted reconciliation rows are recorded as discrepancies but are not counted, because the rates are survey-weighted. The Table 1 partition sums were checked by arithmetic only. The verdict describes only the checks listed in proof.json and makes no statement about the paper's other analyses.
