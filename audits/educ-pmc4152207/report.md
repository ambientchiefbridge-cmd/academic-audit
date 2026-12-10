# Audit Report: Getting under the hood: how and for whom does increasing course structure work?

- Work ID: `educ-pmc4152207`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-03-0050`
- PMCID: `PMC4152207`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4152207` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4152207&retmode=xml` (SHA-256: `c3872e38647c66af01f0768d1b37534a96f6a1448a0e174f803ee9a99260b7a2`)

Eddy and Hogan (2014) compared three low-structure lecture terms (Spring 2009, Fall 2009, Spring 2010) against three moderate-structure active-learning terms (Fall 2010, Spring 2011, Fall 2011) in a one-semester introductory biology course taught by a single instructor (K. A. H.) at a Southeastern R1 university. Class enrollment averaged 393 students across the six terms (approximately 2,358 total student enrollments before excluding records missing demographic descriptors). End-of-term surveys on study behaviors and classroom perceptions were collected in one low-structure term and three moderate-structure terms. Per canonical JATS XML metadata, the manuscript was received on 2014-03-17, accepted on 2014-05-27 (71-day turnaround), and handled by editor Hannah Sevian. All deterministic checks in `proof.json` anchor directly to the canonical PMC JATS XML (`pmc_pmc4152207`).

## Audited Claims & Verbatim Quotes

- **Table 4 (`Female` control row, Model 2 linear regression on exam points out of 145)**:
  `4.0 ± 0.77 <0.0001 SAT.Combined 0.08 ± 0.0033 <0.0001 Gender: (reference level: Male) Female 1.8 ± 1.13 0.022 a Coefficients from the regression model of impact of race and course structure on exam` (`.//table-wrap[@id='T4']`)
- **Table 5 (`Female` control row, Model 3 linear regression on exam points out of 145)**:
  `characteristics and term SAT.Combined 0.08 ± 0.003 <0.0001 Gender: (reference level: Male) Female 1.6 ± 0.78 0.680 Term: (reference level: Fall) Spring 4.1 ± 0.76 <0.0001 a Coefficients for regression` (`.//table-wrap[@id='T5']`)
- **Results prose interpreting Table 5 gender control**:
  `after we controlled for term, SAT math and reading scores, and first-generation status ( β = 1.6 ± 0.78 SE, p = 0.68; Table 5 ). Second, increasing the course structure provided all students, regardless of first-generation` (`.//body`)
- **Results prose on Black students' memorization/higher-order skills perception**:
  `memorization and more higher-order skills in the class relative to other students in the class (β = -0.39 ± 0.59 SE, p = 0.024) under both low and moderate structures. Finally, there was a trend for black` (`.//body`)
- **Headline interaction terms and collinearity check verified cleanly**:
  - Table 4 `Moderate*Black`: `Moderate*Black 4.5 ± 2.08 0.031` (`.//table-wrap[@id='T4']`)
  - Table 5 `Moderate*First Gen`: `Moderate*First Gen 3.5 ± 1.64 0.032` (`.//table-wrap[@id='T5']`)
  - Methods multicollinearity test: `Kruskal-Wallis χ 2 = 68.1, df = 5, p < 0.0001` (`.//body`)

## Deterministic Forensic Verification

Six deterministic `nhst` checks were executed against `pmc_pmc4152207`:

1. `chk_table4_female_p_mismatch` (`DECISION_P_MISMATCH`): In Table 4, `Female` is reported as `1.8 ± 1.13`, `p = 0.022`. Computing `z = 1.8 / 1.13 = 1.59292` yields a two-tailed `p = 0.11118` (`> 0.05`), contradicting the reported `p = 0.022` (`< 0.05`).
2. `chk_table5_female_p_mismatch` (`DECISION_P_MISMATCH`): In Table 5 and Results prose, `Female` is reported as `1.6 ± 0.78`, `p = 0.680` (`p = 0.68` in text). Computing `z = 1.6 / 0.78 = 2.05128` yields a two-tailed `p = 0.04024` (`< 0.05`), contradicting both `p = 0.680` and the prose statement that there was no significant gender difference in Model 3.
3. `chk_survey_black_memorization_p_mismatch` (`DECISION_P_MISMATCH`): In Results prose on Black students' course perceptions, `beta = -0.39 ± 0.59 SE` implies `z = -0.66102` and two-tailed `p = 0.50860` (`> 0.05`), contradicting the reported `p = 0.024` (`< 0.05`).
4. `chk_table4_mod_black_reproduced` (`REPRODUCED_CLEAN`): Table 4 `Moderate*Black` (`4.5 ± 2.08 SE`, `p = 0.031`) gives `z = 2.16346` and exact two-tailed `p = 0.03051`, matching `0.031` within rounding.
5. `chk_table5_mod_firstgen_reproduced` (`REPRODUCED_CLEAN`): Table 5 `Moderate*First Gen` (`3.5 ± 1.64 SE`, `p = 0.032`) gives `z = 2.13415` and exact two-tailed `p = 0.03283`, consistent with `0.032` under one-decimal rounding of the point estimate (e.g., `3.52 / 1.64 = 2.146`, `p = 0.0319`).
6. `chk_methods_kruskal_reproduced` (`REPRODUCED_CLEAN`): The Methods Kruskal-Wallis collinearity check (`chi2 = 68.1`, `df = 5`, `p < 0.0001`) gives exact `p = 2.55e-13`, matching `< 0.0001`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because every remaining row in Table 4 (16 of 17 rows) and Table 5 (5 of 7 rows, plus `Moderate` at `5.4 ± 0.87`, reported `<0.003` / `0.003`) matches standard two-tailed Wald/t p-values computed from `Estimate / SE`, the `Female` discrepancies reverse the gender inference between the two models. In Table 4, holding `SE = 1.13` fixed, reproducing `p = 0.022` (`|z| = 2.290`) would require `beta = 2.59` instead of `1.8`; holding `beta = 1.8` fixed, reproducing `p = 0.022` would require `SE = 0.786` (closely matching Table 5's `SE = 0.78`). In Table 5, reproducing `p = 0.680` (`|z| = 0.412`) would require `beta = 0.32` at `SE = 0.78`, or `SE = 3.88` at `beta = 1.6`. In the survey prose for Black students' memorization perceptions (`-0.39 ± 0.59`, `p = 0.024`), reproducing `p = 0.024` (`|z| = 2.257`) would require `SE = 0.173` at `beta = -0.39`, or `beta = -1.33` at `SE = 0.59`.

Across full rounding bounds (`beta` within `±0.05` for one-decimal values and `±0.005` for two-decimal values; `SE` within `±0.005`):
- Table 4 `Female`: maximum `|z| = 1.85 / 1.125 = 1.6444` yields minimum two-tailed `p = 0.1001` (`> 0.05`).
- Table 5 `Female`: minimum `|z| = 1.55 / 0.785 = 1.9745` yields maximum two-tailed `p = 0.0483` (`< 0.05`).
- Prose Black memorization: maximum `|z| = 0.395 / 0.585 = 0.6752` yields minimum two-tailed `p = 0.4995` (`> 0.05`).

## Falsification Checks & Alternative Explanations

- **One-tailed tests**: Tested for all three discrepancies. Even at maximum rounding bounds, one-tailed `p = 0.05004` (`> 0.05`) for Table 4 `Female` and `p = 0.2498` (`> 0.05`) for Black memorization perception, while Table 5 `Female` becomes even smaller (`p <= 0.0242`, further from `0.680`).
- **Multiple-testing adjustment**: Neither Table 4 nor Table 5 declares p-value adjustments in Methods or footnotes. Moreover, FDR or Bonferroni adjustments can only increase p-values, so they cannot reduce `p = 0.1112` to `0.022` (Table 4) or `p = 0.5086` to `0.024` (survey prose). For Table 5 `Female`, even an unstated 7-term Bonferroni adjustment on `p = 0.0402` would yield `0.281`, not `0.680`.
- **Finite-sample t-distribution degrees of freedom**: With six terms averaging 393 students (`N` around 2,358 minus missing demographic records), `df >= 500` makes `t`-test p-values differ from normal `z` p-values by less than `0.0002`, leaving all three significance flips unchanged (`p >= 0.1113` in Table 4, `p <= 0.0489` in Table 5, `p >= 0.4998` in survey prose).
- **Type II ANOVA vs. Wald test in `polr`**: Methods describes using `car::Anova` (Type II) with FDR adjustment for subgroup survey model selection. For a 1-df binary predictor without complete separation (`beta = -0.39`), likelihood-ratio chi-square and Wald tests normally agree closely and cannot diverge from `p = 0.509` to `p = 0.024`.
- **Non-blocking observations checked and excluded from confirmed defects**: Two prose log-odds tests report `p > 0.0001` (`beta = 1.5 ± 0.12` and `beta = -0.56 ± 0.12`); both match bolded significant odds ratios in Table 6 (`4.6` and `0.57`) and clearly represent `<` vs. `>` typographical symbol errors. In Table 6, `Amount of memorization` reports SAT odds ratio `0.98 (0.982-0.997)`, where the CI geometric mean `0.9895` truncates to `0.98` at two decimals (matching truncation elsewhere in Table 6, e.g., `0.50` for `exp(-0.68) = 0.507`), and `Work with a classmate` reports `0.984 (0.0977-0.991)`, an apparent decimal typo for `0.977`. In Table 7, the external literature row for Fullilove and Treisman (1990) lists `41%` vs. `7%` failure rates with `% Change: 77` rather than `82.9%`.

## Limitations & Scope of Verdict

This audit verified internal consistency of published test statistics, standard errors, degrees of freedom, odds ratios, and p-values in the canonical JATS XML (`pmc_pmc4152207`) and inspected the PMC supplementary PDF (`supp_13.3.453_CombinedSupMats1.pdf`). Student-level raw data, analysis R scripts, and exact post-exclusion regression sample sizes were not deposited with the article or supplementary material, so direct re-execution of the linear and proportional log-odds regressions was not possible. The confirmed discrepancies affect secondary gender control rows (Tables 4 and 5) and one secondary subgroup perception statement in the Results prose, whereas the paper's central findings—overall exam gains under moderate structure and disproportionate interaction gains for Black and first-generation students—reproduce cleanly from their reported estimates and standard errors.
