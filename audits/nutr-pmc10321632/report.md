# Audit Report: Body mass index and all-cause mortality in a 21st century U.S. population: A National Health Interview Survey analysis.

- Work ID: `nutr-pmc10321632`
- Track: `nutrition-epi`
- Journal: PLOS ONE (2023)
- Source: PMC JATS XML, cached and hashed as listed below.

## Target Work & Canonical Source Anchors

The study is a retrospective cohort of U.S. adults aged 20 and over from the 1999-2018 National Health Interview Survey, linked to the National Death Index through 31 December 2019. BMI is grouped into nine categories, and all-cause mortality is estimated with Cox proportional hazards models adjusted for listed covariates, with survey design accounted for. The canonical source is the PMC JATS XML listed below. The supplement (S1 and S2 Appendices and S1 to S7 Tables) is cited in the text but was not retrieved, so no value from it is tested.

- `pmc_pmc10321632` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10321632&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

## Audited Claims & Verbatim Quotes

The Results state that the adjusted hazard ratio is 0.95 [95% CI 0.92, 0.98] for BMI of 25.0-27.4 and 0.93 [0.90, 0.96] for BMI of 27.5-29.9, both against BMI of 22.5-24.9. The unadjusted hazard ratios for the nine BMI categories are given in the text as printed values with intervals. The text also prints adjusted hazard ratios with intervals inside a sentence about unintentional weight loss, which refers to the S7 Table context. Table 1 prints counts and percentages by BMI category for the 554,332 analysed adults. The abstract states a 21 to 108 percent increased mortality risk for BMI of 30 or more.

## Deterministic Forensic Verification

Thirteen printed hazard ratios with 95 percent intervals were tested with the log-scale midpoint check. For each, the geometric midpoint of the two printed limits was compared with the printed point estimate, allowing for the rounding of all three values. All thirteen fall inside tolerance. The largest log-scale deviation is about 0.007, against tolerances of about 0.006 to 0.012. These thirteen checks are the substantive checks on which the REPRODUCED_CLEAN outcome for those ratios rests. They test only the symmetry of the printed intervals, not the Cox model that produced them.

Table 1 category counts were summed across the nine BMI columns and compared with the printed overall column. Of the 46 rows whose overall entry is a count, 43 sum to the printed overall value (derived). Three do not, and each is sealed as a separate count-sum check:
- U.S. citizen: the nine category counts sum to 460,261 (derived), against a printed overall of 506,092. The shortfall is 45,831 (derived). The Methods state that participants with missing covariate data were excluded, and citizenship status is one of the listed covariates, so missing answers do not explain the shortfall. The printed 20.0-22.4 cell (21,648) is identical to the printed number of subjects in the 18.5-19.9 category.
- Midwest (region of residence): the nine category counts sum to 108,320 (derived), against a printed overall of 118,320. The shortfall is 10,000 (derived). A one-digit change in either printed value (118,320 to 108,320, or one category cell by 10,000) would close it, and the paper does not say which value is correct.
- Non-skin cancer: the nine category counts sum to 29,280 (derived), against 39,065 overall. The shortfall is 9,785 (derived). The definition of the condition is in the supplement, but any definition applies to the overall column and to the nine categories alike, so it cannot explain the gap.

The overall-column percentages were compared with their counts over 554,332. Sixteen of 45 agree within half a printed unit (derived). The remainder do not, which is the pattern expected if the percentages are survey-weighted, since the weights are not printed. The percentages are therefore not tested. The median age, interquartile ranges and median follow-up are not reproducible from the printed counts and are not tested.

Counts run: 13 hazard-ratio midpoint checks, 3 failing count sums, and 45 overall-column percentage comparisons, with 16 agreeing. Sealed: 13 passing hazard-ratio checks and 3 failing count-sum checks, for 16 checks in total. Twelve further hazard ratios in the text (the three with additional control for comorbidities, the younger-adult ratio of 1.60, and the eight race and ethnicity ratios) were run through the same midpoint test, pass, and are not sealed separately.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The three count findings are arithmetic: the printed category counts do not reach the printed totals. For citizenship, the printed percentages (for example 92 percent for the 20.0-22.4 category) imply a count much larger than the printed 21,648 (derived: 0.92 times the category size of 74,485 gives about 68,500). The cell repeats the subject count of the neighbouring category, so a copying error in that cell is a candidate explanation, but the paper does not state the correct value and the percentages are weighted, so it is not confirmed. For non-skin cancer, no single cell is identified as the source. For the Midwest row, the printed overall agrees with the regional identity in the region note (the four regional totals sum to 526,367, which with the 27,965 missing for 2004 gives 554,332), so the category cells are the more likely place for the discrepancy. Neither reading is confirmed.

The hazard-ratio checks would only change if a printed interval were asymmetric on the log scale, which the Cox model does not produce. No sensitivity bound is needed for them beyond the printed rounding.

## Falsification Checks & Alternative Explanations

For the three count findings, the alternatives considered were missing-data exclusion, a supplement footnote explaining the difference, and a different denominator. The Methods exclude participants with missing covariate data, which would make category counts complete; the paper prints no missing count for citizenship or non-skin cancer. Each subject belongs to exactly one BMI category (the category sizes sum to 554,332), so an overall count must equal the sum of its nine cells even if some answers are missing. The region note gives a 27,965 missing count for the 2004 cycle, which accounts for the region totals and not for the BMI-category cells. No supplement footnote was retrieved, so a footnote explanation is not excluded for the supplement tables, and the findings are sealed on the printed text alone.

For the hazard-ratio checks, the alternative considered was an asymmetric interval, which would arise from a method other than the Wald-type log-scale interval. The paper reports interval estimates that are symmetric on the log scale, so the check tests the printed values as they are.

Not tested, with reasons: the Cox model coefficients and their standard errors (not printed in the text, and the time-to-event coding uses year and quarter only, so the models cannot be rerun from printed data); the covariate-adjusted estimates for BMI 30 or more (in a figure, not read); the abstract's 21 to 108 percent range (no interval for the BMI 30 or more comparison is printed in the text); and the survey-weighted percentages in Table 1.

## Limitations & Scope of Verdict

The verdict covers the printed text and Table 1 of the cached JATS XML. The raw NHIS and NDI data, the S1 and S2 Appendices, the S1 to S7 Tables and the figures were not retrieved or read, so nothing in them is tested. Because the Cox models cannot be recomputed from printed data, the audit does not confirm the hazard ratios themselves, only that their printed intervals are internally consistent.

The verdict is FINDING_CONFIRMED because three printed count sums in Table 1 fail. The headline impact is recorded as unclear, because the citizenship category is a model covariate and a shortfall in its counts could change the analysed sample, and the paper does not say which sample the models used. The thirteen passing hazard-ratio checks do not offset the three findings.
