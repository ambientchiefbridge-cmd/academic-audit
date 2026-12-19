# Audit Report: Association of tobacco product use with chronic obstructive pulmonary disease (COPD) prevalence and incidence in Waves 1 through 5 (2013-2019) of the Population Assessment of Tobacco and Health (PATH) Study.

- Work ID: `nutr-pmc9526897`
- Track: `nutrition-epi`
- DOI: `10.1186/s12931-022-02197-1`
- PMCID: `PMC9526897`
- Journal: Respiratory research

## Target Work & Canonical Source Anchors

- `pmc_pmc9526897` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9526897&retmode=xml` (SHA-256: `f8bbbc4a1db2748c23b6da526383ea14958c65ac286b62dd593ac39ca379446e`)

The paper is a 2022 cross-sectional and incidence analysis of US adults aged 40 and older in PATH Wave 1 (2013-2014). The Table 1 analytic sample is 13,752 unweighted adults, of whom 1,506 reported a COPD diagnosis (7.7 percent weighted prevalence). Incidence analyses in Waves 2 to 5 use 6,945 eligible adults, and the unadjusted incidence models in Table 4 use 6,475. The audit used the JATS XML cached from PMC. Tables 1 to 4 were parsed from that XML. Figures were not used for any value. A Crossref notice dated 8 March 2025 is recorded under prior scrutiny; it concerns the competing-interests statement and does not change any statistic audited here.

## Audited Claims & Verbatim Quotes

The Results text states: "When compared to exclusive past 30-day cigarette use, never users (fully adjusted model RR = 0.33, CI [0.26–0.42]), former users (RR = 0.57, CI [0.47, 0.70]), and cigar users (RR = 0.46, CI [0.28, 0.76]) had lower COPD prevalence." Each of these three fully adjusted values is printed in the cigarette-reference block of Table 3. The audit tested the cigar and never-use rows as sealed checks (checks chk-2 and chk-3 in proof.json).

The Results text also states "W1 COPD prevalence was 7.7%", which matches the Table 1 total row (1,506 participants, 7.7 percent).

Table 3 and Table 4 print risk ratios (RR) with 95 percent confidence intervals for twelve mutually exclusive tobacco-use categories, in two reference panels and three adjustment levels (unadjusted, pack-years adjusted, and fully adjusted). The seven sealed checks take their numbers from these rows, with locators in the Tab3 and Tab4 table-wrap elements.

## Deterministic Forensic Verification

Scope of the run. The risk-ratio tables contain 96 printed rows: Table 3 has 48 (8 exposures, 2 reference panels, 3 adjustment levels) and Table 4 has 48 in the same layout. Each row was tested for log-scale midpoint symmetry with the kernel's bounds. The kernel check is `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, with `ratio_kind` RR and two-decimal rounding. Each printed ratio was compared with the geometric midpoint of its printed interval, with each interval endpoint allowed half a unit in the second decimal. All 96 rows fall inside those bounds in my sweep. Seven rows were written into proof.json as sealed checks (chk-1 to chk-7). The other 89 rows passed the same arithmetic and are not counted as sealed checks.

Derived values, not counted as checks. For the 32 unadjusted rows of the two cigarette-reference panels and the two never-reference panels, the printed RR was compared with the ratio of printed weighted prevalences (the numerator prevalence over the reference prevalence). Rounding bounds were taken from the one-decimal prevalences. All 32 rows fall inside the bounds. The printed significance stars also agree with the p-values implied by the printed intervals for every row. These results are computed from printed values and are reported here, not sealed.

Near-threshold rows. Four rows sit close to a significance boundary and are listed for reference. In Table 4, the never-reference e-cigarette unadjusted row (RR 2.49, interval 1.00 to 6.19) implies p about 0.050. In Table 3, the never-reference e-cigarette pack-years row (RR 1.68, interval 1.02 to 2.77) implies p about 0.042. In Table 3, the cigarette-reference smokeless pack-years row (RR 0.49, interval 0.26 to 0.94) implies p about 0.030. In Table 4, the cigarette-reference cigar pack-years row (RR 0.42, interval 0.20 to 0.88) implies p about 0.022. All four printed stars match these implied p-values.

Discrepancies seen but not counted. The Results text gives mean cigarette pack-years among ever users as 14.3, while Table 1 prints 14.2. The difference is 0.1 and is not counted. The Table 2 unweighted COPD count of 1,699 (any of chronic bronchitis, emphysema or COPD) differs from the Table 1 count of 1,506; the Table 2 footnote attributes this to retaining the other-respiratory-disease group, so it is not counted.

Verdict: REPRODUCED_CLEAN, on seven sealed checks with at least two substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mechanism. A log-scale Wald interval is symmetric about the estimate on the log scale, so the geometric mean of its endpoints should equal the printed ratio. Rounding of the endpoints to two decimals shifts that midpoint slightly. For the never-use, unadjusted row (RR 0.19, interval 0.15 to 0.24), the midpoint is 0.1897 and the allowed range is 0.1846 to 0.1949. The printed 0.19 lies inside that range. A printed value outside the range would have failed the check. Every sealed row lies inside its range with room to spare.

Sensitivity to the prevalence rounding. For the unadjusted never-use row the printed prevalences are 3.2 and 16.7 percent, each with a rounding half-width of 0.05. The ratio 3.2 over 16.7 is 0.1916, and its bounds are 0.1881 to 0.1952. The printed RR of 0.19 is inside those bounds. The same method puts every unadjusted row inside its bounds.

No counterfactual value is needed to reproduce a printed figure, because every tested printed value already reproduces within its bounds.

## Falsification Checks & Alternative Explanations

Alternative 1: the intervals were not computed on the log scale. If the authors had used a different interval method, asymmetry would appear. The methods footnote (quoted in each check as `methods_quote`) states that risk ratios are adjusted for cigarette pack-years, and it does not name the interval method. No row showed asymmetry beyond rounding, so the check does not need a different method to pass.

Alternative 2: survey weights change the prevalences but not the interval arithmetic. The midpoint check uses only the printed interval and the printed ratio, so weighting does not change its result. The prevalence-ratio comparison uses printed weighted prevalences from the same column set, so it is internally consistent.

Alternative 3: the denominators differ across tables. The unadjusted Table 3 denominator is 12,838, the pack-years denominator is 12,343, and the fully adjusted denominator is 11,822. These are different analytic samples. The midpoint check does not use the denominators, so the difference does not affect any sealed result.

Alternative 4: the correction notice changes a number. The Crossref notice dated 8 March 2025 adds a competing-interests declaration. It does not, on the evidence in the cached text, correct any table value. The cached article text does not contain the added declaration, and this audit does not evaluate the relationship it describes.

## Limitations & Scope of Verdict

The verdict covers the printed risk-ratio arithmetic that the kernel can test in the sealed rows. It does not cover the regression models, the covariate definitions, the survey design or the replication of the weights, because no microdata or analysis code were available. Only seven of the 96 risk-ratio rows are sealed. The other 89 passed the same arithmetic in a sweep, and the 32 derived prevalence-ratio comparisons were computed outside the kernel.

The Crossref reference lookup returned HTTP 429 during precheck, so reference integrity was not checked. The precheck reported zero retracted references, but its reference lookup returned HTTP 429 and checked none of them, so that count is not evidence that the references are clean. The published correction is recorded under prior scrutiny, and the audit does not assess the competing-interests matter it concerns. The verdict is limited to the arithmetic of the printed values in this cached version of the paper.
