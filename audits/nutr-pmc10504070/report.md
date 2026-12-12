# Audit Report: Postacute sequelae of COVID-19 at 2 years.

- Work ID: `nutr-pmc10504070`
- Track: `nutrition-epi`
- DOI: `10.1038/s41591-023-02521-2`
- PMCID: `PMC10504070`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10504070` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10504070&retmode=xml` (SHA-256: `9dbad3af02c95bad7db5d4e87b30d3c7d9aa42203b9a1975009973de6065b091`)

The target study is a retrospective cohort from US Department of Veterans Affairs records (Bowe, Xie and Al-Aly). It compares 138,818 people with SARS-CoV-2 infection who survived the first 30 days with 5,985,227 noninfected controls, followed for up to 2 years, and reports risks of death, hospitalization and 80 prespecified postacute sequelae. The cached JATS source contains zero `<table-wrap>` elements, so every number used here was taken from the running text, figure captions or Extended Data captions. Supplementary Tables 1 to 16 are referenced in the text but were not in the cached source and were not used. The cohort flow in the text is: 146,965 identified infections, 138,818 retained after 30-day survival; 6,159,932 identified controls, 6,011,839 alive at their assigned T0, and 5,985,227 retained. The care-setting split is 118,238 nonhospitalized and 20,580 hospitalized, which sums to 138,818 (derived).

## Audited Claims & Verbatim Quotes

The first audited claim is the care-setting count of sequelae still elevated at 2 years. The Results state that the nonhospitalized group "remained increased for 31% (24 of 77) of sequelae", and the hospitalized group "remained increased for 65% (50 of 77) of sequelae". The text also states that "Within the 80 prespecified sequelae, 69% and 35% of them became not significant at 2 years after infection among nonhospitalized and hospitalized individuals". The Extended Data Fig. 3 caption states "a total of 77 sequelae examined as part of PASC" for the care-setting analyses.

The second audited claim concerns the negative outcome control. The Results state the analyses "suggested no association between COVID-19 infection and the negative outcome control (relative risk of 1.04 (0.95, 1.14), 1.01 (0.92, 1.11), 0.96 (0.90, 1.03) and 1.01 (0.94, 1.10) in the period between 30-90, 91-180, 181-360, 361-540 and 541-720 days". The Methods state that "CIs were developed by 1,000 times parametric bootstrapping".

The third audited quantity is the person-year total. The Results state "a total of 255,119 and 11,181,224 person-years of follow-up, respectively, which altogether corresponded to 11,436,344 person-years of follow-up."

## Deterministic Forensic Verification

Five checks were run. The first is a contingency check on the 2 by 2 table of counts [[24, 53], [50, 27]] with row totals of 77 and 77. The 53 and 27 cells are derived as 77 minus 24 and 77 minus 50. The printed percentages 31%, 65%, 69% and 35% were compared against the computed values 31.17%, 64.94%, 68.83% and 35.06%. All four agree at whole-percent rounding, and the margins close. Its verdict is REPRODUCED_CLEAN.

The other four checks are log-scale midpoint checks on the printed negative-control relative risks. The geometric midpoints of the printed intervals are 1.0407 for 1.04 (0.95, 1.14), 1.0105 for 1.01 (0.92, 1.11), 0.9628 for 0.96 (0.90, 1.03), and 1.0169 for 1.01 (0.94, 1.10), all derived. The last value would print as 1.02 if the printed bounds were exact, so it was examined under rounding bounds. Each printed bound can differ from its exact value by up to 0.005, which gives a midpoint range of 1.0118 to 1.0219 (derived). This range overlaps the print interval for 1.01 only on 1.0118 to 1.015. Because the Methods describe bootstrap intervals, which need not be symmetric on the log scale, these checks are plausibility bounds and not recomputations of the estimator. All four were recorded with the bootstrap asymmetry flag set.

Arithmetic checks that were not converted into bundle checks: the person-year components sum to 11,436,343, one unit below the printed 11,436,344 (derived). The printed components are rounded individually, so the true sum lies within 11,436,342 to 11,436,344 (derived), and the printed total is inside that range. The first-year DALY shares are the complements of the second-year shares, and the printed intervals invert exactly: 25.3% (18.9, 31.0) gives 74.7% (69.0, 81.1) (derived). The cohort flow arithmetic is internally consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the care-setting counts, the printed whole percentages identify their integer counts uniquely. Scanning integer counts from 0 to 77 shows that 31% corresponds only to 24, 65% only to 50, 69% only to 53, and 35% only to 27 (derived). A count of 23 or 25 would have printed as 30% or 32% (derived). Thus the printed percentages and counts are mutually consistent under the stated denominator of 77, and no alternative integer count reproduces the printed percentages.

For the negative-control ratios, the sensitivity to rounding is the main limit. The 1.04, 1.01 (0.92, 1.11) and 0.96 checks reproduce their printed point estimates from the printed bounds without rounding adjustment. The 1.01 (0.94, 1.10) case reproduces only when the printed bounds lie near the edges of their rounding intervals (derived range 1.0118 to 1.0219). Under exact printed bounds the geometric midpoint would be 1.0169 (derived), so the printed point estimate of 1.01 is not the midpoint of the printed interval.

Figure values were not read for any check. The DALY organ-system values are printed in the text and were used only for the sum discussed below.

## Falsification Checks & Alternative Explanations

Each check's falsification field is the methods sentence that defines the procedure, quoted from the source. For the counts, the Methods define statistical significance as a 95% CI that excludes unity.

Three discrepancies were noted and not counted as defects. First, the organ-system DALY values listed for hospitalized individuals (144.0 + 130.2 + 120.6 + 90.8 + 65.0 + 44.9 + 23.8 + 19.5 + 7.4 + 6.2) sum to 652.4 (derived), which exceeds the printed cumulative total of 642.8 by 9.6 (derived). The rounding bound on ten printed components is 0.5 (derived), so the excess is beyond rounding. The text states that composite outcomes are defined per sequela in Supplementary Table 15, which was not available, so overlapping composites are a plausible explanation and were not counted. The overall listing shows the same pattern (151.8 against 151.0, derived). Second, the 80 prespecified sequelae in the Abstract and Results are described as 77 in the care-setting analyses (Extended Data Fig. 3 caption). The text does not reconcile the two denominators. Third, the overall cumulative incidence of 96.0 per 1,000 is not the count-weighted mixture of the two care-setting estimates, which is 107.2 (derived from 70.8 and 316.4 weighted by 118,238 and 20,580). Each comparison uses its own inverse-probability weighting, so a linear mixture is not an identity and this was not counted.

Alternative explanations for the counts include a different denominator, such as the 80 prespecified outcomes, which would change the percentages. Under a denominator of 80, 24 of 80 would be 30%, not 31%, so the printed percentages favor the denominator of 77 for these counts (derived).

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of printed values: the care-setting counts against their percentages, and four negative-control ratio intervals against their point estimates. It does not recompute the cohort estimates, the DALY coefficients, the inverse-probability weights or the bootstrap intervals, because the VA individual-level data are restricted and the code was not reproduced. Supplementary Tables 1 to 16 and the Supplementary Table 15 composite definitions were not available in the cached source. The verdict makes no claim about causal inference, confounding or the choice of covariates. The discrepancies noted above are reported as unresolved, not as defects.
