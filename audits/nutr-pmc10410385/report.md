# Audit Report: Body size over the adult life course and the risk of colorectal cancer among postmenopausal women.

- Work ID: `nutr-pmc10410385`
- Track: `nutrition-epi`
- DOI: `10.1017/s1368980023000988`
- PMCID: `PMC10410385`
- Journal: Public health nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc10410385` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10410385&retmode=xml` (SHA-256: `cb882f3cf546082a957b084107995757e308b71a2470d3f8bde760c313bf8c2a`)

The paper reports a prospective cohort analysis from the Women's Health Initiative Observational Study. The analytic sample is 79,034 postmenopausal women, with 1514 incident colorectal cancer (CRC) cases reported in the text and in Table 1 over an average of 15.8 years of follow-up. Exposures are BMI at ages 18, 35, 50 and at baseline, BMI trajectories, weight change from 18 to 50, and waist circumference. Hazard ratios come from Cox proportional hazards models. The printed sample counts in the main text reconcile: 93,676 women screened, less 10,197 with prior cancer, 421 without follow-up and 4,024 without main-exposure data, leaves 79,034. The missing-exposure subcounts (1326, 1445, 507, 255, 188, 303) sum to 4,024. The supplementary tables cited in the text (Supplementary Tables 2, 3 and 5) are not present in the cached full text and were not checked.

## Audited Claims & Verbatim Quotes

Table 1 reports two-sample comparisons of baseline characteristics between non-cases and cases. One verbatim row is "Age at baseline * 63·49 7·34 65·67 6·94 < 0·01", where the printed p-value marker is below 0·01. Table 3 reports Cox hazard ratios by BMI trajectory group. One verbatim row is "Group 2 Normal to overweight 382/19 519 1·10 0·95, 1·27 0·20", and the text states that progressing from normal BMI to overweight was "not significantly associated with CRC risk". The main-text hazard ratios (for example, obesity at age 18, HR 1·58, 95 % CI 1·02, 2·44) match the multivariable column of Table 2.

The audited claims are the printed p-value statements in Table 1 (three rows) and Table 3 (three groups). Each was recomputed from printed summary statistics. Printed values are the means, standard deviations, sample sizes, hazard ratios, confidence intervals and p-values. Derived values are the t statistics, Wald z statistics and recomputed p-values described below. No value was read off a figure image.

## Deterministic Forensic Verification

Six substantive checks were sealed. Each is an nhst check with a printed p-value marker.

1. Table 1, age at baseline. Printed: non-cases 63.49 (SD 7.34), n = 77,520; cases 65.67 (SD 6.94), n = 1,514; p < 0.01. Derived: Welch t = 12.091 (df about 1580), two-sided p far below 0.01.
2. Table 1, BMI at age 18. Printed: 20.82 (2.68) vs 21.01 (2.67); p < 0.01. Derived: Welch t = 2.742 (df about 1573), p = 0.0061.
3. Table 1, waist circumference at baseline. Printed: 84.08 (12.80) vs 86.71 (13.10); p < 0.01. Derived: Welch t = 7.740 (df about 1570), p far below 0.01.
4. Table 3, Group 1 (normal to obesity). Printed: HR 1.29, 95 % CI 1.09 to 1.53, p < 0.01. Derived: log HR 0.2546, standard error from the CI 0.0865, Wald z = 2.944, p = 0.0032.
5. Table 3, Group 2 (normal to overweight). Printed: HR 1.10, 95 % CI 0.95 to 1.27, p = 0.20. Derived: log HR 0.0953, standard error 0.0741, Wald z = 1.287, p = 0.198, which rounds to the printed 0.20.
6. Table 3, Group 4 (borderline overweight to obesity). Printed: HR 1.37, 95 % CI 1.13 to 1.68, p < 0.01. Derived: Wald z = 3.112, p = 0.0019.

Rounding bounds were computed over the half-unit box of every printed input (means and SDs at 0.005, hazard ratios and interval limits at 0.005). For check 1 the t range is 12.027 to 12.155. For check 2 the t range is 2.593 to 2.892 and the p range is 0.0038 to 0.0095, so p < 0.01 holds across the whole box. For check 3 the t range is 7.708 to 7.772. For check 4 the p range is 0.0022 to 0.0046. For check 5 the p range is 0.164 to 0.235, which contains the printed 0.20. For check 6 the p range is 0.0013 to 0.0025. All six checks reproduce.

Method variants were examined. The footnote says "Two-sample t test" but does not state whether the variance is pooled. The Welch variant is used above. The pooled variant gives t = 2.732 for BMI at age 18 (p = 0.0063), t = 11.457 for age at baseline, and t = 7.914 for waist circumference, all still p < 0.01. For BMI at baseline (26.97 vs 27.63, SDs 12.80 and 5.58), the Welch variant gives p < 0.001 while the pooled variant gives t = 2.003 (p about 0.045). The printed p < 0.01 is reproduced by the Welch variant only. That row was not used as a check, and the methods text does not say which variant was used.

The Wald z statistics for Table 3 are derived from the printed confidence intervals on the log scale. The paper does not state its Wald test explicitly; the printed p-values match this derivation for the three groups used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a two-sided test at the 0.01 level, the t or z statistic must reach about 2.58 (normal approximation 2.576). The smallest t in the rounding box for check 2 is 2.593, which is above that threshold, so the printed p < 0.01 cannot be overturned by rounding of the printed inputs. Checks 1, 3, 4 and 6 have larger statistics. For check 5, a p-value of 0.20 corresponds to |z| of about 1.28, and the derived 1.287 sits inside that band.

Several discrepancies were seen but are not counted as findings, because each disappears under a plausible alternative reading or does not change a significance decision. They are listed here for the record.

- Case count. Table 1 and the text report 1514 cases. Tables 2 and 3 report 1511 cases over the same denominator of 79,034. The case-column percentages in Table 1 (87.23, 7.35, 1.92, 0.20, 2.12, 1.19 for race) reproduce as k/N only with N = 1511, not N = 1514. The non-case percentages reproduce with N = 77,520. A three-case difference consistent with complete-case exclusion for covariates is plausible, but the paper does not state it.
- Table 3, Group 3. Printed HR 1.14 (0.98 to 1.32), p = 0.09. Derived point p = 0.085, rounding box 0.066 to 0.106. The printed value is inside the box and the significance decision is unchanged.
- Table 1, height at baseline. Printed p = 0.04; derived Welch point p = 0.034. The significance decision at 0.05 is unchanged.
- Sensitivity wording. The text says the association for BMI at age 18 in obesity was "slightly diminished" (HR 1·43, 95 % CI 0·89, 2·32) in the analysis excluding the first two years. That is a different analysis from the main Table 2 estimate (HR 1.58), so it was not compared with it. The text also says the percentage change in effect size is "less than 10 %". On the hazard-ratio scale 1.58 to 1.43 is 9.5 %; on the log-hazard scale the change is about 22 %. The statement depends on the scale used.
- Formatting. Table 2 prints two underweight HRs at age 50 as 1·005 and 1·004, which is three decimals where other rows use two.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the case-count difference is complete-case exclusion of three cases with missing covariates. The paper does not disclose this, so it is recorded as an unexplained mismatch rather than a finding. Denominator mismatches that disappear under 1511 cases are not findings under the audit rules.

A second alternative is that the Table 1 p-values come from a different test variant. The Welch variant reproduces every printed p-value in the checks above, and the pooled variant reproduces the three checks that were not sensitive to variance. The one row where the two variants disagree (BMI at baseline) was excluded from the counted checks.

A third alternative is that the Table 3 p-values come from a likelihood-ratio or score test rather than Wald. The methods text names Cox regression without naming the test; the derived Wald values match the printed p-values for three groups, which is consistent with a Wald test but does not rule out other tests. No counted check depends on which test was used beyond that match.

The sensitivity analysis excluding the first two years of follow-up is described in the text and was not recomputed, because its supplementary tables were not available in the cached text.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for six recomputable significance statements: three Table 1 baseline t-tests and three Table 3 hazard-ratio p-values. It does not cover the Cox model estimates themselves, which cannot be recomputed without individual-level WHI data. It does not cover Table 2 p-values, which are not printed, or the supplementary tables, which were not in the cached text. The checks rely on printed summary statistics, on the sample sizes printed in the tables, and on a Wald approximation for the Table 3 z statistics. The case-count discrepancy between Table 1 and Tables 2 and 3 is reported above as a discrepancy and is not a finding of this audit.
