# Audit Report: Mental health toll from the coronavirus: Social media usage reveals Wuhan residents' depression and secondary trauma in the COVID-19 outbreak.

- Work ID: `psyc-pmc7428783`
- Track: `psych-behavior`
- DOI: `10.1016/j.chb.2020.106524`
- Journal: Computers in Human Behavior (2021)

## Target Work & Canonical Source Anchors

- `pmc_pmc7428783` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7428783&retmode=xml` (cached as `PMC7428783_fullText.xml`)

The study is a one-time online survey of 320 Wuhan residents conducted during the early COVID-19 outbreak, measuring social media use, depression, secondary trauma, and social support. The paper reports three tables: Table 1 gives sample demographics, Table 2 gives regressions of social media exposure and health behavior change on three support types, and Table 3 gives regressions of depression and secondary trauma on demographics. Two factorial ANOVAs are reported in the results text. Precheck found three tables, five figures, no retractions, and no public scrutiny records. The cached source contains no supplement file.

## Audited Claims & Verbatim Quotes

The sample size is stated as: "This study analyzed how Wuhan residents ( N = 320) processed health information on social media". The Table 1 caption reads "The sample demographics ( N = 320)". The Table 1 rows are quoted through `desk.py quote` on the first percentage of each block, for example "18-29 45 14.063 30-45 127 39.688" for the age block and "Male 118 36.875" for the gender block.

The ANOVA results are quoted verbatim: "F (2, 268) = 5.596, p < .01", "F (6, 268) = 3.644, p < .01", "F (2, 282) = 6.414, p < .01", and "F (4, 282) = 1.696, p = .151". The methods sentences used for these checks are "Then a 4 (four levels of depression) x 3 (three levels of social media usage) between groups factorial ANOVA was also conducted" and "between groups factorial ANOVA was conducted with categorical constructs of secondary trauma and social media usage as between-groups factors".

## Deterministic Forensic Verification

Substantive checks run: 6 `supplement_conservation` denominator checks on the Table 1 blocks and 4 `nhst` checks on the text F statistics. All 10 were sealed as REPRODUCED_CLEAN.

The six Table 1 blocks are age (6 categories including Missing), gender (2), education (5), job status (4), perceived income (5), and known death case (5). Each block sums exactly to the printed N of 320, so the declared missing or excluded count is 0. Every sibling block was run and none failed. All 42 printed percentages in Table 1 were also recomputed outside the kernel; each reproduces at the printed three decimals. The largest deviation is 0.0005 points, which occurs at exact half-unit boundaries such as 45/320 = 14.0625, printed 14.063. These rows round half up and are within tolerance.

The four F statistics were checked with `nhst` on the printed F, the two degrees of freedom and the printed p. Recomputed p values are 0.00416 for F(2, 268) = 5.596, 0.00171 for F(6, 268) = 3.644, 0.00189 for F(2, 282) = 6.414, and 0.1510 for F(4, 282) = 1.696. Each matches its printed p at the printed precision. The error degrees of freedom are consistent with the sample sizes: 268 plus 11 model df plus one gives the 280 of Table 3 depression, and 282 plus 8 plus one gives the 291 of Table 3 secondary trauma.

Rows run: 10 kernel checks (6 supplement conservation, 4 NHST). Rows sealed: 10. Regression rows in Tables 2 and 3 were not run as kernel checks because they print no t-value or confidence interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The partitions were tested for an alternative denominator. Each block reconciles to 320 with no exclusion, so no alternative denominator was needed. For integer counts the kernel half-unit is 0.5, and a partition flags only when the derived and printed totals differ by more than twice that, which is more than one count. The observed difference is zero in all six blocks. For the F statistics, the p-value sensitivity to the printed rounding of F was not evaluated separately, since the recomputed p values match the printed values at the printed precision for all four.

Printed values are the counts, percentages, F statistics, degrees of freedom and p values. Derived values are the sums, the recomputed percentages and the recomputed p values. No value in this audit was read off a figure image.

Star levels were compared with the ratios of printed B to SE, which are derived values. The social media exposure emotional support row (B 0.150, SE 0.054, ratio 2.78, p = 0.006) matches its two-star level. Table 3 secondary trauma age (B -0.009, SE 0.004, ratio -2.25) has a two-star level that is consistent only at the upper rounding bound: at |t| = 2.71 the two-tailed p is 0.007, while two stars need p below 0.01 only at |t| of at least 2.58 at the extreme of the bounds. Table 3 depression death (B 0.160, SE 0.048, ratio 3.33) has a three-star level that holds only for part of the rounding bounds (|t| from 3.20 to 3.47). These are not counted.

## Falsification Checks & Alternative Explanations

The Table 2 F statistics were tested against the printed R-squared. With R-squared of 0.478 (social media exposure, stated n = 299), the F of 88.401 is reproduced only at a sample size of about 294, not 299. For health behavior change (R-squared of 0.58, stated n = 321), the F of 141.581 is reproduced at about 311 to 312, not 321. The error degrees of freedom are not printed, and the adjusted R-squared values are consistent with the stated sample sizes, so the F mismatch disappears under another denominator. It is recorded here and not counted.

The Table 2 peer support B for health behavior change is printed as 90.515. Its SE is 0.058 and its beta is 0.475, and the other cells in the column are between 0.16 and 0.72. The value is recorded as a single-cell typographic discrepancy that the other cells contradict, and it is not counted.

The two F statistics printed as "p < .000" (F(3, 268) = 530.649 and F(2, 282) = 122.177) are a printed-truncation pattern. The recomputed p values are about 2e-112 and 6e-39, both below the 0.0005 bound that the truncated print implies. The kernel flagged these as minor drift; they are not counted.

Alternative explanations for the Table 1 partitions were considered. If the Missing rows of the age block were excluded from the partition, the remaining rows would sum to 315, not 320. They sum to 320 with those rows included, so the printed partitions are internally consistent.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the 6 Table 1 denominator partitions and 4 text F statistics. It does not cover the coefficients, standard errors or star levels in Tables 2 and 3, which print no t-values or confidence intervals and so could not be tested with a kernel. It does not cover the prevalence percentages in the text (19.2% and 20.3%), whose scale cut-offs are not printed in the text reviewed. The 2020 public record checks are not part of this bundle, because precheck found no prior scrutiny for this paper. The scope is limited to the cached JATS source for PMC7428783, with no supplement available.
