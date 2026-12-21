# Audit Report: Perceived supports and evidence-based teaching in college STEM

- Work ID: `educ-pmc6456468`
- Track: `education-policy`
- DOI: `10.1186/s40594-019-0166-3`
- PMCID: `PMC6456468`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML for PMC6456468, retrieved from the NCBI efetch endpoint and recorded in the scaffold (SHA-256 `f47a87c594bb5149194c5af04bc29a953e58598ecf84a956d62652218179d059`). The article is a survey study of college science instructors who attended the Summer Institutes on Scientific Teaching between 2004 and 2014. The survey was sent to 1179 people and 728 responded. The analysis sample was restricted to instructors who taught college science courses and attended within the past five years, which gives N = 584 for the descriptive tables. The implementation measure is reported with N = 558. The two regression tables report N = 483 (Table 5) and N = 557 (Table 6). The article has six tables and two figures. No figure image was used for any value in this report.

## Audited Claims & Verbatim Quotes

Three significance tests were audited because they carry a printed test statistic, printed degrees of freedom, and a printed p-value:

1. A within-sample t test comparing the number of perceived supports with the number of perceived barriers, printed as t (489) = 23.12 with p < .001.
2. The Table 5 regression model, printed as F (2, 481) = 91.973 with p < .0001 and R 2 = 0.27 at N = 483.
3. The Table 6 regression model, printed as F (2, 555) = 104.278 with p < .0001 and R 2 = .27 at N = 557.

The implementation claim in the Results text states N = 558 and an average of 11.16 of 19 practices, which the article also expresses as 60%. This claim was recomputed in the deterministic section but is not a kernel check row. The Table 4 caption, "Percentage of faculty reporting having implemented each EBT practice," was checked against both candidate denominators.

## Deterministic Forensic Verification

Rows run through the kernel: 3 (three `nhst` rows). Rows sealed: 3. Each row passed. Printed values are the test statistics, degrees of freedom, and p bounds as the article prints them. Derived values are my recomputations.

For the t row, the kernel recomputes a two-tailed p-value of about 1.8e-80 from t = 23.12 with 489 degrees of freedom. The printed bound p < .001 holds. For the two F rows, the kernel recomputes p-values of about 1.5e-34 (F(2, 481) = 91.973) and 3.6e-39 (F(2, 555) = 104.278). Both printed bounds p < .0001 hold.

Manual recomputations that were not sealed:

- Table 4, 16 printed percentages at one decimal. At N = 558, six values have no integer count that rounds to the printed value: 75.2, 72.1, 70.7, 56.0 (two rows), and 54.6. Each misses its rounding bound by less than 0.05 point (derived: 75.2 by 0.019; 72.1 by 0.007; 70.7 by 0.039; 56.0 by 0.036; 54.6 by 0.009). All 16 values are reproduced at N = 584.
- Implementation share. The article states M = 11.16 of 19 practices and "60%". The derived share is 11.16 / 19 = 58.7%. The printed 60% has a rounding bound of 59.5 to 60.5, so the derived value misses that bound by 0.76 point. The mean is consistent with the integer count model (11.16 × 558 is about 6227.3, and 6227 / 558 rounds to 11.16). No kernel mode binds a percent-of-scale claim, so this row was not sealed.
- R-squared against F. For Table 5, F(2, 481) = 91.973 implies R 2 of about 0.2766, and with 480 degrees of freedom about 0.2770. Both round to 0.28, not the printed 0.27. For Table 6, F(2, 555) = 104.278 implies R 2 of about 0.2731, which matches the printed 0.27.
- Degrees of freedom against N. The printed residual degrees of freedom equal N minus 2 in both tables (481 at N = 483, and 555 at N = 557). A two-predictor model with an intercept gives N minus 3 (480 and 554). The pattern is consistent across both tables.
- Support and barrier shares. 15 of 30 supports is 50%, matching the text. The printed 21% barrier share corresponds to about 6.3 of 30 items, and the text rounds this to about 6 of 30. This is consistent with the printed figure.
- The effect size d = 1.33 cannot be recomputed from the printed values. The implied t-test sample of 490 gives d_z = t / sqrt(n) of about 1.04, but the article does not state which effect size formula it used.

Rows run in total: 3 kernel rows plus 6 manual recomputation rows. Rows sealed: 3. No row missed its kernel bound.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed tests are insensitive to the one-unit degrees-of-freedom offset noted above. Using 480 instead of 481 residual degrees of freedom for the Table 5 F test gives p of about 1.5e-34, and using 554 instead of 555 for the Table 6 F test gives p of about 3.7e-39 (derived with a standard F survival function). Both remain far below the printed bound. Decisions at the printed thresholds do not change under these alternatives.

For the implementation share, a printed 60% would require a mean between 11.305 and 11.495 practices (derived as 0.595 × 19 and 0.605 × 19). The printed mean of 11.16 falls outside that range. For the Table 4 percentages, the N = 584 denominator reproduces every printed value, so a single denominator change would account for the row-level misses. For the R-squared row, a printed 0.27 would be reproduced by an F value of about 88.8 at 480 degrees of freedom, a difference of about 3.2 from the printed 91.973. These values are derived and were not run through the kernel.

## Falsification Checks & Alternative Explanations

Benign alternatives considered for the rows not counted:

- The residual degrees of freedom are consistently N minus 2. An alternative convention, such as an intercept-free or differently counted model, would explain the offset. The article does not state its convention. The p-values are unchanged in decision, so this is recorded but not counted.
- The R-squared of 0.27 for Table 5 may be a truncated display of 0.277. This is a printed-truncation pattern and is recorded but not counted.
- The Table 4 values may have been computed on the larger N = 584 sample, while the implementation measure uses N = 558. Every Table 4 value is reproduced at N = 584, and the six values that fail at N = 558 each miss their bound by less than 0.05 point. These are recorded but not counted.
- The 60% implementation share may use a different mean or scale than the one printed. The derived share differs from the printed value by 0.76 point against the rounding bound. This is above the 0.2 point threshold for exclusion and is therefore the one row here that a reviewer should decide on. It was not sealed because no kernel mode binds a percent-of-scale claim. It is listed as an unsealed discrepancy: it is neither sealed as a finding nor included among the clean checks. The sentence itself frames the figure loosely ("around 11 of the 19 practices ... or 60%"), and 58.7% read as an approximate 60% is a plausible benign reading.
- The t-test effect size d = 1.33 cannot be reproduced from the printed statistics, and the article does not state its formula. This is recorded but not counted.

No retraction, expression of concern, or prior scrutiny was found by the precheck. The precheck reported zero retracted references and zero external checks, and the citation lookup returned HTTP 429 and was not completed.

## Limitations & Scope of Verdict

This verdict covers three printed significance tests, which were recomputed from their printed statistics and degrees of freedom, and it reflects the printed table arithmetic described above. The verdict does not assess sampling, survey design, measurement validity, the causal reading of the regression results, or the correlation summaries (for example, average support correlation r = 0.301 and barrier correlation r = 0.098), which cannot be recomputed from the printed values. Table 2 and Table 3 percentages were not recomputed, because their counts are not printed and integer percentages at N = 584 are largely attainable, so the test would not discriminate. The article's one supplement file was not read. Figure values were not read off any image. The degrees-of-freedom convention and the R-squared display were not resolved by the paper and are reported as open items. The 60% implementation share is an unsealed discrepancy that should be reviewed before any headline use.
