# Audit Report: Preparing Biology Graduate Teaching Assistants for Their Roles as Instructors: An Assessment of Institutional Approaches

- Work ID: `educ-pmc4710389`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-11-0196`
- PMCID: `PMC4710389`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The target is a 2015 survey article in CBE Life Sciences Education on professional development (PD) for biology graduate teaching assistants (GTAs). It reports 85 responses (63 faculty, 22 staff) from 71 institutions, collected in late 2013 by an online survey. The article prints two tables: Table 1, the most prevalent answers to the question of what respondents would change (header N = 78 comments), and Table 2, the share of institutions with each PD type, set beside the 1997 national survey of Rushin et al. (N = 153). The regression in the Results has N = 49 respondents with all three predictors.

Canonical source anchor:

- `pmc_pmc4710389` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4710389&retmode=xml` (SHA-256: `8ea3a446643f23cfcad2637c9cac006c6804288560c9f8c6a3e52df1d34c16c1`)

The Supplemental Materials (the full survey instrument) were not retrieved. Figures 1 to 5 are graphics; figure values were not used as inputs. The review timeline in the cached metadata records publication on 2015-09-03.

## Audited Claims & Verbatim Quotes

Regression results (Results, factors correlated with satisfaction): "(β = 0.67 ± 0.22; t = 2.982, p = 0.001)" for PD breadth; "(β = 0.002 ± 0.015; t = 0.162, p = 0.44)" for PD hours; "(β = 0.15 ± 0.25; t = 0.615, p = 0.27)" for feedback. The plus-minus value is read as the standard error, because each printed t equals the coefficient divided by that value within rounding.

Chi-square (Results): "(chi-square = 37.9, df = 15, p < 0.001)" for the association between satisfaction and institutional support.

Table 2 rows: "No training 49% 4%", "Faculty mentoring 7% 0%", "Pre-academic year workshop 22% 92%", "Required seminar 14% 4% (in-semester PD only)", "Formal course 8% 4% for both categories", under the column headers "Rushin et al. (N = 153)" and "Schussler et al. (N = 71)".

Constant 100: "ranged from 0 to 100 h" (Results), used only to convert a printed percentage to a proportion.

Methods passages used as falsification anchors: the regression model is a proportional-odds model with a coefficient for each predictor; the polychoric correlation is a second analysis of the same satisfaction and support ratings; institutional responses were compiled to one answer per institution (11 institutions with several respondents); and the 1997 comparison was re-binned into the 1997 categories.

## Deterministic Forensic Verification

Sealed checks: 15. Eleven are REPRODUCED_CLEAN and four are ARITHMETIC_IMPOSSIBILITY findings on printed percentages. Substantive checks among the REPRODUCED_CLEAN group: 4, namely three regression t statistics (breadth, hours, feedback) and one chi-square test. Seven GRIM-type percentage checks on Table 2 are also sealed; each uses the column n from the table header and the printed percentage, with the constant 100 from the Results passage.

Regression: the printed beta divided by the printed SE gives t values of 3.045 (derived) for breadth, 0.133 for hours and 0.600 for feedback. Rounding bounds of the printed two or three decimals give t ranges of 2.956 to 3.140, 0.097 to 0.172 and 0.569 to 0.633 (all derived). The printed t values 2.982, 0.162 and 0.615 lie inside those ranges.

Chi-square: the upper-tail p for chi-square 37.9 with 15 degrees of freedom is 0.00093 (derived), which satisfies the printed bound p < 0.001.

Table 2, GRIM at integer precision: the Schussler column (n = 71) gives 4% as 3 of 71 (4.23%), 92% as 65 of 71 (91.55%), and the two other 4% rows as 3 of 71. The Rushin column (n = 153) gives 49% as 75 of 153 (49.02%), 7% as 11 of 153 (7.19%), 22% as 34 of 153 (22.22%), 14% as 21 of 153 (13.73%) and 8% as 12 of 153 (7.84%). Each printed value rounds from a whole count. The 0% row (Schussler, faculty mentoring) is trivially reproduced by a count of zero and was not sealed. The two further Schussler 4% rows (required seminar, formal course) are identical comparisons to the sealed no-training row, so only one was sealed; all three reproduce as 3 of 71.

Run totals, counted from the sealed bundle after the last change: printed percentages run through GRIM-type feasibility across the text and tables = 64, reproduced = 60, not reproduced = 4 (all four now sealed as findings: chk-grim-t1-pedagogy-39pct, chk-grim-demog-37pct-n85, chk-grim-topics-77pct-n85 and chk-grim-institutions-12pct-n71). Table 2 rows run = 10, reproduced = 10, sealed = 7 (two identical 4% rows and the 0% row were not sealed as separate comparisons). Regression coefficients run = 3, reproduced = 3, sealed = 3. Chi-square run = 1, reproduced = 1, sealed = 1. The abstract's 96% (68 of 71) and the Results' 88% (75 of 85) were also checked and reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain from printed values to the sealed checks. Each regression check tests whether the printed t equals the printed coefficient over the printed SE within rounding. The chi-square check tests the stated upper-tail p. The Table 2 checks test whether each printed percentage equals some whole count over the column n.

Sensitivity to the test tail: the three printed p values are not reproduced by two-tailed references. Two-tailed normal p values are 0.0029, 0.872 and 0.539 (derived), which would print as 0.003, 0.87 and 0.54. One-tailed normal p values are 0.0014, 0.436 and 0.269 (derived), which print as 0.001, 0.44 and 0.27. With a t reference, residual df are not printed; at df 44 to 46 the one-tailed values are 0.0023, 0.436 and 0.271 (derived). The breadth p of 0.001 therefore matches a one-tailed normal reference only. The paper does not state its tails, so these p values are not sealed in this bundle (see the falsification section).

Sensitivity to the percentage base: for each percentage that fails at its printed n, the smallest base that reproduces it was recomputed (derived). Those bases are 84, 77 and 69, and the respondent base of 85 reproduces the 39% and 12% values. The paper does not state which base applies to each row. Each failure is nevertheless sealed against the base the paper prints for it, and the alternative bases are recorded in the counterfactual summaries.

## Falsification Checks & Alternative Explanations

Four printed percentages do not reproduce from the base the paper states, and each is sealed as a finding (ARITHMETIC_IMPOSSIBILITY, tier3_minor_rounding, headline_finding_impact does_not_affect_headline). Each is stated with the printed value, the stated base and the nearest whole counts.

1. Table 1 row, additional training on pedagogy, printed as 39 per cent of respondents on a header base of N = 78: 30 of 78 gives 38.46 per cent and 31 of 78 gives 39.74 per cent, so no whole count reproduces 39. The value reproduces on a base of 85 (33 of 85 = 38.82 per cent) or 77 (30 of 77 = 38.96 per cent). The two other Table 1 rows (9 and 10 per cent) reproduce on 78, so the row base is not the same as the rest of the table.
2. Demographics, 37 per cent of respondents focused on both introductory and upper-level courses, on a base of N = 85: 31 of 85 gives 36.47 per cent, which rounds to 36, and 32 of 85 gives 37.65 per cent. The value reproduces on 84 (31 of 84 = 36.90 per cent) or 81 (30 of 81 = 37.04 per cent). The paper states no item-level missing count for this item. Its Figure 4 reports 80 and 82 answers for two other questions, so skipped items are possible here as well.
3. Results, PD topics covered, 77 per cent for teaching techniques, on a base of N = 85: 65 of 85 gives 76.47 per cent and 66 of 85 gives 77.65 per cent. The value reproduces on 84 (65 of 84 = 77.38 per cent), but 91 per cent for teaching policies, in the same list, does not reproduce on 84. A base of 80 would fit all four topics in the list. The paper does not print that base, and the other three topics also fit 85.
4. Results, presemester PD, 12 per cent of responding institutions with no mandatory presemester orientation, on an institution base of N = 71: 8 of 71 gives 11.27 per cent and 9 of 71 gives 12.68 per cent. The value reproduces on the 85-respondent base (10 of 85 = 11.76 per cent), not on the institution base. Table 2 also disagrees with it: 92 per cent of the 71 institutions (65) had a presemester workshop, which leaves 6 (8 per cent) without one. The Results give 88 per cent of respondents with mandatory presemester PD, and 12 per cent is the complement of that figure. The sentence therefore appears to label a respondent percentage as an institution percentage.

Each sealed check records the alternative bases in its counterfactual summary. The kernel does not choose among bases; the mismatch between the printed value and the stated base is what is sealed. The conversion constant 100 in these checks comes from the hours sentence ("ranged from 0 to 100 h"). That passage is incidental to the survey. Its only role is to supply the numeral 100 for the percent-to-proportion conversion, and it makes no claim about the paper's results.

One item is left unsealed: the three regression p values (0.001, 0.44 and 0.27). The paper does not state whether its tests are one- or two-tailed. One-tailed normal references reproduce all three printed values, and two-tailed references do not, as the sensitivity section shows. The residual degrees of freedom are not printed, so a t-reference test cannot be fixed without assuming a value. The item is therefore reported as inconclusive and is not sealed. It is the only unsealed item in the bundle.


## Limitations & Scope of Verdict

The overall verdict is FINDING_CONFIRMED because four printed percentages fail at their printed base. The eleven REPRODUCED_CLEAN checks include four statistical tests (three regression t statistics and one chi-square test); the other seven percentage checks test whether printed integer percentages match whole counts at the printed n, and they do not test the survey's sampling, response rate or representativeness.

The verdict does not assess the regression's model specification, the proportional-odds assumptions, the choice of predictors, or the AIC model comparison, because the model's residual degrees of freedom and the model terms beyond the three coefficients are not printed. The Supplemental Materials and the full survey instrument were not retrieved, so item wording and response options are not checked. Figure values were not read as inputs. The one unsealed item is listed above and does not contribute to the verdict; the four sealed findings are recorded with headline_finding_impact does_not_affect_headline.
