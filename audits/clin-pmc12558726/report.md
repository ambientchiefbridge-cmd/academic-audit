# Audit Report: Utilization of home- and community-based services among rural family caregivers of persons with dementia: the role of the area deprivation index.

- Work ID: `clin-pmc12558726`
- Track: `clinical-trials`
- DOI: `10.3389/fpubh.2025.1688161`
- PMCID: `PMC12558726`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

The paper is a cross-sectional secondary analysis of baseline data from a national randomized trial of an online skills-building workshop for rural caregivers of people with dementia. The parent trial sample at baseline was 409 participants. The analysed sample is 361 family caregivers, after 48 non-relatives were excluded. Exposures are area deprivation tertiles from the Area Deprivation Index (least, intermediate and most deprived rural areas) and four U.S. Census regions. Outcomes are self-reported use of any, home-based and community-based support services.

The canonical source is the PMC JATS XML, `pmc_pmc12558726` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12558726&retmode=xml`, SHA-256 `71060bff28d665da90d5d267d4264196d32c6bc70e5a5f919b7745df6f34be0d`). The snapshot also lists a ClinicalTrials.gov record for NCT04428112. That record was not used for any check.

## Audited Claims & Verbatim Quotes

Five claims were recomputed. Each one is tied to a verbatim locator in `proof.json`.

1. The Results text gives bivariate any-service use by area deprivation tertile as 76%, 63% and 61%. Home-based use is given as 60%, 49% and 51%, and community-based use as 60%, 56% and 46%. The overall rates are 65% (any), 52% (home-based) and 52% (community-based).
2. Table 1 gives the area-deprivation split as 75, 102 and 184 caregivers (printed 21%, 28% and 51%).
3. The Results text gives the Census-region shares as 34% West, 24% South, 22% Midwest and 19% Northeast. These correspond to the Table 1 counts 124, 88, 80 and 69.

All percentages above are as printed in the Results text. They were not read off the figure image, and the figure image was not used.

## Deterministic Forensic Verification

Printed values are the percentages and counts in the text and Table 1. Derived values are those I computed from them.

Derived integer counts. For each printed integer percentage, I kept every integer count k with round(100k/n) equal to the printed value. Each subgroup had exactly one admissible count, except the most-deprived group in each outcome, which had two. The printed totals resolve that choice:

- Any service: 57 of 75, 64 of 102, and 113 of 184 (113 is the only choice that makes the sum 234, which matches 65 percent of 361). Sum 234, or 64.8 percent.
- Home-based: 45 of 75, 50 of 102, and 94 of 184 (the total 189 selects 94). Sum 189, or 52.4 percent.
- Community-based: 45 of 75, 57 of 102, and 85 of 184 (the total 187 selects 85). Sum 187, or 51.8 percent.

Substantive checks, all REPRODUCED_CLEAN:

- chk-1, any-service subgroup conservation: derived weighted mean 0.648 from the integer counts, and 0.647 from the printed percentages, against a printed total of 0.65. The rounding bound on the total is 0.645 to 0.655, so both values fall inside it.
- chk-2, home-based subgroup conservation: derived 0.524 from the integer counts (0.523 from the printed percentages), against a printed 0.52, which is inside the bound of 0.515 to 0.525.
- chk-3, community-based subgroup conservation: derived 0.518 from the integer counts (0.517 from the printed percentages), against a printed 0.52, which is inside the same bound.
- chk-4, Table 1 area-deprivation denominator: 75 + 102 + 184 = 361. Shares of 20.8, 28.3 and 51.0 percent print as 21, 28 and 51.
- chk-5, Table 1 Census-region denominator: 124 + 88 + 80 + 69 = 361. Shares of 34.4, 24.4, 22.2 and 19.1 percent print as 34, 24, 22 and 19.

The other Table 1 rows also sum to 361 and reproduce their printed percentages, with one exception noted below.

Discrepancies seen and not counted:

- Unadjusted odds ratios by area deprivation (Table 2 and the Results text). Each admissible count pair gives the following values. Any service, intermediate versus least: 0.532 (printed 0.54, printed CI 0.28 to 1.05, derived CI 0.274 to 1.034). Any service, most versus least: 0.491 or 0.503 (printed 0.48, printed CI 0.26 to 0.89; for 0.503 the derived CI is 0.274 to 0.923). Community-based, intermediate: 0.844 (printed 0.86). Community-based, most: 0.560 or 0.572 (printed 0.53). Home-based, intermediate: 0.641 (printed 0.65). Home-based, most: 0.681 or 0.696 (printed 0.64). No admissible pair rounds to the printed value in any of the six cells. Each printed OR sits inside its own printed CI, so the table is internally consistent. The mismatch is between the printed ORs and the counts the printed percentages force. Because the unadjusted model uses one three-level factor, its OR should equal the cross-product ratio of the counts. I did not count this, because the paper does not describe a separate analytic sample for the bivariate models and I could not test one. I did not find a plausible alternative denominator that removes it.
- Race, "Other" row: 14 of 361 is 3.9 percent, printed as 3 percent. The count is consistent with the column total of 361, so this is a single-cell percentage mismatch. It is not counted.
- P-values. The text gives p = 0.026 for 76% versus 61%. The uncorrected chi-square on the derived 2 by 2 table gives 0.025 (Yates 0.036, Fisher 0.030). The text gives p = 0.0449 for 60% versus 46%, and the uncorrected value is 0.0439. Adjusted p-values differ from the Wald p implied by the printed OR and CI by a few thousandths. For example, the adjusted intermediate-deprivation any-service OR of 0.39 has a printed p of 0.014, and the Wald p at the point estimate is about 0.012. None of these changes a significance decision, so none is counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity to the printed values. The printed percentages carry a half-unit rounding bound. For these group sizes, that bound admits a single count in every subgroup except the most-deprived group, and the printed total fixes that one. The integer counts above therefore carry no remaining rounding slack, and the derived weighted means lie inside the printed rounding bounds.

Counterfactual for the unadjusted ORs. Holding the least-deprived counts fixed at 57 of 75 for any service, the printed most-deprived OR of 0.48 would require 111 of 184 (60.3 percent). That count would print as 60 percent, not 61. For community-based use with least-deprived counts 45 of 75, no integer count in the most-deprived group reproduces an OR that rounds to 0.53. For home-based use, a most-deprived count of 90 of 184 gives 0.64, but 90 of 184 is 48.9 percent and would print as 49, not the printed 51. So for each printed unadjusted OR I checked, the printed OR and the printed percentage cannot both hold on the stated n. The figure summarizes this chain.

## Falsification Checks & Alternative Explanations

The five substantive checks carry the methods quote required for a clean verdict. The subgroup checks cite the Methods sentence that defines the three deprivation groups. The denominator checks cite the Methods sentence on reporting categorical variables as counts and percentages.

Alternative explanations for the unadjusted OR mismatch, each needing data not in the paper: (a) the bivariate models used a different sample from the one that generated the Results percentages; (b) the ORs were computed with a different reference or coding than stated; (c) the Figure 1 percentages were produced from a different denominator. The Table 1 counts reconcile to 361 in every block, and the five clean checks reproduce, so a simple denominator error in Table 1 is less likely than a difference in the bivariate analysis itself. I could not separate these explanations from the text.

## Limitations & Scope of Verdict

The verdict covers arithmetic reconstruction only: Table 1 denominators and the bivariate percentages. The adjusted multivariable logistic models in Table 2 cannot be recomputed, because the individual-level data and model code are not available. The supplementary material was not examined. The Figure 1 values were taken from the Results text and were not read from the figure image.

REPRODUCED_CLEAN here means that the five substantive checks reproduce. It does not endorse the unadjusted odds ratios in Table 2, which are recorded above as an uncounted discrepancy. The study is cross-sectional with self-reported service use, and the paper states these limits itself.
