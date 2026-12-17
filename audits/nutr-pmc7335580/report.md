# Audit Report: Beverage Consumption and Longitudinal Changes in Lipoprotein Concentrations and Incident Dyslipidemia in US Adults: The Framingham Heart Study

- Work ID: `nutr-pmc7335580`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.119.014083`
- PMCID: `PMC7335580`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The audited text is the PMC JATS full-text XML cached for PMC7335580 (canonical source `pmc_pmc7335580`, kind `jats_xml`). The study is a prospective cohort analysis of two Framingham cohorts, the Framingham Offspring Study (FOS) and Generation Three (GEN3), relating beverage intake to 4-year lipoprotein changes and incident dyslipidemia. The Results text reports hazard ratios (HR) with 95% confidence intervals, a sample flow in the Methods, and the Table 1 and Table 2 summaries. The HR values audited here are taken from the Abstract and Results text as printed. Figure 2 values were not read from the figure image, and the supplementary tables (S1 to S5) were not in the cache.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Two claim families were tested. The first is nine HR and 95% CI pairs printed in the Abstract and Results. The second is two participant-flow statements in the Methods: 3182 FOS and 2805 GEN3 participants with at least two consecutive examination periods, of whom 58 FOS and 5 GEN3 participants were excluded, leaving 3124 FOS and 2800 GEN3 participants. Verbatim sources were located with `desk.py quote`. Examples: the highest recent SSB consumers in FOS, "98% higher incidence of low HDL-C (HR, 1.98; 95% CI, 1.20-3.28", and the flow sentence "A total of 3182 FOS and 2805 GEN3 participants provided diet and lipid measures for at least 2 consecutive examination periods."

## Deterministic Forensic Verification

Rows run: 11 (9 HR log-scale CI midpoint checks and 2 participant-flow reconciliations). Rows sealed: 11. Each HR check recomputes the geometric midpoint of the printed bounds, sqrt(lower x upper), and compares it with the printed ratio using the rounding box of all three printed values. All nine are consistent. Printed values are the HR point estimates and CI bounds. Derived values are the geometric midpoints, the rounding boxes, and the flow differences (3182 - 58 = 3124; 2805 - 5 = 2800).

Rows that sit near a threshold: HR 1.40 (1.17-1.69). The centre midpoint is 1.4062, which is 0.0012 above the printed rounding ceiling of 1.405. The rounding box of the bounds (1.4011 to 1.4112) overlaps the printed interval, so the row is counted as consistent. HR 1.98 (1.20-3.28) has a midpoint of 1.9839, 0.0011 below its rounding ceiling of 1.985. The flow reconciliations are exact.

Discrepancies seen and not counted:

1. Table 2, LCSB "No. of observations" categories sum to 11,657 (5017 + 1463 + 1092 + 2396 + 1689), two short of the footnote maximum of 11,659. The SSB row (11,659) and the 100% FJ row (11,659) reconcile exactly. The footnote states that observation counts vary by measure, and no specific exclusion is printed for the two missing LCSB observations, so this is listed and not counted. Because a sibling row does not reconcile, no category-sum check is sealed.
2. Abstract, Generation Three date range "2002-2001" is reversed. Table 1 and the Methods give exam dates 2002-2005 and 2008-2011. Typographic, not counted.
3. Methods set a Bonferroni-corrected threshold of P<0.01. Two Results statements present associations with printed P for trend = 0.01 (recent SSB and low HDL-C, HR 1.98; recent LCSB and high LDL-C, HR 1.27) as established findings. A P of 0.01 does not meet a strict P<0.01 threshold. This is an interpretive inconsistency and is not a recomputed statistic, so it is not counted.
4. Table 2 entries are printed as beta (SE) without confidence intervals or t values. These were not used as checks, because beta and SE alone do not test anything. The P-for-trend values are trend tests and cannot be recomputed from the printed summaries.
5. The HR 1.52 (1.03-2.25) appears in both the Abstract and the Results. It was counted once.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram summarises the two check families. Each HR check asks whether the printed ratio lies at the geometric centre of its printed interval. Under a symmetric Wald interval on the log scale, the ratio equals the square root of the product of the bounds. Rounding to two decimals leaves a box around that value, and each printed ratio falls inside its box. A counterfactual would have to move a printed bound by more than the rounding tolerance before a ratio would fail. For HR 1.40, the midpoint reaches the printed rounding ceiling of 1.405 if the upper bound is about 1.687 rather than 1.69 (computed: 1.405 squared, divided by the lower bound 1.17, gives 1.6872). The value 1.687 lies inside the printed rounding interval of 1.69, so this sensitivity sits within print precision. The flow checks would fail only if one of the printed counts (3182, 58, 3124, 2805, 5, 2800) were changed, since each reconciles exactly with the others.

The midpoint test assumes the interval was built symmetrically on the log scale. The paper does not name its interval method, so the check is valid only under that assumption. If the paper used an asymmetric method, the midpoint consistency would not be expected to hold exactly, and a consistent result would still be informative only in that narrower sense.

## Falsification Checks & Alternative Explanations

Alternative explanation for the LCSB two-observation gap: the Methods state that covariates were carried forward, so covariate missingness would not remove observations. A missing lipid outcome in one examination interval would remove observations, which is consistent with the footnote's statement that counts vary by measure. The paper does not print that breakdown, so the gap is not attributed to any particular cause.

Alternative explanation for the Bonferroni inconsistency: the authors may have intended P for trend to be read descriptively rather than against the stated threshold. The text does not say so, so the statement is listed as an inconsistency, not a computed error.

Falsification of the flow checks: if the 58 and 5 exclusions had been counted from a different base, the reconciliation would fail. Both reconcile against the printed starting totals, so no alternative base is needed to explain the numbers.

Falsification of the HR checks: a true ratio could differ from the printed one only if the printed bounds were wrong, if the interval were asymmetric, or if the ratio were rounded from a different estimate. None of the nine shows a gap beyond print rounding.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of nine HR and CI triples and two participant-flow statements that appear in the text. It does not test the models, the covariate choices, the causal interpretation, or the cohort definitions. Table 2 beta and SE pairs, P-for-trend values, and Table 1 summary statistics without printed counts were not used as checks. The supplementary tables were not audited. Figure values were not read from images. The sealed checks show that the printed HR and CI figures are mutually consistent under print rounding; they do not establish that the underlying data or analyses are correct.
