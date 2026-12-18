# Audit Report: Cycling Interventions Enhance Executive Function in Children with Autism via Heart Rate Variability Mediation: A Randomized Controlled Trial

- Work ID: `psyc-pmc13069054`
- Track: `psych-behavior`
- DOI: `10.1186/s40798-026-01019-8`
- PMCID: `PMC13069054`
- Journal: Sports medicine - open

## Target Work & Canonical Source Anchors

- `pmc_pmc13069054` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13069054&retmode=xml` (SHA-256: `ea3977cbfe7bdb3986b5dbba52690c32200ef6081cb21f7d7707d862a2c848e9`)
- `ctgov_nct07295912` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT07295912` (SHA-256: `e66d57283613fc40348f87e64e2b08d890b7dcfaa37487f28aafbf71975511e9`)

The target is a randomized controlled trial of four cycling-based arms in children aged 8 to 12 with autism spectrum disorder. The paper reports 62 recruited, 56 randomized and 51 analysed participants: Learning to Bicycle (LTB, n = 13), Bicycle Treadmill (BT, n = 12), Cycling with Training Wheels (TW, n = 14) and Stationary Cycling (SC, n = 12). Executive function was measured at three timepoints (T1 baseline, T2 mid-intervention, T3 post-intervention) with the Tower of London (planning), the Corsi block-tapping sequence score (working memory), Go/No-Go false alarms (inhibition) and the Color Trails interference score (flexibility). Heart rate variability was measured as RMSSD. The sample-size section states a target of 30 participants per group, and the analysed groups contained 12 to 14 participants each. The analysis plan is a mixed ANOVA with repeated measures for each outcome, generalized estimating equations for intervention effects and bootstrapped mediation models.

## Audited Claims & Verbatim Quotes

The audited statistics are the four printed group-by-time interaction tests in the Results text. Each was extracted with the source locator tool and matched against the JATS text.

- Planning: "A significant group × time interaction was observed [F (6,94) = 7.28, p < 0.001]."
- Working memory: "A significant group × time interaction was observed [F (6,94) = 6.91, p < 0.001]."
- Inhibition: "A significant group × time interaction was observed [F (6,94) = 3.45, p = 0.004]."
- Flexibility: "A significant group × time interaction was observed [F (6,94) = 4.56, p < 0.001]."
- RMSSD (not counted): "A marginal significant group × time interaction was observed [F (6,94) = 1.53, p = 0.05]."
- Methods: "Mixed analyses of variance (ANOVA) with repeated measures were used to assess group (LTB, BT, TW, SC), time (T1, T2, T3), and group × time interactions." The design of four groups and three timepoints gives an interaction numerator df of 6 and an error df of 94 for 51 participants, which matches the printed df.

## Deterministic Forensic Verification

Rows run: five F tests from the Results text. Rows sealed as checks: four (chk-1 to chk-4), each REPRODUCED_CLEAN. Rows not counted: one (the RMSSD F of 1.53).

| Row | Printed | Recomputed p (df 6, 94) | Result |
| --- | --- | --- | --- |
| Planning | F = 7.28, p < 0.001 | 2.1 × 10^-6 | consistent, sealed chk-1 |
| Working memory | F = 6.91, p < 0.001 | 4.2 × 10^-6 | consistent, sealed chk-2 |
| Inhibition | F = 3.45, p = 0.004 | 0.00400 | consistent at printed precision, sealed chk-3 |
| Flexibility | F = 4.56, p < 0.001 | 0.00042 | consistent, sealed chk-4 |
| RMSSD | F = 1.53, p = 0.05 | 0.177 | not counted, see below |

Printed values, derived values and figure values are kept separate here. The F statistics, df, and p values are printed in the text. The recomputed p values are derived with the F survival function. No value was read from a figure image.

Hand checks that were not sealed as kernel checks:

- Table 3 total effect minus direct effect equals the printed indirect effect for all seven rows where the indirect effect is printed (LTB planning 3.93 - 3.51 = 0.42; LTB working memory 1.69 - 1.34 = 0.35; LTB inhibition -3.76 - (-3.28) = -0.48; LTB flexibility -7.85 - (-7.37) = -0.48; TW working memory 1.43 - 1.12 = 0.31; TW flexibility -7.86 - (-7.47) = -0.39; BT inhibition -2.17 - (-1.82) = -0.35).
- Path a times path b equals the printed indirect effect to two decimals for the same seven rows (for example LTB planning 4.92 x 0.085 = 0.418, printed 0.42). Propagating the printed two-decimal path values gives an interval for LTB working memory of about 0.3465 to 0.3521, which contains the printed 0.35 at its rounding precision.
- Path a equals the T2 minus T1 RMSSD mean difference in Table 2 for each group: LTB 41.87 - 36.95 = 4.92; TW 42.77 - 41.03 = 1.74; BT 40.44 - 39.52 = 0.92; SC 41.59 - 37.82 = 3.77.
- Group sizes in Table 1 sum to 51 (13 + 12 + 14 + 12), and the gender rows sum to each group n.
- Cohen's d values could not be reproduced because the paper does not state the formula. For LTB planning, the T3 minus T1 difference of 3.93 divided by the pooled SD of T1 and T3 gives about 1.62, while the printed d is 1.74. Printed d values are therefore not counted.

Rows run in this list: 7 hand checks for Table 3 indirect effects, 4 path-a comparisons, 4 group-size sums. None is counted in the verdict.

Discrepancies seen but not counted, with reasons:

1. RMSSD interaction (F = 1.53, p = 0.05). Recomputed p is 0.177. Across df2 from 10 to 500 the recomputed p stays between 0.166 and 0.263. The printed p of 0.05 corresponds to F of about 2.20. Table 2 also prints 0.05, so the printed F is the only differing value. Under the rule for single-value discrepancies corroborated by the paper, this row is reported and not sealed. The authors describe it as "marginal significant", and that label is uncertain under these numbers. This is the main judgment in this audit, and it is flagged for review.
2. Inhibition interaction p. Table 2 prints 0.036, but the text prints F(6,94) = 3.45, p = 0.004, which recomputes to 0.0040. Both are below 0.05, so the decision does not change.
3. LTB inhibition total effect. The text gives p = 0.003 and Table 3 prints three stars (p < .001). The effect is significant under both, so the decision does not change.
4. BT inhibition indirect effect. The text gives p = 0.01 and Table 3 prints two stars (p < .01). A printed p of 0.01 is not below 0.01, but the rounding is at the threshold and the decision is unchanged.
5. Medication row, BT group. The yes and no counts (2 and 9) sum to 11 against a group n of 12. No percentages are printed, so the row cannot be tested as a percentage reconciliation.
6. Path b. The value -0.098 appears as path b for both LTB inhibition and LTB flexibility in Table 3. The rest of each row differs, so this is not a duplicated row.

Rows that miss or sit near a threshold: the RMSSD F row (misses), the inhibition p row in Table 2 (misses, decision unchanged), the LTB inhibition star row (misses, decision unchanged), and the BT inhibition row (at threshold).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the mediation structure the paper tests: intervention assignment, path a (change in RMSSD from T1 to T2), path b (association of T2 RMSSD with T3 executive function), and the indirect effect as their product. The diagram is a schematic of the paper's own design and does not add a result.

For the RMSSD row, the printed F and printed p cannot both be correct at df (6, 94). If the printed p of 0.05 were correct, the implied F would be 2.197, which rounds to 2.20. If the printed F of 1.53 were correct, the p would be 0.177. Neither value can be confirmed from the paper alone, and the report does not choose between them.

For the four sealed rows, the sensitivity is small. The three rows printed as p below 0.001 have F values of 4.56 or more, and at df (6, 94) a p of 0.001 requires F of about 4.13, so rounding those F values to two decimals cannot change the threshold statement. For the inhibition row, F of 3.445 gives p = 0.00404 and F of 3.455 gives p = 0.00396, so the printed p of 0.004 holds across the whole rounding interval of F.

For the Table 3 arithmetic, the path a values carry two-decimal rounding. Using the intervals from that rounding, the LTB planning product is between about 0.4153 and 0.4212, which rounds to the printed 0.42. The mediation estimates themselves come from bootstrap or GEE procedures that cannot be reproduced from the printed numbers, so no counterfactual indirect-effect value is asserted.

## Falsification Checks & Alternative Explanations

Alternatives for the RMSSD row were tested as follows. Other denominator degrees of freedom were tried from 10 to 500. For every value the recomputed p stays between 0.166 and 0.263, which does not reach 0.05. A Greenhouse-Geisser or Huynh-Feldt adjustment would reduce both df and would leave the p in the same range. A different multiplicity correction does not change the omnibus p. No benign alternative reproduces the printed F of 1.53 with the printed p of 0.05. The row therefore stays uncounted under the single-value rule, and the uncertainty about which printed value is correct is stated here.

For the Table 2 inhibition p, one benign explanation is that Table 2 and the text report different analyses (for example an omnibus test from one model and a GEE test from another). The paper does not state this, so it is recorded as a discrepancy without a conclusion.

For the Table 3 star mismatches, the Table 3 note says the stars come from bootstrapped intervals or from GEE p values reported in the text. That note explains a difference in method but not the printed text p of 0.003 against three stars. Both readings are significant.

For the medication row, a missing value for one BT participant is a plausible explanation, since the paper does not report missing medication data. The paper does not state it, so the row is recorded as unreconciled.

## Limitations & Scope of Verdict

The verdict covers the four sealed group-by-time F tests only. These were recomputed from printed F values and df. The bootstrapped mediation estimates, GEE coefficients, Cohen's d values and the registry outcomes were not recomputed. The verdict does not judge the trial design, the intervention, or the clinical meaning of the findings. Figures were not read.

The reference-retraction screen did not complete for this paper because the citation service returned HTTP 429, so zero references were screened. The precheck found no retraction or expression of concern for the target DOI, and the Crossref update list for the target DOI was empty. No prior_scrutiny entry was required.

The paper's own sample-size target of 30 participants per group is noted as a context fact. The analysed groups had 12 to 14 participants. This audit does not assess power. The dropouts (1 in LTB, 2 in BT, 2 in SC) are stated in the Results text and are consistent with the analysed counts.

The verdict is REPRODUCED_CLEAN for the four sealed checks. It does not cover the RMSSD row, which is uncounted, and it does not establish that the mediation findings reproduce.
