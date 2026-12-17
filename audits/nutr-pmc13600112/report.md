# Audit Report: Tricuspid Valve Infective Endocarditis in People Who Inject Drugs: A Single-Center Retrospective Observational Study of Percutaneous Mechanical Aspiration and a Surgical Approach.

- Work ID: `nutr-pmc13600112`
- Track: `nutrition-epi`
- DOI: `10.3390/idr18050092`
- PMCID: `PMC13600112`
- Journal: Infectious disease reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13600112` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13600112&retmode=xml` (SHA-256: `427eb3479107794b7ccb1a5c186e455ed4b07db944f4a12f9d9bd6969aa12344`)

The study is a single-centre retrospective series of 40 people who inject drugs with tricuspid valve infective endocarditis. Seventeen patients (PMA) had percutaneous mechanical aspiration and 23 (TVR) had surgical valve treatment. Three tables carry the numbers: Table 1 (baseline characteristics, with standardized mean differences), Table 2 (procedural and one-year outcomes, with odds ratios and 95 percent intervals), and Table 3 (an exploratory analysis of clinical success within the PMA group only). The cached JATS XML was the only source. No supplementary files were cached, and figures were not read as images.

## Audited Claims & Verbatim Quotes

The first claim concerns how the 17 PMA patients are split by baseline tricuspid regurgitation severity. Table 1 prints "Severe 20 (50.0%) 6 (35.2%) 14 (60.9%)" for the three groups, so the PMA severe count is 6. The Results text states "Baseline tricuspid regurgitation severity was mild in three patients, moderate in four, and severe in ten." Table 3 prints "Severe tricuspid regurgitation 5/10 (50.0%) 5/10 (50.0%) 0.62" and "Mild/Moderate tricuspid regurgitation 5/7 (71.4%) 2/7 (28.6%) -".

The second claim concerns the composite clinical success outcome. Table 2 prints "26 (65%) 9 (52.9%) 17 (73.9%) 0.40 [0.10-1.50] 0.20". The text states the difference was not statistically significant.

The third group of claims covers the other Table 2 odds ratios, intervals and p values, and the Table 1 and Table 3 percentages and means. The Methods say categorical outcomes were compared with Fisher's exact test and that odds ratios with 95 percent intervals were calculated for most binary outcomes. The method for the intervals is not stated.

## Deterministic Forensic Verification

Rows run: 2 count checks. Both return CLAIM_CONSISTENCY_MISMATCH. On review, one (chk-tr-success) is sealed and one (chk-tr-severe) is listed below and not counted.

Row chk-tr-success (flow, PMA clinical successes by tricuspid regurgitation category). The Table 3 severe success count of 5 and the mild or moderate success count of 5 sum to 10. Table 2 reports 9 composite successes in the PMA group. The same check was run on every sibling split in Table 3. Vegetation size gives 6 + 3 = 9, S. aureus gives 8 + 1 = 9, and bacteremia duration gives 2 + 7 = 9. Each sibling split reconciles to 9. The tricuspid regurgitation split does not, so this is a failure of the split and not of the composite. The failure column has the matching deficit: 5 + 2 = 7 failures against 17 - 9 = 8. The printed Fisher p of 0.62 for this row reproduces from the printed 5/5 versus 5/2 table (0.622), while the single-cell corrections give 0.335 (4/6 versus 5/2) or 1.000 (5/5 versus 4/3), so the printed counts are the ones that were analysed and the mismatch is not a display typo. Verdict: mismatch.

Row chk-tr-severe (matched, PMA severe tricuspid regurgitation; not counted on review). The Table 1 count is 6 and the Table 3 denominator is 10, a difference of 4. One Results sentence ("severe in ten") agrees with Table 3, but another Results sentence gives severe tricuspid regurgitation as 35.3% for PMA, which is 6 of 17 and agrees with Table 1. The two versions differ only by four patients graded moderate in one and severe in the other, and both sum to 17. The Methods state that grades were taken from transthoracic and/or transesophageal reports, so two gradings of the same patients are not ruled out. Under the review rules this is a plausible alternative classification, so the row is not sealed.

Other rows recomputed in this audit and not sealed as checks:

- Table 2 p values, two-sided Fisher exact test on the printed counts: composite 0.198 (printed 0.20); procedural success 0.565 (printed 0.56); mortality 1.000 (1.00); readmission at 30 days 0.505 (0.50); readmission at one year 0.337 (0.34); pacemaker 0.624 (0.62); ICU stay 1.000 (1.00); vasopressor 0.113 (0.11). The reintervention row uses the same 2 by 2 table as the procedural row with the rows swapped, so it is one statistic, and its printed p of 0.56 agrees. All nine printed p values reproduce to the printed precision.
- Table 3 p values: vegetation size 1.000 (1.00), severe tricuspid regurgitation 0.622 (0.62), S. aureus 1.000 (1.00), bacteremia duration 0.620 (0.62). All four reproduce.
- Odds ratio point estimates: all nine Table 2 odds ratios reproduce to two decimals from the printed counts.
- Odds ratio intervals, Woolf (log-scale Wald) method: composite, procedural success, readmission at 30 days, readmission at one year, ICU stay and vasopressor reproduce in full. Three rows have one bound that does not, as listed in the next section.
- Percentages: 90 count-and-percent cells in Tables 1 and 2 were checked against their group sizes. Two do not reproduce to one decimal. Table 1 PMA severe 6 of 17 is 35.29 percent (printed 35.2, a miss of 0.09 point, not counted). Table 1 TVR structural valve damage 11 of 23 is 47.83 percent (printed 56.5, not counted as described below).
- Sibling conservation on raw means in Table 1. Age: pooled mean 33.70 (printed 34) and pooled SD 6.66 (printed 7). Duration of bacteremia: pooled mean 5.998 (printed 6.0) and pooled SD 4.16 (printed 5.0). Time from bacteremia onset to intervention: subgroup-weighted mean between 15.085 and 15.185 (printed 15.0), and pooled SD 11.98 (printed 12.0). The duration SD and the time mean are listed in the next section.

Rows run: 2. Rows sealed: 1. Rows excluded from the sealed set: chk-tr-severe (alternative grading not ruled out). Rows near a threshold: the time-to-intervention mean (miss of about 0.035 point), the PMA severe percentage (35.29 printed as 35.2), and the S. aureus percentage 7 of 15 (46.67 printed as 46.6, a miss of 0.07 point).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-tr-success, the sibling totals show that one successful patient is counted in the tricuspid regurgitation split but not in the composite. A single-cell correction reconciles the sum only if the severe success count is 4. That would give 4/10 = 40.0 percent, and the printed 5/10 = 50.0 percent would not reproduce. The same check with the mild or moderate cell changed to 4 gives 4/7 = 57.1 percent, against a printed 71.4 percent. Neither single-cell change reproduces both printed percentages, so the mismatch is not a one-cell slip.

For the unsealed chk-tr-severe row, if the PMA severe count were 10 as in Table 3, the Table 1 PMA column would need moderate to fall from 8 to 4 to keep 17 patients. Then 4/17 = 23.5 percent would replace the printed 47.1 percent and 10/17 = 58.8 percent would replace the printed 35.2 percent. The printed Table 1 PMA percentages reproduce from 8 and 6, so the Table 1 column is internally consistent and the disagreement is with Table 3 and the text.

## Falsification Checks & Alternative Explanations

Alternatives considered for chk-tr-success: a different success definition used only in Table 3 (no footnote or Methods sentence states one), a missing tricuspid regurgitation value (which would lower the total, not raise it), a different severity grouping, and a single-cell transcription error. The first three do not fit the printed counts. The single-cell error explanation does not reconcile both printed percentages.

The following discrepancies were recorded and not counted as findings.

- Table 1 TVR structural valve damage: 11 of 23 is 47.8 percent, not the printed 56.5 percent. The count is consistent with the overall total of 16 and the PMA count of 5, so the percentage is the single odd cell. Treated as a single-cell typo under the brief's rule.
- Table 2 reintervention interval: the Woolf interval from the same counts is 0.24 to 35.33, and the printed upper bound is 5.33. The printed value lacks a leading digit. Treated as a single-cell typo.
- Table 2 pacemaker interval: the Woolf interval from the counts is 0.04 to 4.40, and the printed upper bound is 4.89. The CI method is not stated. No alternative method tested in this audit reproduced 4.89. This row is inconclusive, not counted, and flagged for a reviewer.
- Table 2 mortality interval: the Woolf lower bound is 0.18, printed 0.14. The difference is below the 0.2-point tolerance.
- Table 1 duration of bacteremia: the printed overall SD is 5.0. The pooled SD from the printed subgroup means and SDs is 4.16. This is a single printed cell, so it is treated under the brief's typo rule, not counted, and flagged for a reviewer.
- Table 1 time to intervention: the subgroup-weighted mean interval is 15.085 to 15.185, against a printed 15.0. The miss is under the 0.2-point tolerance.
- Table 1 PMA severe percentage: 35.29 percent printed as 35.2, a miss of 0.09 point.

No retraction, expression of concern or public scrutiny was flagged for this record.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. The one confirmed defect is the Table 3 tricuspid regurgitation split of PMA clinical successes, which counts 10 successes where the group has 9. The headline impact is recorded as not affecting the headline: Table 3 is an exploratory within-PMA analysis, the Table 2 comparisons and their reproduced p values do not depend on it, and the plausible corrections give Fisher p values of 0.335 or 1.000, so no significance statement changes.

The audit used the cached JATS full text, with no supplementary files and no figures. No patient-level data were available, so the sums and p values could be checked only from the printed counts. The finding does not say which cell of the tricuspid regurgitation row is wrong. Nothing in this report assigns intent to the authors. All statements are limited to printed numbers, verbatim quotes and the arithmetic recorded above.
