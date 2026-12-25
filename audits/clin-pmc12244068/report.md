# Audit Report: Augmenting single-session behavioral activation for depression with delta-beta tACS: Preliminary investigation of a double-blind placebo-controlled randomized pilot clinical trial.

- Work ID: `clin-pmc12244068`
- Track: `clinical-trials`
- DOI: `10.1016/j.xjmad.2025.100127`
- PMCID: `PMC12244068`
- Journal: Journal of Mood and Anxiety Disorders

## Target Work & Canonical Source Anchors

The audited article is a pilot double-blind, sham-controlled randomized trial of single-session behavioral activation (BA) with or without delta-beta transcranial alternating current stimulation (tACS) in adults with major depressive disorder. The paper reports N = 30 randomized participants (Mage = 36, SD = 15; 70 % female) and states that no participants were excluded from analysis.

Sources used: the PMC JATS full text (`pmc_pmc12244068`, `jats_xml`, SHA-256 recorded in `source_snapshot.json`) and the current ClinicalTrials.gov record NCT05693922 (`ctgov_nct05693922`). The supplement (Supplementary Tables 1 to 4, the CONSORT diagram in Supplementary Figure 1, and the dysphoria and self-report analyses) was not retrieved, and the figure images were not read. Historical ClinicalTrials.gov versions were not retrieved.

The registered primary outcome (clinician-rated HDRS, baseline and 2 weeks post treatment) matches the HDRS analysis reported in Results 3.1. The registered enrollment of 30 matches the analysed sample.

## Audited Claims & Verbatim Quotes

The statistics audited are the four repeated-measures F tests with df = (1, 28). Each is quoted from the Results section:

- HDRS time effect: "significant effect of time on HDRS ( F (1,28) = 46.04, p= .001, η2 = 0.326)".
- HDRS condition-by-time effect: "(F (1,28) = 0.94, p= .341, η2 = .010)".
- SHAPS-C time effect: "( F (1,28) = 15.93, p< .001, η2 = .080)".
- SHAPS-C condition-by-time effect: "(F (1,28) = 0.08, p= .776, η2 < .001)".

The responder and remitter percentages (Results 3.3, repeated in the Discussion) are quoted as: "In the verum group, 27 % of participants (n = 4) remitted versus 6 % of participants (n = 1) in the sham group". The paper prints the counts for each cell but does not print the size of each arm.

## Deterministic Forensic Verification

Four rows were run through the F-test kernel and all four were sealed. Their statistics, degrees of freedom and p values are printed values. The exact upper-tail p values are derived with the F distribution at df = (1, 28). The denominator degrees of freedom of 28 are derived from N = 30 and two groups.

- chk-1, F(1,28) = 46.04 with printed p = .001. The exact p is 2.28e-7 at the printed F, and 2.27e-7 to 2.28e-7 across the rounding interval of F (46.035 to 46.045). The printed p = .001 is about 4,400 times the exact value and lies outside the printed precision. The significance decision is unchanged. Verdict: MINOR_NHST_DRIFT, sealed as FINDING_CONFIRMED.
- chk-2, F(1,28) = 0.94 with printed p = .341. The exact p is 0.3406 at the printed F, and 0.3393 to 0.3418 across the F rounding interval. The printed value is inside that interval. Consistent.
- chk-3, F(1,28) = 15.93 with printed p < .001. The exact p is 0.00043, below .001. Consistent.
- chk-4, F(1,28) = 0.08 with printed p = .776. At F = 0.08 the exact p is 0.7794, which differs from the printed value by 0.0034. Across the rounding interval of F (0.075 to 0.085) the p runs from 0.7728 to 0.7862, and the printed .776 lies inside that range. Consistent within the rounding of the F statistic.

Rows run: 4 F tests (4 sealed). Rows that were not sealed are listed below.

Not sealed, with reasons:

- Responder and remitter percentages (Results 3.3). The percentages 33 %, 13 %, 27 % and 6 % are printed. The arm sizes are not printed. Arm size of 15 is derived, not printed: among arm sizes from 5 to 39, only n = 15 reproduces both 33 % (5 of n) and 27 % (4 of n) at whole-number rounding, and with N = 30 analysed and no exclusions the sham arm is also 15. At n = 15 the sham remitter count of 1 gives 1/15 = 6.7 %, which rounds to 7 %, not the printed 6 %. No arm size that reproduces the printed 6 % also reproduces both 33 % and 27 %. This row is a discrepancy that would fail a percentage kernel check, but the denominator cannot be bound to a printed cell, so it is reported here as unsealed: "arm size not printed, cannot be bound". The responder row (33 % and 13 % at n = 15) reproduces at whole-number rounding.
- Chi-square tests for responders and remitters (Results 3.3, "ps > 0.05"). The test statistics and p values are not printed. Under the derived arm sizes of 15, the Fisher exact p values are 0.39 (responders) and 0.33 (remitters), and the uncorrected chi-square p values are 0.20 and 0.14. These are my own derived values, not checks of printed statistics, and the test used by the authors is not stated.
- Eta-squared values (0.326, 0.080, 0.010, and < .001). The type of eta-squared is not stated and the total sums of squares are not printed, so no kernel check tests these values. For reference, partial eta-squared computed from the printed F values would be 0.62, 0.36, 0.03 and 0.003. The printed values are not partial eta-squared, and they cannot be tested against a total-sum-of-squares value that is not printed.
- Participant-count and attrition statements (three participants without follow-up, five without follow-up surveys, intent-to-treat last value carried forward). These are not checkable from the printed text; the degrees of freedom of 28 are consistent with all 30 participants being analysed.
- The statement that verum participants showed "an approximately two-point greater decrease" on the HDRS. No group means or changes are printed in the cached text, so this statement cannot be tested.
- Demographic and side-effect statements (Supplementary Tables 1, 2 and 4). Not retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the HDRS time effect, the printed F of 46.04 with df = (1, 28) gives an exact upper-tail p of 2.28e-7. If the test were treated as two-tailed by doubling, the value is 4.55e-7. Neither changes the decision. The printed p of .001 would require an F of about 13.5 at df = (1, 28), or a denominator df of about 5.1 at F = 46.04. Neither value is consistent with a two-group design with N = 30, so no plausible change to the denominator reproduces the printed value.

The F statistics and degrees of freedom are printed values. The exact p values, the rounding intervals and the implied F and df values are derived by computation.

## Falsification Checks & Alternative Explanations

For chk-1, the benign alternatives that the paper does not rule out were each rerun. (a) Doubling the upper-tail p for a two-tailed reading gives 4.55e-7, still far below .001. (b) A sphericity correction does not change the result, because a two-level within-participant factor has a Greenhouse-Geisser epsilon of 1. (c) Rounding of F across its printed interval does not move the p value out of the 2.27e-7 to 2.28e-7 range. (d) The printed "p= .001" could be a typesetting of "p < .001"; the printed text does not show this, and the significance decision is the same either way. None of these alternatives reproduces the printed p of .001 at the printed precision, so the row stays a finding. The finding does not affect the headline: the time effect on HDRS is significant under the exact value and under the printed value.

For the non-finding rows, the rounding of the printed F statistic accounts for the small difference in chk-4. The eta-squared and chi-square rows are not checkable and are listed as unsealed above.

For the responder and remitter percentages, the benign alternative of unequal arm sizes was considered. With N = 30 analysed and the printed 33 % and 27 % values, the verum arm is 15; the sham arm is then 15, so unequal arms do not explain the printed 6 %. The unsealed row is kept in this report because the arm sizes are not printed.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in the cached full text of the article and the registry fields checked above. It does not cover the supplement, the CONSORT diagram, the figure images, the raw data, or any historical registry version. The registry record was read as current only. The verdict does not assess the design, the clinical interpretation or the choice of analysis. The one sealed discrepancy is a printed p value that differs from its F statistic at the printed precision. It does not change the reported significance of the time effect. The percentage discrepancy is reported without a seal because the arm sizes are not printed.
