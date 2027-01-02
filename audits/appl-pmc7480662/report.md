# Luxembourg's reported age at minimum life satisfaction

## Target Work & Canonical Source Anchors

David G. Blanchflower examines age profiles of well-being in 145 countries in the Journal of Population Economics, volume 34, pages 575–624. This check concerns the [published article](https://doi.org/10.1007/s00148-020-00797-z), specifically [section 6.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7480662/#Sec12) and [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7480662/#Tab4). The source snapshot identifies the NCBI XML by version and SHA-256. Paragraph Par101 has a single table reference, to Tab4. The paragraph begins on page 604 and continues on page 606. The table appears on page 587.

## Audited Claims & Verbatim Quotes

After discussing the pooled equation and the cohort indicators in the second row, the author describes the range of country minima. Its lower endpoint is “29 for Luxembourg”. The unique Luxembourg row in Table 4 reports “39” under “Age minimum”. These are ages in years for the minimum of the fitted country curve.

The caption specifies four response levels for life satisfaction, Eurobarometer surveys in 2009–2019 and respondents younger than 70. Gender, marital status, labor force status and education enter as controls. The country estimation method in paragraph Par63 describes the same restrictions. There is one Luxembourg estimate among the 37 country rows. The two pooled rows are separate. The paragraph and the country row therefore identify the same outcome, population, period, specification and unit.

## Deterministic Forensic Verification

The matched comparison uses the two published ages directly. Both are printed to zero decimal places. Each permits half a year of rounding, for a combined allowance of one year. The absolute difference of ten years exceeds that allowance. Luxembourg has the unique lowest printed age, 39. Belgium is next at 41. The largest is 79. None of the 37 country rows yields 29 even after allowing for the printed precision of both coefficients.

A separate calculation checks the Luxembourg row. It contains 19,087 observations and coefficients of −0.01417 on age and 0.00018 on age squared. Equating the first derivative to zero gives 0.01417 divided by twice 0.00018, or 39.3611 years. The positive quadratic coefficient makes this point a minimum. The reported absolute t statistics of 5.86 and 6.56 both clear the author's threshold of 1.5.

![Luxembourg ages and the effect of rounding the coefficients](diagrams/luxembourg.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Holding the table fixed, a hypothetical value of 39 in the paragraph removes the numerical disagreement. This is a sensitivity test. The original quotation remains unchanged.

Allow each coefficient to vary independently by 0.000005 in either direction. The implied turning point ranges from 38.2838 to 40.5000 years. Even the earliest possible turning point is more than 8.78 years above 29.5. At age 29.5 the largest possible slope remains negative at −0.00325, so the curve is still declining throughout the age band that rounds to 29. Doubling the coefficient allowance yields a lower bound of 37.2632. These bounds describe reporting precision only.

## Falsification Checks & Alternative Explanations

Table 3 gives Luxembourg an age of 43 with 19,109 observations and omits the personal controls. Footnote 3 lists 37 in a separate cross-country summary. The neighboring reference to 2009–2018 occurs in the introduction to Table 5. The caption of Table 4 and the adjacent discussion of Figure 4 both specify a period ending in 2019. Table 5 uses the earlier 1973–2002 series and gives 40 for Luxembourg. There is no second Luxembourg estimate attached to the range in Par101.

For Montenegro, the other endpoint, 80 and 79 differ by exactly the allowed year. Either value is compatible with the printed coefficients. The pooled ages elsewhere in the paragraph raise a separate question because the methods also describe unrestricted pooled samples. The age restriction cannot be matched confidently for those pooled estimates. The inventory also records two unresolved within-row arithmetic questions for Denmark and Hungary in Table 3. They concern a different specification.

An earlier version offers a possible explanation. In [NBER Working Paper 26641, Table 1a](https://www.nber.org/system/files/working_papers/w26641/w26641.pdf#page=29), the Luxembourg age coefficient is −0.01042. With the same printed square coefficient of 0.00018 this gives 28.94 years. The [text of GLO Discussion Paper 530](https://www.econstor.eu/bitstream/10419/216108/1/GLO-DP-0530.pdf#page=16) gives 29 alongside a [Table 3b](https://www.econstor.eu/bitstream/10419/216108/1/GLO-DP-0530.pdf#page=33) showing 39. Equal sample counts cannot establish identical records or explain editorial changes. Carryover from an earlier draft remains inconclusive. The comparison used for the verdict requires only the two passages in the published article.

## Limitations & Scope of Verdict

The finding concerns how a single controlled estimate is described. The reported coefficients support the table entry. The underlying records, survey weights and inference procedure remain unverified. A refit could change the coefficients. Choices about clustered standard errors leave the vertex unchanged for fixed coefficients. The check cannot establish which manuscript edit produced the disagreement. The published international conclusion has not been re-estimated, and its sensitivity to this discrepancy remains unclear.
