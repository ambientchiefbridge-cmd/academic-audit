# Audit Report: The Effects of Adapted Tango on Spatial Cognition and Disease Severity in Parkinson's Disease

- Work ID: `huma-pmc3864026`
- DOI: `10.1080/00222895.2013.834288`
- PMCID: `PMC3864026`
- Journal: Journal of Motor Behavior, 2013

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text of the article (source identifier pmc_pmc3864026; SHA-256 recorded in source_snapshot.json). Every quotation and statistic in this report was taken from that file. The article reports a two-arm trial in people with mild-to-moderate Parkinson's disease: a 20-lesson adapted tango programme (30 hours) compared with an education seminar control, with pre, post and 10-12 week follow-up assessments. Outcomes were analysed with 2 by 3 repeated-measures ANOVAs. No supplementary material is listed in the cached source, so no supplementary value is checked here.

![Mechanism of the audit checks](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the Results section, which reports fourteen distinct F-tests with their degrees of freedom and p-values, together with the effect sizes and the attrition and fall-incidence statements. The Methods state that outcomes were compared with 2 by 3 repeated-measures ANOVAs, that the false discovery rate was used to set the significance thresholds, and that age was used as a covariate.

Brooks spatial task: "F(2,60)=4.131, p=0.021". Repeated-measures effects in the MoCA: "F(2,62)=4.753, p=0.012". UPDRS-III: "F(2,60)=5.297, p=0.008". Corsi Blocks: "F(2,62)=2.874, p=0.064". Education group, Brooks: "F(2,7)=0.620, p=0.565". Four-Square Step Test: "F(2,56)=4.438, p= 0.031". Manual timed up-and-go: "F(2,58)=1.937 p=0.164".

Each statistic is quoted with its numerator and denominator degrees of freedom. The Results text reports the Four-Square Step Test as a significant main effect of time, and the Manual timed up-and-go as a non-significant effect.

## Deterministic Forensic Verification

Five F-tests are sealed, all REPRODUCED_CLEAN. The kernel recomputes the upper-tail probability of each F distribution from the printed statistic and degrees of freedom, then compares it with the printed p-value at the printed number of decimals.

1. Brooks, F(2,60)=4.131 with printed p=0.021. The recomputed p is 0.0209 (derived), which rounds to the printed value. Clean.
2. MoCA, F(2,62)=4.753 with printed p=0.012. The recomputed p is 0.0120 (derived). Clean.
3. UPDRS-III, F(2,60)=5.297 with printed p=0.008. The recomputed p is 0.0076 (derived), which rounds to the printed value. Clean.
4. Corsi Blocks, F(2,62)=2.874 with printed p=0.064. The recomputed p is 0.0640 (derived). Clean.
5. Education group on the Brooks task, F(2,7)=0.620 with printed p=0.565. The recomputed p is 0.5651 (derived). Clean.

Seven further F-tests were run through the same kernel check and reproduced their printed p-values at three decimals. They are listed in the examination inventory and are not sealed as separate checks: Tango on the Brooks task (F(2,22)=5.457, p=0.012), Tango on UPDRS-III (F(2,22)=4.919, p=0.017), Education on UPDRS-III (F(2,7)=4.249, p=0.062), FAB (F(2,56)=3.463, p=0.038), the TUG (F(2,58)=0.750, p=0.477), the Cognitive-TUG (F(2,58)=1.145, p=0.325), and the psychosocial multivariate test (F(8,112)=0.662, p=0.724). Twelve of the fourteen distinct tests reproduce.

Two tests do not reproduce from the printed F and degrees of freedom alone, and are not sealed:

- Four-Square Step Test, F(2,56)=4.438 with printed p=0.031. The uncorrected p is 0.016 (derived).
- Manual timed up-and-go, F(2,58)=1.937 with printed p=0.164. The uncorrected p is 0.153 (derived).

A sphericity correction for repeated measures would raise both p-values to the printed ones. The paper does not say whether a correction was used, so neither difference is a deterministic error.

Partial eta-squared values were recomputed from the printed F-statistics and degrees of freedom as 2F divided by (2F plus error df), or the equivalent for the 8-df test (derived). Eight of the ten values match the printed values at the printed rounding. The FAB value is 0.110 (derived) against a printed 0.120, and the UPDRS-III value is 0.150 (derived) against a printed 0.148. The kernel does not test effect sizes, so these two values are listed as inconclusive and are not sealed.

Fall incidence: the printed ratio of 1.42 has a confidence interval from 0.02 to 111.5. The geometric midpoint of the printed bounds is 1.49 (derived). The rounding ranges of the bounds (0.015 to 0.025 and 111.45 to 111.55) give a midpoint range of 1.29 to 1.67 (derived), which contains the printed ratio. The interval is therefore consistent with its estimate. The kernel's ratio-interval check was not run for this statistic and nothing is sealed for it.

Attrition: the text gives Tango attrition as 0% and states that 23 of 24 Tango participants completed the 20 lessons. One Tango participant did not complete the lessons (derived). The two statements can both be true under different definitions of attrition, and the paper gives no definition, so this is listed as inconclusive.

Rows run and sealed: fourteen distinct F-tests run; five sealed, all clean. Two of the fourteen are listed without a verdict.

## Counterfactual Mechanism & Sensitivity Analysis

The primary conclusions concern the Brooks spatial task and UPDRS-III. Both tests reproduce their printed p-values. The claim that tango improved spatial cognition therefore rests on a reproduced statistic, although the design and sample-size limitations described in the paper still apply.

The unsealed Four-Square Step Test matters for one reading of the results. The paper sets a false-discovery-rate threshold of p<0.027 for its ANOVAs. The printed 0.031 is above that threshold and the uncorrected 0.016 is below it. The text describes a main effect of time. Which value applies depends on the correction, which the paper does not state. Both values are below 0.05. For the Manual timed up-and-go, both values are above 0.05 and above the threshold, so the reading does not change.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the two unsealed tests is a sphericity correction of the Greenhouse-Geisser type, which is common with three repeated time points. It multiplies both degrees of freedom by a factor epsilon, between 0.5 and 1 for three time points, and it raises p when F is above about 1. Software often prints the uncorrected degrees of freedom beside the corrected p. An epsilon of about 0.68 gives 0.031 for the Four-Square Step Test, and about 0.78 gives 0.164 for the Manual timed up-and-go (derived). Both are inside the possible range. The paper neither names nor rules out such a correction. Correction only for outcomes that fail a sphericity test would also fit the twelve tests that match uncorrected values.

Other explanations fit less well. Changing the error degrees of freedom of the Four-Square test from 54 to 58 moves p only between 0.0161 and 0.0164 (derived). The F-test uses the upper tail by construction, so a one-sided reading does not apply. The age covariate would already be reflected in the printed F and degrees of freedom. A false-discovery-rate adjustment of the p-values would raise them, but the paper describes the procedure as setting the threshold.

## Limitations & Scope of Verdict

The verdict covers the numbers in the JATS full text of the article. No supplementary material is listed in the cached source. Per-outcome sample sizes, the missing-data handling for each outcome, and the bootstrap or post-hoc details are not printed, so the error degrees of freedom cannot be traced to specific participants. Effect-size values are listed as inconclusive where the kernel cannot test them.

The verdict does not address the trial design, the small Education arm (n = 9 at enrolment), the unblinded raters noted in the paper, the causal interpretation of the cognitive gains, or the clinical significance of the motor changes. It also does not address the choice of control group, the comparison of recruitment timing between arms, or the generalisability of the sample beyond people on medication. These limitations are discussed in the paper and are outside what the kernel can check.
