# Audit Report: Recognition and Resistance in Early Psychotherapeutic Encounters: Therapist Response Style, Narcissistic Admiration and Rivalry, and Public Mental Health Engagement

- Work ID: `psyc-pmc13409875`
- Track: `psych-behavior`
- DOI: `10.3390/ijerph23070876`
- PMCID: `PMC13409875`
- Journal: International journal of environmental research and public health (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13409875` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13409875&retmode=xml` (SHA-256: `9e62406dd6a514558be8a7a5d46a6c2145a3e9abf763b0cb973f5e574e129dda`)

The paper reports a preregistered between-subjects vignette experiment. Participants (972 analyzed, 496 validation-based and 476 challenge-based) read one of two therapist responses and rated perceived recognition, autonomy-related resistance, anticipated therapeutic alliance, therapist credibility, expected treatment benefit and willingness to continue therapy. Conditional process models (Tables 4 to 7) test mediation through the two appraisals and moderation by narcissistic admiration and rivalry. The canonical source was the JATS full text in the local cache. No figure image was read. Values are labelled below as printed (in a table or the text), derived (recomputed here from printed values), or read from a figure (none).

## Audited Claims & Verbatim Quotes

Claim 1 (condition effect on perceived recognition). The text states: "it was positively associated with perceived recognition ( B = 0.27, CI 95% [0.19, 0.35], SE = 0.04, t = 6.60, p < 0.001)".

Claim 2 (perceived recognition to alliance). The text states: "anticipated therapeutic alliance ( B = 0.27, CI 95% [0.25, 0.30], SE = 0.01, t = 19.25, p < 0.001)".

Claim 3 (residual direct effect on alliance). The text states: "experimental condition showed a negative residual direct association with anticipated therapeutic alliance ( B = -0.19, CI 95% [-0.34, -0.04], SE = 0.08, t = -2.50, p = 0.013)".

Claim 4 (coding of the condition variable). The methods state that "the validation-based response coded +1 and the challenge-based response coded -1; this affects only the sign of coefficients, not their substantive interpretation."

## Deterministic Forensic Verification

Rows run: 3 regression coefficients, all three sealed (chk-1, chk-2, chk-3). The Table 3 t tests (8 rows) and the Table 2A means were recomputed but not sealed as checks; they are listed below.

chk-1 (regression_consistency): beta 0.27, SE 0.04, printed t 6.60, printed CI [0.19, 0.35], df 970 (N = 972, two groups, consistent with the t(970) printed in Table 3 and the text). Derived: B/SE = 6.75 against printed t 6.60; the half-unit rounding bounds of B and SE give t in [5.9, 7.9], which contains 6.60. The CI from 1.96 x SE is [0.19, 0.35]. Both agree with the print.

chk-2 (regression_consistency): beta 0.27, printed SE 0.01, printed t 19.25, printed CI [0.25, 0.30]. No df was passed, because the t-based p is not part of this check. Derived: B/SE from printed values is 27, but the printed t of 19.25 implies SE = 0.0140, which rounds to the printed 0.01. The CI from that SE is [0.243, 0.297] for a symmetric 1.96 interval, against printed [0.25, 0.30]. Within half-unit rounding of B and SE, there is a feasible combination that reproduces the printed CI and t together (for example B = 0.275 with SE = 0.0143 gives CI [0.247, 0.303]). The check passed under the kernel.

chk-3 (regression_consistency): beta -0.19, SE 0.08, printed t -2.50, printed CI [-0.34, -0.04]. The printed p of 0.013 was not passed to the kernel; no degrees of freedom are printed for this model, so no p check was made. Derived: B/SE = -2.38 against printed t -2.50; rounding bounds give t in about [-2.18, -2.60], which contains -2.50. The CI from 1.96 x SE is [-0.35, -0.03]; the printed interval [-0.34, -0.04] is about 0.01 narrower at each end, which is within the rounding of the printed SE and is not counted. A normal-reference two-sided p from t = -2.50 is 0.012, against printed 0.013; this p is not counted, because the model df is not printed.

Table 3 t tests (computed, not sealed). Each row was recomputed as a pooled-variance t from the printed means, SDs and group sizes (n = 496 and 476). Printed t values fall inside the rounding bounds for all eight rows: narcissistic admiration 0.62 (recomputed 0.74; bounds 0.55 to 0.93), narcissistic rivalry 1.17 (1.21; 1.01 to 1.43), perceived recognition 6.60 (6.63; 6.48 to 6.78), autonomy-related resistance -10.44 (-10.46; -10.71 to -10.20), anticipated alliance 1.84 (1.86; 1.62 to 2.11), therapist credibility 0.32 (0.36; 0.27 to 0.45), expected treatment benefit 0.38 (0.36; 0.18 to 0.54), willingness to continue 3.27 (3.37; 3.21 to 3.53). Printed p values are consistent with the printed t values at the stated df.

Discrepancies seen but not counted.

(a) Table 2A reports the challenge-based perceived recognition mean as 4.75 (SD 1.30); Table 3 reports 4.74 (SD 1.30) for the same group. Both can be rounding of the same underlying mean (4.745), so this is not counted.

(b) Table 4 to Table 7 show the condition coefficient on perceived recognition as 0.38 (SE 0.20), while Section 3.5 reports 0.27 (SE 0.04) for the same path in the parallel model. The difference is explained by model specification rather than error: the Table 4 constant (4.79) reproduces from the Table 3 pooled perceived-recognition mean of 5.01 when the moderators are entered uncentered (5.01 - 0.17 x 3.55 + 0.18 x 2.13 = 4.79, using the admiration and rivalry means from Table 2A pooled). Under that coding the condition coefficient is the effect at zero moderator values, and the interaction terms (-0.02 and -0.01) move the simple effect at the sample means to about 0.29. The paper does not state the centering, so this is an inference, recorded here and not counted.

(c) Table 4 to Table 7 report SE values that are about five times the parallel-model SEs for the same condition path (0.20 versus 0.04). This is consistent with the uncentered coding described in (b).

(d) Section 3.6 gives the condition-by-admiration interaction and related conditional effects with a bootstrap interval. These were not recomputed.

(e) Results section 3.2 reports the manipulation check t(970) = 5.67 for the validation rating and t(970) = 7.05 for the challenge rating. Recomputed from Table 3 values, the first is approximately 5.65 and the second 7.06; both are within rounding of the printed values and were not sealed.

Rows near a threshold: the Table 4 condition path on perceived recognition (p = 0.062) and the Table 4 condition path on autonomy-related resistance (p = 0.048) both sit close to the 0.05 boundary. The Table 6 and Table 7 direct effects are not significant at p < 0.05. The residual direct effect of condition on alliance (chk-3) has p = 0.013, which does not sit near the threshold.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path structure used in chk-1 to chk-3. The path from condition to perceived recognition (a = 0.27) and from perceived recognition to alliance (b = 0.27) gives an indirect effect of about 0.07, which matches the printed indirect effect of 0.07 (95% CI 0.05 to 0.10) in Section 3.5. The product of a and b is derived from printed values; it was not separately sealed. The residual direct effect of condition on alliance (c' = -0.19) is printed in Table 4 and in Section 3.6; its CI excludes zero.

For sensitivity, the sign and CI exclusion of zero for c' do not change across half-unit rounding of its printed estimate, SE and CI endpoints, because its CI (-0.34 to -0.04) excludes zero at every rounding combination. The derived indirect effect of 0.07 is insensitive to rounding (rounding bounds 0.06 to 0.08 around the printed 0.07). No counterfactual value was needed to reproduce the printed figures.

## Falsification Checks & Alternative Explanations

Each sealed check (chk-1, chk-2 and chk-3) was tested against its own printed values under the rounding bounds described above. The df of 970 for chk-1 comes from the printed t(970) in Section 3.2 (locator 1). chk-2 and chk-3 are two different coefficients in the same conditional model; they are counted as separate checks because they are different estimates and their SE and t values are each printed. chk-1 is a different model (the simple path from condition to perceived recognition).

Alternative explanations considered. For the Table 4 to Table 7 discrepancy in (b), the benign explanation the paper does not rule out is uncentered moderators, which reproduces the printed constant. For the condition-effect differences between sections, the mediator-outcome and condition paths are estimated in different models (parallel model in Section 3.5, conditional model in Tables 4 to 7). The paper states that the mediator models are identical across analyses, which supports the centering explanation. The Table 2A and Table 3 difference in (a) is within rounding.

Checks not sealed: the Table 2B correlation significance stars and the Table 1 chi-square statistics. Both were not recomputed in this pass.

## Limitations & Scope of Verdict

This audit checks printed statistics only. The participant-level data, the analysis code and the OSF preregistration were not available in the cache, so the regression models were not refitted and the preregistered analysis plan was not compared with what was run. The verdict REPRODUCED_CLEAN therefore covers internal consistency of the printed coefficients, standard errors, t values, intervals and p values for the three sealed checks. It does not assess the validity of the vignette design, the analogue setting, the sample composition, or the causal interpretation of the conditional process models. Bootstrapped indirect effects were not recomputed. No verdict is expressed on any other part of the paper.
