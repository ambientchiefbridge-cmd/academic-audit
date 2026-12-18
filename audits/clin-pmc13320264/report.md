# Audit Report: Performance Evaluation of the Xpert® HCV Test on Fingerstick Blood in a Prospective Observational Clinical Study at CLIA-Waived Sites in the United States.

- Work ID: `clin-pmc13320264`
- Track: `clinical-trials`
- DOI: `10.1093/cid/ciag173`
- PMCID: `PMC13320264`
- Journal: Clinical infectious diseases : an official publication of the Infectious Diseases Society of America

## Target Work & Canonical Source Anchors

The primary source is the PubMed Central JATS XML for PMC13320264 (SHA-256 `4656fcb7a5d3d4ce13e14b9458b1bdd0217283bdb0f5e90c37c1d6fb23c6a320`). The secondary source is the ClinicalTrials.gov record NCT06508996 (SHA-256 `9a7cda201da79b0878082e657e3f3d27be5e88d1518d1bc682eaa39df1a25eff`), which lists the study as an observational cohort with a prospective time perspective, an actual enrollment count of 1012, and one primary outcome, percent agreement with patient infected status (PIS).

The paper is a multicenter prospective evaluation of the Xpert HCV test on fingerstick whole blood at 15 CLIA-waived sites. Its abstract states that 1279 participants were enrolled, 1015 were eligible, and 985 specimens were included in the performance analysis. The overall 2x2 table is relative to PIS. Tables 3 and 4 split the same analysis by HCV antibody status.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and rates in Tables 1 to 4 and the enrollment and exclusion arithmetic in the Results. The verbatim anchors are:

- "The Xpert® HCV test demonstrated a positive percent agreement (PPA) of 93.4% (95% CI: 87.6-96.6)" (Table 2 overall).
- "The Xpert® HCV test was able to detect HCV RNA in 111 (94.9%) specimens in the active chronic infection group and 3 (60.0%) in the active acute infection group" (Tables 3 and 4).
- "Therefore, 985 specimens were deemed suitable for inclusion in the performance assessment." (Results).
- "Participants (N = 1279) were enrolled across 15 sites; 1015 (79.3%) were deemed eligible for further evaluation." (Abstract).

## Deterministic Forensic Verification

The run covered 27 `claim_consistency` and `contingency` checks, and all 27 were sealed as REPRODUCED_CLEAN.

Table 1 (19 categorical blocks, all with stated N = 1015): 18 count-sum checks were sealed. Every block sums to 1015, and every printed percentage reproduces to one decimal when derived as count divided by 1015. The Genotype result block (1a, 1b, 1c, 2b, 3a, no result) was run for its sum (1015) and its percentages reproduce, but it was not sealed because the genotype categories are not stated to be mutually exclusive. Sibling-variable runs: no Table 1 block failed the count-sum or percentage reconciliation, so no failures are listed.

Table 2 (overall, relative to PIS): the contingency check sealed the cells 114, 2, 8, 861 with row totals 116 and 869, column totals 122 and 863, and printed rates PPA 93.4%, NPA 99.8%, and prevalence 12.4%. Derived values are PPA 114/122 = 93.44%, NPA 861/863 = 99.77%, and prevalence 122/985 = 12.39%.

Table 3 (antibody-reactive, reference labelled cobas): the contingency check sealed cells 111, 1, 6, 223 with row totals 112 and 229, column totals 117 and 224, PPA 94.9%, and NPA 99.6%. Derived values are PPA 111/117 = 94.87% and NPA 223/224 = 99.55%.

Table 4 (antibody non-reactive, reference labelled cobas): the contingency check sealed cells 3, 1, 2, 638 with row totals 4 and 640, column totals 5 and 639, PPA 60.0%, and NPA 99.8%. Derived values are PPA 3/5 = 60.00% and NPA 638/639 = 99.84%. The PPA rests on five specimens.

Cross-stratum joins: four cell-level flow checks sealed the Table 2 cells as sums of the Table 3 and Table 4 cells: 114 = 111 + 3, 2 = 1 + 1, 8 = 6 + 2, and 861 = 223 + 638. These are exact integer identities.

Stage flows: 1279 = 1015 + 264 (enrollment to eligible and ineligible), and 1015 = 985 + 18 + 12 (eligible to analysed, with the 18 and 12 excluded as stated totals).

Run and seal counts: 27 checks sealed, 0 failed, 1 Table 1 block run but not sealed (Genotype result). Confidence intervals were recomputed by the Wilson method. The printed intervals for Tables 2, 3 and 4 agree with it (for example Table 4 PPA 23.07 to 88.24 printed 23.1 to 88.2). Intervals are containment-only and are not counted as substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism reproduced in the diagram is the stratification of the 985 analysed specimens by antibody status. The cells in Table 3 (reactive) and Table 4 (non-reactive) add to the overall cells in Table 2. Under this decomposition, a one-count change in any one cell would break at least one of the four cross-stratum identities and one row or column total, so the sealed checks are sensitive to single-cell edits.

Rounding bounds: for each printed percentage, the derived value lies within half a unit in the last printed decimal. Rows that sit near a rounding threshold (derived value, printed value): Table 1 NAAT result Positive 34 (3.3498, printed 3.3); Table 1 NAAT result Negative 170 (16.7488, printed 16.7); Table 1 Race Black/African American 371 (36.5517, printed 36.6); Table 1 Symptomatic Yes 374 (36.8473, printed 36.8) and No 641 (63.1527, printed 63.2); Table 3 NPA 223/224 (99.5536, printed 99.6). All of these round to the printed value. No rounding bound is asserted beyond what was computed.

Printed, derived, and read-off values: printed values are the counts and percentages in Tables 1 to 4 and the running text. Derived values are the recomputed percentages, the sums, and the Wilson intervals. No value was read off a figure image.

Sensitivity to the denominator: the PPA and NPA use the PIS column totals (122 and 863). Table 3 and Table 4 use cobas-reference column totals (117 plus 5 equals 122, and 224 plus 639 equals 863), which are numerically identical, so the join checks do not depend on which label is correct.

## Falsification Checks & Alternative Explanations

Printed discrepancies that were not counted, recorded here per the uniform rules:

1. The running text reports 79.3% eligible (1015 of 1279). The derived value is 79.36%, which rounds to 79.4%. The miss is 0.06 points, inside the 0.2-point tolerance, so it is not counted.
2. The running text reports 99.5% for the 223 non-detected specimens in the past or resolved group. Table 3 prints 99.6%, and the derived value is 99.55%. The text value matches a truncation pattern, so it is not counted.
3. Table 3 and Table 4 captions name the cobas HCV test as the reference, while the running text describes the same analyses as relative to PIS. The cell totals are numerically identical under both labels (122 and 863), so the labelling does not change any sealed check. It is noted, not counted.
4. The ClinicalTrials.gov record lists an actual enrollment count of 1012. The paper reports 1279 enrolled, 1015 eligible, and 985 analysed. The record count and the paper's enrollment may use different units or definitions, and the paper does not state that definition. This is recorded as an unresolved lead and not counted. The registry primary outcome (percent agreement with PIS) matches the paper's reported outcome.
5. The 264 ineligible specimens are broken down into six numbered reasons (133, 104, 20, 5, 1, 1), which sum to 264. The paper does not state the reasons are mutually exclusive, so the breakdown is not used as a conservation check.
6. The 18 exclusions are broken down into three reasons (12, 3, 3). The breakdown is not used as a conservation check for the same reason.
7. The Table 1 genotype result categories were run but not sealed, as noted above.
8. Supplementary Table 1 and Supplementary Table 2 are cited in the text, and they were not available to this run. Any statement that depends on them is outside the verdict.

Alternative explanations considered: a different denominator for PPA or NPA would change the printed rates, and none of the 27 sealed checks fits a different denominator. A different interval method would change the printed intervals, and the Wilson method reproduces them. The stratified joins hold under both reference labels.

## Limitations & Scope of Verdict

The verdict covers the printed counts and rates in the paper's four tables, the enrollment and exclusion arithmetic, and the cross-stratum joins. It does not evaluate the laboratory methods, the specimen handling, the reference standard definitions, or the clinical validity of the test. The 5-specimen PPA in Table 4 is too small to support a precise estimate, and the audit makes no claim about it beyond the arithmetic. The registry comparison is limited to the outcome name and the enrollment count, and the enrollment discrepancy is not resolved. The supplementary tables were not available. The verdict is REPRODUCED_CLEAN with 27 sealed checks.
