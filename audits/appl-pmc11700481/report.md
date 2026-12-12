# Audit Report: The association between precarious employment and stress among working aged individuals in the United States.

- Work ID: `appl-pmc11700481`
- Track: `applied-econ`
- DOI: `10.1016/j.ypmed.2024.108123`
- PMCID: `PMC11700481`
- Journal: Preventive medicine

## Target Work & Canonical Source Anchors

The target paper (Oddo and colleagues, Preventive Medicine, 2024) uses waves 4 (2008 to 2009) and 5 (2016 to 2018) of the National Longitudinal Study of Adolescent to Adult Health. It builds a precarious employment score (PES, range 0 to 5) from eight indicators mapped to five dimensions, then fits adjusted linear regressions of perceived stress (a four-item Cohen scale, wave 4 only) and C-reactive protein (CRP, waves 4 and 5) on the PES. The canonical source is the PubMed Central JATS XML record, anchored as `pmc_pmc11700481` in `source_snapshot.json`. The paper prints four main tables, two appendix tables, and no figures; no figure image was read for this audit.

The printed analytic sizes are 11,520 (descriptive, wave 4), 11,510 (perceived stress model, wave 4), 10,343 (CRP model, wave 4), and 3,452 (CRP model, wave 5). The paper states that the authors do not have permission to share the underlying data, so no microdata were available. Every value in this report is therefore either printed in the paper, derived by arithmetic from printed values, or a check outcome from the deterministic gate.

## Audited Claims & Verbatim Quotes

Five printed regression entries were selected for checking. Each is a point estimate with a 95 percent interval and a sample size:

1. Table 4, perceived stress, wave 4: 0.06 (0.01, 0.10), starred.
2. Table 4, CRP, wave 4: 0.05 (-0.08, 0.18), unstarred.
3. Table 4, CRP, wave 5: 0.34 (0.07, 0.62), starred.
4. Table 4, CRP, wave 5, adjusted for waist circumference: 0.34 (0.10, 0.59), starred.
5. Appendix Table 2, CRP, wave 5, NH-White interaction term: 0.99 (0.11, 1.87), starred.

The verbatim table rows used as source locators are stored in `proof.json` and were generated with `desk.py quote`. The methods sentence that describes the models is quoted in each check's falsification field. The text sentence "We did not observe heterogeneity in the associations by demographic characteristics (Appendix Table 2)." is the claim that conflicts with entry 5, discussed below.

## Deterministic Forensic Verification

Each check is of type `regression_consistency`. The gate tests whether the printed estimate is the midpoint of the printed interval, and whether the interval excludes zero. Derived quantities were computed for this report: the CI midpoint, an implied standard error (interval width divided by 3.92), a z statistic, and an approximate two-sided p value from the normal distribution. The approximate p values are not the survey-design p values the authors used.

All five entries reproduce within rounding. The perceived stress estimate of 0.06 reproduces only at the upper edge of its rounding window: the window of the printed estimate [0.055, 0.065) overlaps the window of the interval midpoint [0.050, 0.060) only on [0.055, 0.060). The wave 4 CRP entry (midpoint 0.050) and the wave 5 entries (midpoints 0.345 and 0.345) reproduce inside their rounding windows. Derived z values are 2.61, 0.75, 2.42, 2.72, and 2.21 respectively, and the sign of each starred entry agrees with an interval that excludes zero.

Among the printed values, beta, the interval bounds, and N are printed. The midpoint, SE, z, and p are derived. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the association between a higher PES and a higher outcome, estimated per one-unit change in the score. Because each interval is symmetric about its printed estimate in the cases checked, the estimate and its interval are internally consistent. A counterfactual reading shows the sensitivity of the arithmetic: moving either printed bound of the wave 5 CRP interval by 0.01 shifts its midpoint by 0.005, which is the size of the rounding window used here. A printed estimate of 0.40 with the same interval would fail the midpoint test, so the check is informative about the printed numbers even though it does not test the model.

The authors' sensitivity table (Appendix Table 1) is also arithmetically consistent in the entries reviewed. Its printed wave 5 CRP estimates of 0.17, 0.45, 0.21, 0.35, and 0.37 each sit at the midpoint of their printed intervals within rounding, and the starred entries exclude zero. The sensitivity sample sizes follow from the primary sizes by subtraction of the printed exclusions: 11,510 minus 764 gives 10,746, 10,343 minus 712 gives 9,631, 11,510 minus 4,028 gives 7,482, 10,343 minus 3,672 gives 6,671, and 3,452 minus 1,307 gives 2,145. All five derived counts match the table notes.

## Falsification Checks & Alternative Explanations

Alternative explanation one is rounding. The printed estimates and bounds are rounded to two decimals, so midpoint agreement is tested with a window rather than an exact equality. The perceived stress entry agrees only at the upper edge of its window; this is reported, not counted as a defect.

Alternative explanation two is the reference distribution. The derived p values assume a normal distribution. With survey-design degrees of freedom, the authors' p values may differ. This report does not claim a different p value than the authors would obtain; it reports only what the printed interval implies.

Discrepancy one, not counted: Appendix Table 2 prints a starred NH-White interaction of 0.99 (0.11, 1.87) for wave 5 CRP. Its derived z of about 2.21 and approximate p of 0.028 are consistent with the star. The text states that the authors "did not observe heterogeneity in the associations by demographic characteristics," and the table note states that estimates by race and ethnicity "are not statistically difference from each other." These statements conflict with the starred entry. The arithmetic check passes, but the statement conflict is not counted as a defect check because no deterministic check type in the kernel tests a text statement against a starred interaction.

Discrepancy two, not counted: the sample-flow counts in the text do not match their listed exclusions in two places. Wave 4 is listed as 14,091 civilian labor force respondents, but 15,701 minus 341 military, minus 73 incarcerated, minus 1,610 other exclusions gives 13,677; 14,091 equals 15,701 minus 1,610 alone. Wave 5 is listed as 10,989, but 12,300 minus 166 military minus 1,311 other exclusions gives 10,823; 10,989 equals 12,300 minus 1,311 alone. The final analytic counts do reproduce from the 13,677 and 10,823 bases: 13,677 minus 773, 961, 0, and 423 gives 11,520, and 10,823 minus 207, 993, 6,027, and 144 gives 3,452.

Discrepancy three, not counted: the wave 1 response percentages do not reproduce from the printed counts over the printed wave 1 total of 20,745. 15,701 divided by 20,745 is 75.7 percent, against a printed 80.3 percent; 12,300 divided by 20,745 is 59.3 percent, against a printed 71.8 percent. The paper does not state a different denominator, so the mismatch may reflect weighting, but the weights are not printed.

Discrepancy four, not counted: the CRP subsample is described as 5,381 individuals, "68 % of the 12,300." The ratio 5,381 divided by 12,300 is 43.7 percent. The ratio 8,379 divided by 12,300 is 68.1 percent, which matches the consent rate in the same sentence rather than the subsample.

Discrepancy five, not counted: the age ranges are inconsistent. The text gives wave 4 as 24 to 34 in one place and 24 to 32 in another, and wave 5 as "33-4" (a typographical error) and 32 to 44.

Discrepancy six, not counted: the PES scoring is described in three ways. The paragraph on the score states that each dimension is 1 or 0, but Table 1 assigns 0.5 or 1 point to individual items. The appendix note for moving paid time off gives a total score range of 0 to 8, while the text gives 0 to 5. The Table 1 question for weeks employed asks about the start date of the current job, while the scoring rubric refers to weeks worked in the past calendar year.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the internal arithmetic of five printed regression entries. It does not validate the construction of the PES, the choice of covariates, the causal reading of the associations, or the inverse probability censoring weights. Weighted percentages and weighted means in Tables 1 to 3 cannot be recomputed from the printed unweighted counts because the weights are not printed, so they were not counted as checks. The derived p values are normal approximations, not the survey-design tests the authors used.

No defect check reached a confirmed verdict. The discrepancies listed above are reported as observed in the printed text and tables and were not counted toward the verdict. Each is stated with the arithmetic used, so a reader can recompute it from the printed values.
