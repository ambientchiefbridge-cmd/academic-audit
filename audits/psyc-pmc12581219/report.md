# Audit Report: Evaluating correlates of healthy eating and dietary quality among older adults: a mixed methods approach to development and application of a new survey instrument.

- Work ID: `psyc-pmc12581219`
- Track: `psych-behavior`
- DOI: `10.3389/fpubh.2025.1661573`
- PMCID: `PMC12581219`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc12581219` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12581219&retmode=xml` (SHA-256: `a742046f0c93b8c8d9cbc1067502005af7d5f6050582ae9b9c96ef65ba563cdd`)

The paper describes the development of the COM-HE instrument, which measures capability, opportunity and motivation for healthy eating among community-dwelling adults aged 65 and older. Phase I used focus groups (n = 12) to revise the draft items. Phase II pilot-tested 34 revised items. The text states that 92 people were registered, 82 completed pilot testing, and 81 provided complete data and were analysed. The final instrument has 28 items. Validity work correlates subscales with each other (Tables 8 and 9) and with a dietary-quality score, REAP-S (Table 10). Participant characteristics appear in Table 2 and Phase II acceptability counts in Table 1.

The audit read the single canonical JATS XML anchor listed above. All ten tables and the Results text were taken from that source. No values were read from figure images. The Figure 4 counts were taken from the figure legend text in the XML.

## Audited Claims & Verbatim Quotes

The audited claims are the nine correlation rows of Table 10 and the two chi-square tests in Results 3.1. Each printed row was quoted with `desk.py quote` and verified against the canonical source. Short verbatim fragments:

- Motivation: "Motivation 0.379** 0.144 0.133 <0.001"
- Automatic motivation: "Automatic motivation 0.370** 0.137 0.126 <0.001"
- Opportunity: "Opportunity 0.247* 0.061 0.049 0.026"
- Social opportunity: "Social opportunity 0.233* 0.054 0.042 0.036"
- Reflective motivation: "Reflective motivation 0.189 0.036 0.024 0.090"
- Physical opportunity: "Physical opportunity 0.151 0.023 0.010 0.178"
- Capability: "Capability 0.069 0.005 -0.008 0.542"
- Physical capability: "Physical capability 0.060 0.004 -0.009 0.595"
- Psychological capability: "Psychological capability 0.076 0.006 -0.007 0.502"
- Education: "( χ 2 = 5.25, p = 0.263)"
- Employment: "(χ 2 = 6.24 p = 0.101)"

The Table 10 methods sentence reads that concurrent validity "was assessed using a series of multiple regression models to examine associations between the COM-HE variables and REAP-S scores." Its sample size is given as "A total of 81 study participants were included in analyses." The correlation tests use that n. The chi-square tests use the Table 2 counts.

![Mechanism diagram](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Rows run: 11 kernel checks. Rows sealed: 11. All 11 returned REPRODUCED_CLEAN.

Table 10, nine rows (nhst, test_type r, df = 79 from n = 81 minus 2 parameters). The point p is recomputed from the printed r. The range is the kernel's rounding interval for r at three decimals:

- Capability: r 0.069, printed p 0.542, point p 0.5405, range 0.5375 to 0.5434. Pass.
- Physical capability: r 0.060, printed p 0.595, point p 0.5947, range 0.5916 to 0.5977. Pass.
- Psychological capability: r 0.076, printed p 0.502, point p 0.5001, range 0.4973 to 0.5029. Pass.
- Opportunity: r 0.247, printed p 0.026, point p 0.0262, range 0.0259 to 0.0265. Pass.
- Physical opportunity: r 0.151, printed p 0.178, point p 0.1784, range 0.1770 to 0.1799. Pass.
- Social opportunity: r 0.233, printed p 0.036, point p 0.0363, range 0.0359 to 0.0367. Pass.
- Motivation: r 0.379, printed p below 0.001, point p 0.0005. Pass.
- Reflective motivation: r 0.189, printed p 0.090, point p 0.0911, range 0.0902 to 0.0919. Pass, at the edge.
- Automatic motivation: r 0.370, printed p below 0.001, point p 0.0007. Pass.

Table 2, two chi-square tests (contingency, uncorrected Pearson, with the two zero-count education rows removed before the test):

- Education, five nonzero rows by two columns: chi-square 5.2463 with df 4, p = 0.2629. Printed 5.25 and 0.263. Pass.
- Employment, four rows by two columns: chi-square 6.2372 with df 3, p = 0.1006. Printed 6.24 and 0.101. Pass.

Arithmetic checks that were not sealed, because no kernel check applies or the value is derived:

- R-squared equals r squared for all nine rows at three decimals. Adjusted R-squared equals 1 minus (1 minus R-squared) times 80/79 and matches each printed value: -0.0078, -0.0090, -0.0068, 0.0491, 0.0104, 0.0423, 0.1328, 0.0235, 0.1260.
- Six subscales jointly: printed r 0.409 gives R-squared 0.1673 (printed 0.167). Adjusted R-squared is 0.0995 (printed 0.099). F(6, 74) computed from the printed R-squared gives p = 0.0310, with a range of 0.0305 to 0.0316 across R-squared rounding. This F is derived, so it is not counted.
- Table 2 percentages: all printed cells reproduce at one decimal with denominators 81, 30 and 51. Total mean age from the group means is (30 x 75.83 + 51 x 72.20) / 81 = 73.54, as printed.
- Table 1: each of the six subscale blocks sums to 82, and all 24 printed percentages reproduce with denominator 82. With 81 as the denominator, 18 of 24 cells miss.
- Table 5: all six percentages reproduce with n = 81.
- Table 6: post-modification item counts sum to 28 and pre-modification counts to 34, matching the text.
- Table 7: eigenvalue totals equal 9, 9 and 10, the item counts, by identity.
- Tables 8 and 9: each star level matches a two-tailed t approximation at n = 81.
- Table 4: the skewness standard error for n = 81 is 0.267, printed as 0.27.

Discrepancies seen but not counted, as they fall within rounding bounds or concern wording:

- Table 1 uses a denominator of 82 while the analysis used 81. The text states both numbers. Not counted.
- Table 2 total SD 6.31. Pooled from the group SDs and means it is 6.30 at central values, and 6.297 to 6.310 across input rounding. The printed value is reached only near the upper edge. Not counted.
- Table 10 capability and reflective rows: the point p differs from the printed p (0.5405 against 0.542; 0.0911 against 0.090), but both printed values lie inside the kernel's rounding interval. These pass.
- Results text says the six subscales "explain 9.9% of the variance." That value is the adjusted R-squared (0.099). The unadjusted value is 0.167. This is a wording issue.
- Age is tested as chi-square 9.02, p = 0.061. No age categories or test are named, so this cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

The kernel tolerance for a three-decimal p is a half-unit of 0.0005. A row is flagged only when no value within the stated rounding interval of r reproduces the printed p to that half-unit. The r that gives exactly the printed p is 0.0687 for capability (printed 0.069) and 0.1896 for reflective motivation (printed 0.189). The reflective row therefore reproduces only at the upper edge of the r interval, where the p is 0.0902.

Sensitivity to the denominator: the text states 81 analysed participants, so df 79 is used. If n = 82 (df 80) were used instead, the opportunity p would be 0.0253, outside the printed 0.026, and the opportunity row would not reproduce. The printed values therefore agree with n = 81 and not with 82.

For the chi-square tests, the printed p values reproduce with df 4 (education) and df 3 (employment), which correspond to the five nonzero education rows and the four employment rows. Both tests use uncorrected Pearson statistics because the Yates correction applies only to two-by-two tables.

## Falsification Checks & Alternative Explanations

Each sealed check carries the methods quote required for a REPRODUCED_CLEAN verdict. For the correlation rows, the methods quote is the sentence stating that concurrent validity was assessed with multiple regression models. For the chi-square rows, it is the sentence stating that descriptive and inferential statistics were used.

Alternatives considered:

- Denominator: the text rules out n = 82 for Table 10, as shown above. Table 1 uses 82, which the text also states as the completers count. The chi-square rows use n = 81.
- Multiple comparisons: no correction is stated, and the printed p values are unadjusted. Under a Bonferroni correction across the nine correlation rows, the threshold would be 0.05 divided by 9, which is 0.0056. The opportunity row (0.026) and the social-opportunity row (0.036) would not reach it. This concerns interpretation of the inference and is not a reproduction question.
- Tailedness: the kernel uses two-tailed p values. The printed significance stars agree with two-tailed p values at the stated levels.
- Chi-square variant: the two zero-count education rows were removed before testing. Dropping rows with zero totals is a standard choice, but the paper does not state it. With the rows removed, the uncorrected statistic and df reproduce the printed values.
- Test assumptions: 6 of 10 expected counts in the education table are below 5, with a smallest expected count of 0.37. The employment table has 5 of 8 expected counts below 5, with a smallest of 0.74. The Pearson approximation is weak for these tables. No exact Freeman-Halton test was computed, so the chi-square p values are reported as printed and not as exact.
- Spearman versus Pearson: Table 8 and 9 use Spearman correlations, and Table 10 uses regression-based correlations. This audit recomputed only the Table 10 values, which follow the regression t relation with df = n - 2.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers eleven kernel checks: nine correlation p values in Table 10 and two chi-square p values in Table 2. It states that these printed values agree with the printed r or counts and with n = 81, under two-tailed and uncorrected tests. It does not evaluate the instrument's validity, the item-level data, the reliability coefficients, the principal component analyses, the Spearman correlations, the age test, or the analysis choices made by the authors.

The Supplementary Appendix was not retrieved in this run, so the instrument text and any supplementary tables were not analysed. Item-level responses are not published, so Cronbach's alpha, ICC, the eigenvalue decomposition and the means and SDs in Table 4 cannot be recomputed from printed values. Derived quantities (adjusted R-squared, the six-subscale F-based p, Spearman star levels, pooled SD) are reported as derived and are not counted as checks.

The Table 1 and Table 2 discrepancies listed above are recorded for transparency and are not treated as findings. The verdict does not depend on them.
