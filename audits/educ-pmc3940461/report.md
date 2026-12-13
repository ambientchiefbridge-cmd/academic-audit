# Audit Report: Is it the intervention or the students? using linear regression to control for student characteristics in undergraduate STEM education research

- Work ID: `educ-pmc3940461`
- Track: `education-policy`
- DOI: `10.1187/cbe-13-07-0136`
- PMCID: `PMC3940461`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3940461` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3940461&retmode=xml` (SHA-256: `bdbf2059198c99c5e594b1eb7dd62e3c90b97b6f4f2ab3f2779cedde1755cee2`)

Theobald and Freeman (2014) present a methodological demonstration using pre- and posttest scores from two sections of a Summer 2012 introductory biology course at the University of Washington taught by the same instructor with identical instructional methods. Section A is labeled the pseudo-treatment group and Section B is labeled the control group despite the absence of any pedagogical intervention. The authors compare four unadjusted gain metrics (raw change scores, classroom-level normalized gain scores, student-level normalized change scores, and repeated-measures effect sizes) against a student-level ordinary least squares (OLS) regression controlling for centered pretest score, incoming undergraduate GPA, and prior introductory biology grade. Although the article does not explicitly print the individual section sample sizes, both the four unadjusted two-sample *t*-test *p*-values and the regression *p*-values in Table 1 converge on a total sample size of approximately `N = 149` (`df_resid = 144` for five regression parameters). JATS metadata records receipt on `2013-07-19`, revision on `2013-10-15`, acceptance on `2013-10-21` (94-day turnaround), PMC release on `2014-03-01`, and Handling Editor Elisa Stone.

## Audited Claims & Verbatim Quotes

Eight deterministic forensic checks and supporting descriptive-arithmetic checks were anchored directly to the canonical JATS XML (`pmc_pmc3940461`).

1. **Hake (1998) normalized-gain two-sample *t*-test claim**:
   > "learning gains on the Force Concept Inventory across 62 different introductory physics courses. In 48 of these courses, instructors had made substantial use of interactive-engagement methods."
   > "He reports that the average normalized gain in the treatment courses was 0.48 ± 0.14 SD, while the average normalized gain in the control courses was 0.23 ± 0.04 SD."
   > "Had he performed a t test of the average normalized gains, the p value would have been <0.001—more than enough evidence to make the same conclusion."

2. **Introductory biology pre/post scores and unadjusted comparisons**:
   > "The average pretest scores were 59.8 (SD = 18.1) in section A (the “treatment” section) and 59.3 (SD = 17.0) in section B (the control section), and are not significantly different between the two sections (the p value from a two-sample t test is 0.865)."
   > "The average posttest scores were 72.0 (SD = 15.8) in the treatment section and 67.0 (SD = 15.0) in the control section, which a t test indicates is significantly different (p = 0.050)."
   > "In the treatment class, the average raw change score is 72.0 - 59.8 = 12.2 (SD = 15.0), while in the control class, the average raw change score is 67.0 - 59.3 = 7.7 (SD = 15.8). A t test of the null hypothesis that these average raw change scores are the same gives a p value of 0.077, which is statistically significant at the 90% confidence level."
   > "The average normalized change score in the treatment class is 0.31 (SD = 0.29), while the average normalized change score in the control class is 0.19 (SD = 0.29). A t test of the null hypothesis that these average normalized changes scores are the same gives a p value of 0.012, which is statistically significant."

3. **Baseline academic preparation covariates**:
   > "Specifically, the average incoming GPA in the treatment class was 3.33 (SD = 0.42), which a t test shows is significantly higher (p < 0.001) than the average incoming GPA in the control class, 3.04 (SD = 0.43). Likewise, the prior biology grade averaged 3.09 (SD = 0.76) in the treatment class, which a t test indicates is significantly higher (p < 0.001) than the average prior biology grade in the control class, 2.69 (SD = 0.66)."

4. **Table 1 multiple linear regression coefficients (`T1`)**:
   > "Intercept ( ) 69.61 1.31 <0.0001*** Prescore ( ) 0.28 0.06 <0.0001*** GPA ( ) 12.31 3.82 0.0016** Grade ( ) 4.37 2.30 0.0595 + Treatment ( ) -0.42 1.91 0.8272"
   > "Significance levels from two-sided t test: + , p < 0.1; *, p < 0.05; **, p < 0.01; ***, p < 0.001."

## Deterministic Forensic Verification

All eight checks in `proof.json` pass the deterministic verification kernel with zero confirmed statistical, editorial, or text-generation defects:

- `chk_01_hake_1998_nhst` (`nhst`): Recomputing the two-sample *t*-test from Hake (1998) summary statistics (`n1 = 48`, mean `0.48`, SD `0.14`; `n2 = 14`, mean `0.23`, SD `0.04`) gives pooled `t(60) = 6.569` (`p = 1.35e-8`) and Welch `t(59.5) = 10.936` (`p = 6.66e-16`), both strictly below the reported threshold `p < 0.001`.
- `chk_02_table1_gpa_nhst` (`nhst`): From `beta = 12.31` and `SE = 3.82`, `t = 3.222513`. At `df1 = 144`, the two-sided exact *p*-value is `0.001572`, matching reported `0.0016` within four-decimal rounding (`abs_p_delta = 0.000028`).
- `chk_03_table1_grade_nhst` (`nhst`): From `beta = 4.37` and `SE = 2.30`, `t = 1.900000`. At `df1 = 144`, the two-sided exact *p*-value is `0.059432` versus reported `0.0595` (`abs_p_delta = 0.000068`), preserving the study's declared `alpha = 0.1` decision boundary.
- `chk_04_table1_treatment_nhst` (`nhst`): From `beta = -0.42` and `SE = 1.91`, `t = -0.219895`. At `df1 = 144`, the two-sided exact *p*-value is `0.826264` versus reported `0.8272` (`abs_p_delta = 0.000936`), reproducing the null conclusion (`p = 0.827` in prose).
- `chk_05_table1_prescore_nhst` (`nhst`): From `beta = 0.28` and `SE = 0.06`, `t = 4.666667`. At `df1 = 144`, the two-sided exact *p*-value is `6.94e-6`, satisfying reported `p < 0.0001`.
- `chk_06_editorial_timeline` (`editorial_and_cartel_forensics`): JATS history stamps (`2013-07-19` received, `2013-10-15` revised, `2013-10-21` accepted, `2014-01-01` published) form a monotonic 94-day peer-review interval with zero chronology inversions.
- `chk_07_editorial_citation_stuffing` (`editorial_and_cartel_forensics`): Screening all 28 entries in `ref-list` against Handling Editor `Stone` returns `0` matches (`0.0%`).
- `chk_08_llm_residue` (`llm_and_reference_forensics`): Full-text scan of the JATS XML yields zero conversational AI residue hits.

Manual auxiliary arithmetic checks also verified the paper's descriptive transformations: raw gains (`72.0 - 59.8 = 12.2` and `67.0 - 59.3 = 7.7`), treatment normalized gain (`12.2 / 40.2 = 0.3035`, reported `0.30` in `41ueq5.jpg`), control normalized gain (`7.7 / 40.7 = 0.1892`, reported `0.19` in `41ueq6.jpg`), and repeated-measures effect sizes (`12.2 / (15.0 / sqrt(2*(1-0.56))) = 0.763 -> 0.76` in `41ueq7.jpg`; `7.7 / (15.8 / sqrt(2*(1-0.56))) = 0.457 -> 0.46` in `41ueq8.jpg`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 1 rounds `beta` and `SE` to two decimal places (`+/- 0.005` ULP) and the article omits exact section counts `(n1, n2)`, we evaluated sensitivity across plausible residual degrees of freedom (`df_resid` from `130` to `160`) and two-decimal rounding boxes. For `Grade` (`4.37 +/- 0.005` over `2.30 +/- 0.005`), the feasible *t*-statistic interval is `[1.8937, 1.9063]`, which at `df = 144` yields *p*-values from `0.05859` to `0.06024`, bracketing reported `0.0595`. For `Treatment` (`-0.42 +/- 0.005` over `1.91 +/- 0.005`), the feasible `|t|` interval is `[0.2167, 0.2231]`, giving *p*-values in `[0.8238, 0.8288]` at `df = 144`, bracketing reported `0.8272`. For `GPA` (`12.31 +/- 0.005` over `3.82 +/- 0.005`), feasible `|t|` spans `[3.2170, 3.2280]`, producing `p in [0.00154, 0.00160]` at `df = 144`, matching `0.0016`. Grid search over `(n1, n2)` against the four reported two-sample *t*-test *p*-values (`0.865`, `0.050`, `0.077`, `0.012`) yields total sample sizes clustered tightly around `N = 149` (for example `n1 = 78, n2 = 71`, yielding pooled `p = 0.863, 0.050, 0.077, 0.013`), directly matching `df_resid = N - 5 = 144`.

## Falsification Checks & Alternative Explanations

Before finalizing each clean verdict, we tested alternative explanations for minor numerical differences:

1. **Two-decimal coefficient rounding vs. *p*-value mismatch**: Direct division of printed `4.37 / 2.30` and `-0.42 / 1.91` at `df = 144` differs from the four-decimal Table 1 *p*-values by `0.000068` and `0.000936`. Both discrepancies vanish completely within +/-0.005 rounding of the unrounded estimates and SEs (for instance, `-0.418 / 1.912 = -0.2186` gives `p = 0.8273` at `df = 144`), confirming no reporting discrepancy.
2. **Inline equation graphic `41ueq6.jpg` vs. substantive numerical error**: Visual inspection of the S3 equation graphic `41ueq6.jpg` shows a copy-paste typesetting slip in the left-hand fraction, which prints `(72.0 - 59.8) / (100 - 59.8)` (the Section A treatment values from `41ueq5.jpg`) rather than `(67.0 - 59.3) / (100 - 59.3)`. Because the printed result `= 0.19` equals the exact Section B control normalized gain (`7.7 / 40.7 = 0.1892`), this represents a figure-typesetting slip rather than a mathematical miscalculation.
3. **Reference integrity check**: All 10 DOIs listed in the XML bibliography resolved cleanly against OpenAlex with `is_retracted = false` and matching titles.

## Limitations & Scope of Verdict

This audit is bounded strictly to the canonical PMC JATS XML (`PMC3940461`), linked equation graphics on PMC S3, and bibliographic metadata. Individual student-level pretest, posttest, GPA, and prior-grade microdata were not deposited with the article, so exact `(n1, n2)` counts, OLS standard errors, and potential collinearity diagnostics between GPA and prior biology grade (`r = 0.84`) could not be re-estimated from raw rows. Likewise, GRIM, GRIMMER, and SPRITE checks could not be applied to the reported section means and standard deviations because exact integer section sample sizes are unstated. Within the verifiable public surface, all audited statistical tests, regression parameters, editorial records, and cited DOIs reproduce cleanly.
