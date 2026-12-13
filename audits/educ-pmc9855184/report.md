# Audit Report: Dynamic Interaction between Student Learning Behaviour and Learning Environment: Meta-Analysis of Student Engagement and Its Influencing Factors

- Work ID: `educ-pmc9855184`
- Track: `education-policy`
- DOI: `10.3390/bs13010059`
- PMCID: `PMC9855184`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc9855184` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9855184&retmode=xml` (SHA-256: `b7a54a340b8758ec945b20193ea34e6ef7ce829844967258380b751f387cc30a`)

Li and Xue (2023) report a quantitative meta-analysis of factors associated with student engagement in higher education, published in *Behavioral Sciences* (received 2022-11-18, accepted 2023-01-04, published 2023-01-09; 47-day editorial turnaround). The abstract states that the synthesis integrated 93,188 participants and 148 effects across studies into 14 factors (from 16 coded factor rows in Tables 3 and 4, after excluding two factors with `K < 2`). Tables 2, 3, and 4 summarize `K = 71` effects across 16 factor rows using the `metafor` package in R, reporting overall fixed-effect (`R = 0.232`) and random-effects (`R = 0.268`) estimates, heterogeneity tests (`Q`, `I^2`, `tau^2`), and factor-level correlations, 95% confidence intervals, `Z`-values, and two-tailed `p`-values. All audit checks below operate directly on the canonical PubMed Central JATS XML (`pmc_pmc9855184`).

## Audited Claims & Verbatim Quotes

We extracted verbatim source anchors from `pmc_pmc9855184` using `tools/desk.py quote` across Tables 2, 3, and 4 and Sections 3, 4, and 5:

1. **Table 4 (`behavsci-13-00059-t004`), Teaching factors row**:
   > "3 5129 0.040 0.024 0.056 4.922 0.000 Negative emotions 1 60 0.021 -0.234 0.273 0.159 0.874 Teaching factors 4 2090 0.009 0.017 0.035 0.676 0.000 Supportive environment 4 21,328 -0.028 -0.040 -0.017"
2. **Table 4 (`behavsci-13-00059-t004`), column headers**:
   > "affecting students’ learning participation. Influencing Factor K N R Value 95% Confidence Interval Two-Tailed Test Lower Limit Upper Limit Z-Value p -Value Positive emotions 2 865 0.751 0.720 0.778 28.559"
3. **Section 5 (`sec5-behavsci-13-00059`), prose claim on teaching factors**:
   > "intuitive multimedia technology will improve learning participation. The teaching factors ( R = 0.009, p < 0.001) also affect students’ learning participation, e.g., clear teaching, conducive learning environments,"
4. **Table 3 (`behavsci-13-00059-t003`), Positive emotions heterogeneity row**:
   > "0.175 Positive teacher behavior 18 155,010 14,363.689 0.000 99.882 0.093 0.033 0.001 0.304 Positive emotions 2 865 7.063 0.000 85.841 0.057 0.094 0.009 0.239 Active learning behavior 5 88,332 1603.613"
5. **Table 2 (`behavsci-13-00059-t002`), Fixed and Random effects overall summary**:
   > "2 τ 2 SE Fixed 71 0.232 0.2229 0.234 194.077 0.000 52,596.610 70 0.000 99.867 0.082 0.025 Random effects 71 0.268 0.205 0.329 8.043 0.000"
6. **Table 4 (`behavsci-13-00059-t004`), Study background and Negative emotions rows**:
   > "22,146 0.174 0.162 0.187 26.208 0.000 Learning Resource 2 4866 0.128 0.112 0.144 15.583 0.000 Study background 1 1058 0.090 0.030 0.149 2.931 0.003 Personality Characteristics 3 5129 0.040 0.024 0.056 4.922 0.000"
   > "0.090 0.030 0.149 2.931 0.003 Personality Characteristics 3 5129 0.040 0.024 0.056 4.922 0.000 Negative emotions 1 60 0.021 -0.234 0.273 0.159 0.874 Teaching factors 4 2090 0.009 0.017 0.035 0.676 0.000 Supportive"
7. **Section 4.2 (`sec4-behavsci-13-00059`), model selection statement**:
   > "variation of each influencing factor accounts for a high proportion of the overall effect value. Therefore, the random effect model was used to analyze all the influencing factors in this study."

## Deterministic Forensic Verification

Seven deterministic checks in `proof.json` evaluate the reported `Z`-tests, heterogeneity `Q`-test, and confidence interval algebra against exact analytical distributions:

- **`chk-1-nhst-teaching-factors-p` (`nhst`, `DECISION_P_MISMATCH`)**: For `Teaching factors` in Table 4 (`K = 4, N = 2,090`), the reported test statistic `Z = 0.676` corresponds to an exact two-tailed normal `p`-value of `0.499041` (`2 * (1 - Phi(0.676))`), which is non-significant at `alpha = 0.05`. Table 4 reports `p = 0.000`, and Section 5 repeats `R = 0.009, p < 0.001` while classifying teaching factors as a statistically significant promoting factor. This constitutes a decision-crossing `p`-value discrepancy of `0.499041`.
- **`chk-2-reg-teaching-factors-ci` (`regression_consistency`, `REGRESSION_CI_STAT_IMPOSSIBILITY`)**: In the same Table 4 row for `Teaching factors`, the point estimate `R = 0.009` lies strictly below the reported 95% confidence interval `[0.017, 0.035]` (`0.009 < 0.017`). Using `beta = 0.009` and `Z = 0.676` (`df_resid = 2,088`), the implied standard error is `0.013314`, giving a reconstructed 95% CI of `[-0.0171, 0.0351]` that crosses zero.
- **`chk-3-nhst-positive-emotions-q` (`nhst`, `MINOR_NHST_DRIFT`)**: In Table 3, `Positive emotions` (`K = 2, df = 1`) has Cochran's `Q = 7.063` with reported `p = 0.000`. Evaluating `Q = 7.063` under `chi2(df = 1)` yields `p = 0.007869` (`0.008` at three decimals), an absolute drift of `0.007869` without changing the `p < 0.05` heterogeneity inference.
- **`chk-4-nhst-table2-random-z` (`nhst`, `REPRODUCED_CLEAN`)**: Table 2 `Random effects` (`Z = 8.043`) recomputes to `p = 8.88e-16` (`0.000` at three decimals), matching the reported `p = 0.000`.
- **`chk-5-nhst-study-background-z` (`nhst`, `REPRODUCED_CLEAN`)**: Table 4 `Study background` (`Z = 2.931`) recomputes to `p = 0.003379` (`0.003` at three decimals), matching the reported `p = 0.003`.
- **`chk-6-nhst-negative-emotions-z` (`nhst`, `REPRODUCED_CLEAN`)**: Table 4 `Negative emotions` (`Z = 0.159`) recomputes to `p = 0.873669` (`0.874` at three decimals), matching the reported `p = 0.874`.
- **`chk-7-reg-table2-random-ci` (`regression_consistency`, `REPRODUCED_CLEAN`)**: Table 2 `Random effects` (`R = 0.268`, 95% CI `[0.205, 0.329]`, `Z = 8.043`) contains its point estimate and agrees with reconstructed bounds (`[0.2015, 0.3345]` on the linear scale and `[0.205, 0.329]` via Fisher-z transformation).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Algebraic reconstruction reveals the exact mechanism behind the `Teaching factors` anomaly in Table 4. On the Fisher-z scale, the midpoint of `[-0.017, 0.035]` is `(atanh(-0.017) + atanh(0.035)) / 2 = 0.009007`, whose back-transformation `tanh(0.009007) = 0.009007` matches the reported `R = 0.009` to three decimal places. The half-width of `[-0.017, 0.035]` implies `SE_z = (atanh(0.035) - atanh(-0.017)) / (2 * 1.959964) = 0.013270`, yielding `Z = atanh(0.009) / 0.013270 = 0.6782`, matching the reported `Z = 0.676` within three-decimal rounding of the confidence bounds. Thus, the reported lower limit `0.017` corresponds to `-0.017` with an omitted minus sign, and the true 95% CI `[-0.017, 0.035]` includes zero, consistent with `Z = 0.676` (`p = 0.499`). To achieve `p < 0.05` at `SE_z = 0.013314`, the effect size would need to reach `|R| >= 0.0261` (`|Z| >= 1.960`); to achieve `p < 0.001`, `|R| >= 0.0438` (`|Z| >= 3.291`).

A secondary model-specification check across all 16 rows of Table 4 shows why `Z`-values in Table 4 are as large as `181.105` despite `I^2` ranging from `85.841%` to `99.911%`. Inverse-variance pooling of the 16 Fisher-z subgroup summaries using `SE_z = |atanh(R) / Z|` reproduces Table 2's **Fixed** model (`R = 0.2309, Z = 193.763` vs. Table 2 Fixed `R = 0.232, Z = 194.077`), and `Q_within + Q_between = 26,523.816 + 26,187.055 = 52,710.871` closely tracks Table 2's `Q_total = 52,596.610`. Thus, Table 4 reports fixed-effect subgroup summaries rather than the random-effects model stated in Section 4.2.

## Falsification Checks & Alternative Explanations

We tested benign explanations before classifying any discrepancy:

1. **One-tailed vs. two-tailed testing**: Table 4 explicitly labels the test column `Two-Tailed Test`, and even a one-tailed normal test for `Z = 0.676` yields `p = 0.249520`, which remains non-significant (`>= 0.05`) and cannot explain `p = 0.000` or `p < 0.001`.
2. **Random-effects vs. fixed-effect model**: If the random-effects model (`tau^2 = 0.018` in Table 3, `K = 4`) had been used for `Teaching factors`, the between-study variance component alone (`tau^2 / K = 0.0045`, `SE_RE >= 0.067`) would reduce `|Z|` to `<= 0.134` (`p >= 0.89`), widening the interval rather than producing `p = 0.000`.
3. **Multiple-comparison correction or rounding**: Standard multiplicity adjustments increase `p`-values rather than reducing `0.499` to `0.000`, and three-decimal rounding (`half-ULP = 0.0005`) cannot bridge `0.499041` to `0.000` or `0.007869` to `0.000`.
4. **Additional structural observations in prose**: Secondary arithmetic discrepancies outside the formal kernel checks include Table 2 Fixed lower CI `0.2229` (four decimals, asymmetric around `0.232` relative to `0.234`, whereas `Z = 194.077` implies `[0.230, 0.234]`), Section 3.2 email outcome percentages summing to `114%` (`8% + 19% + 15% + 72%`), Section 4.1 reporting `3629 / 71` fail-safe studies as `8404.6` per observed study (`3629 / 71 = 51.11`), and Table 5 classifying `0.009`, `-0.028`, `-0.064`, and `0.040` under `0.10 <= r < 029`.

## Limitations & Scope of Verdict

This audit is bounded strictly to the published JATS XML (`pmc_pmc9855184`), summary tables, and prose of Li and Xue (2023). The authors' Data Availability Statement reads `Not applicable`, and the coding sheet and R analysis scripts referenced in Section 3 are not deposited in the PMC media manifest (`PMC9855184_media_manifest.json` lists only three figures). Consequently, individual primary-study correlation coefficients could not be re-extracted to verify the `K = 71` vs. `148` effects vs. `55` eligible articles counts across the text and tables. All findings reflect only observable numerical contradictions within the published record and make no inference regarding author intent.
