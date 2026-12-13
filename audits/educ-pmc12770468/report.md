# Audit Report: Question asking practice fosters aspects of curiosity in science content in young children.

- Work ID: `educ-pmc12770468`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00384-5`
- PMCID: `PMC12770468`
- Journal: npj Science of Learning

## Target Work & Canonical Source Anchors

- `pmc_pmc12770468` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12770468&retmode=xml` (SHA-256: `97ce122496c9465ed26dd3743f5e9a0eee4eaf08d33237818ae6446a92113925`)

Park et al. (2025) report a preregistered virtual randomized experiment with 103 children aged 5 to 7 years (54 boys, 49 girls; 52 assigned to question-asking practice and 51 to careful listening) across eight one-on-one science lessons over two weeks. A total of 112 children began data collection; six were excluded prior to post-testing (one for age, three for baseline researcher errors, one for a distracting environment, and one dropout), and three were excluded after post-testing due to updated parent-reported clinical diagnoses, leaving an analyzed sample of 103. The manuscript was received on 2025-09-23, accepted on 2025-11-12 (50-day turnaround), and published online on 2025-12-16 in *npj Science of Learning*. All checks in this audit anchor to the PubMed Central JATS XML snapshot listed above.

## Audited Claims & Verbatim Quotes

Three statistical reporting discrepancies and six clean verification targets were anchored verbatim in the canonical JATS XML:

1. **Question-asking session growth (`Results`, `.//sec[@id='Sec19']`)**:
   > "showing a significant increase in question asking between these training sessions (t(40) = 2.36, p = 0.001, Supplementary Fig. 2)."
   Methods (`.//sec[@id='Sec2']`) specifies the exact test form:
   > "First we compared the number of relevant questions asked in the first training session with the number of questions asked in the last training session attended by the child, using a 1-tailed paired t-test."

2. **Baseline race comparison (`Methods`, `.//sec[@id='Sec2']` and `Table 1`, `.//table-wrap[@id='Tab1']`)**:
   > "Despite random assignment, the question asking group included more White children than the listening group (F(4, 98) = 5.07, p = 0.03)."
   Table 1 footnote records missing race data:
   > "Table 1 Demographics. Data on race were missing for two participants (one in each condition)"

3. **Vocabulary and question generation (`Discussion`, `.//sec[@id='Sec25']`)**:
   > "Indeed, our vocabulary measure was correlated with the number of questions generated (controlling for age and group: t(102) = 2.34, p = 0.02)."
   Both Participants (`.//sec[@id='Sec4']`) and Results (`.//sec[@id='Sec19']`) confirm a final analyzed sample of 103 (`n = 52` question-asking, `n = 51` listening).

4. **Clean primary, moderation, and baseline targets**:
   - Willingness-to-pay (`Results`, `.//sec[@id='Sec19']`): `b = 2, 95% CI [.76, 3.24], t = 3.19, p = 0.002, pFDR = 0.010, n = 103`.
   - Baseline science moderation (`Results`, `.//sec[@id='Sec19']`): `WJ-IV Science x Condition: b = -0.40, 95% CI [-0.70, -0.10], t(97) = -2.65, p = 0.009`.
   - Gender counts (`Table 1`, `.//table-wrap[@id='Tab1']`): `24 girls, 27 boys` (Listening, `n = 51`) and `25 girls, 27 boys` (Question-Asking, `n = 52`).
   - Epistemic curiosity (`Table 1`, `.//table-wrap[@id='Tab1']`): Deprivation-type `2.74 (0.59)` (Listening) and `2.90 (.65)` (Question-Asking).

## Deterministic Forensic Verification

Running the deterministic forensic kernel against the canonical JATS XML produces three confirmed reporting anomalies alongside six clean verifications:

- **`nhst_question_growth_p_drift` (`MINOR_NHST_DRIFT`)**: Evaluating `t(40) = 2.36` as a one-tailed test yields exact `p = 0.01162055`, which exceeds the reported `p = 0.001` by `0.01062055` (over 11 times the reported value). Evaluated two-tailed, exact `p = 0.0232411` (`abs_p_delta = 0.0222411`). Neither crosses `alpha = 0.05`, so no 0.05 decision flip occurs, though `0.01162` crosses `alpha = 0.01`.
- **`nhst_baseline_race_f_drift` (`MINOR_NHST_DRIFT`)**: Evaluating `F(4, 98) = 5.07` yields exact upper-tail `p = 0.00093458`, compared to reported `p = 0.03` (`abs_p_delta = 0.02906542`, over 32 times smaller than reported).
- **`nhst_discussion_vocab_df_mismatch` (`DF_SAMPLE_SIZE_MISMATCH`)**: In a regression on `N = 103` participants controlling for age and group (4 model parameters including intercept and vocabulary), residual degrees of freedom must be `103 - 4 = 99` (or `98` if binary race is also included), yielding an undeclared discrepancy of `3` degrees of freedom relative to the reported `t(102) = 2.34`.
- **Clean verifications (`REPRODUCED_CLEAN`)**: The primary willingness-to-pay quantile regression (`t(99) = 3.19`, exact `p = 0.001906`, reported `0.002`), regression confidence intervals for willingness-to-pay (`expected 95% CI [0.756, 3.244]` vs. `[0.76, 3.24]`) and WJ-IV Science moderation (`expected 95% CI [-0.700, -0.100]` vs. `[-0.70, -0.10]`), Table 1 gender contingency totals (`49` girls, `54` boys, `103` total), Table 1 Deprivation-type curiosity mean and SD (`2.74`, `0.59`, `n = 51` under the 5-item subscale denominator), and the Simonsohn p-curve across five focal significant tests (`p_left_skew = 0.943`, `p_inadequate_33 = 0.642`) all reproduce cleanly. Note also two minor narrative typos not counted as separate kernel findings: Results cites `Fig. 1e` instead of `Fig. 2e` for science learning (`p = 0.12`), while Discussion cites `p = 0.09` for that same main effect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `t(40) = 2.36`, reproducing `p = 0.001` at `df = 40` would require `t >= 3.307` (one-tailed) or `t >= 3.551` (two-tailed). The reported `p = 0.001` is consistent with a decimal-shift typo from `p = 0.01` (`0.01162` rounded to two decimal places) or reading an incorrect row/column from software output.

For `F(4, 98) = 5.07`, achieving `p = 0.03` at `df = (4, 98)` would require `F = 2.800`. Conversely, an `F`-statistic of `5.07` with `df = (1, 98)` yields `p = 0.02658` (which rounds to `0.03`), matching the text description of comparing White versus non-White enrollment. However, reconstructing Table 1 race counts (`n = 101` complete: Listening `[30, 12, 3, 3, 2]`, Question-Asking `[40, 9, 2, 0, 0]`) yields `F(4, 96) = 1.800` (`p = 0.135`) across five categories and `F(1, 99) = 4.117` (`p = 0.045`) for binary White versus non-White, neither matching `F(4, 98) = 5.07`.

For `t(102) = 2.34`, the sensitivity impact on inference is negligible: `p = 0.02123` at `df = 102` versus `p = 0.02129` at `df = 99` (both round to `0.02`). Structurally, `df = 102` matches `103 - 1` (omitting predictors from the `df` calculation) or `106 - 4` (retaining the three post-test diagnosis exclusions in that supplementary regression).

## Falsification Checks & Alternative Explanations

Before classifying the three findings, benign statistical and instrument-level explanations were tested:

1. **One- vs. two-tailed testing**: Methods explicitly specifies a one-tailed paired `t`-test for within-training question growth. Testing both one-tailed (`p = 0.01162`) and two-tailed (`p = 0.02324`) confirms neither reproduces `p = 0.001`.
2. **Instrument item count in GRIMMER**: Testing Table 1 parent-reported curiosity scores (`2.74`, SD `0.59`, `n = 51`) under `items_per_score = 1` initially fails GRIMMER, but checking the cited Piotrowski et al. (2014) scale reveals 5 items per subscale (`items_per_score = 5`), under which all four curiosity cells are arithmetically feasible (`REPRODUCED_CLEAN`).
3. **Covariate count and missingness**: In `t(102) = 2.34`, no missingness on vocabulary or novel animal questions is reported (`n = 103` in Results), and even an unadjusted correlation has `df = N - 2 = 101`, which remains incompatible with `df = 102`.
4. **Multiple testing and fragility**: Reported Benjamini-Hochberg `p_FDR` values (`0.010`, `0.05`, `0.20`, `0.39`, `0.500`) across the five core outcomes match exact `p * 5 / rank` arithmetic, and the Simonsohn p-curve shows no clustering near `0.05`.

## Limitations & Scope of Verdict

This audit covers only the canonical PubMed Central JATS XML manuscript (`PMC12770468`) and its embedded tables and reported test statistics. Supplemental PDF files (`MOESM1_ESM.pdf`) and the linked OSF repository (`https://osf.io/zsj9h/`) were not re-executed in this bundle, so raw trial-level data and Stata/R scripts were not inspected to resolve whether `df = 40` in the paired `t`-test (`n = 41` of `52` question-asking children) reflects technical recording loss on first or last sessions beyond the eight children noted in Methods, or whether `df = 102` reflects an unexcluded post-test subset (`N = 106`) versus a typographical `N - 1` value. The confirmed discrepancies reflect deterministic numerical and degrees-of-freedom reporting inconsistencies on secondary checks and leave the paper's primary willingness-to-pay finding (`t(99) = 3.19, p = 0.002`) and moderation results intact.
