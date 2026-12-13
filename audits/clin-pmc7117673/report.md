# Audit Report: Project YES! Youth Engaging for Success: A randomized controlled trial assessing the impact of a clinic-based peer mentoring program on viral suppression, adherence and internalized stigma among HIV-positive youth (15-24 years) in Ndola, Zambia.

- Work ID: `clin-pmc7117673`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0230703`
- PMCID: `PMC7117673`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The article was read from the PMC JATS full-text record (`pmc_pmc7117673`, SHA-256 `9ae8c979d41a8532e01d8ff364ce5251dfb31b3875229cc9abf794f102d4b23c`). The registration record is the ClinicalTrials.gov API v2 JSON for NCT04115813 (`ctgov_nct04115813`, SHA-256 `bf62d68c15617e2f43937b6b8277872cd46431db3f7c49ee97e7559b69593937`). Both sources were taken from the cached copies named in the source snapshot.

The paper reports a randomized controlled trial at four HIV clinics in Ndola, Zambia. Randomization was stratified by sex and age within each clinic (16 strata) with permuted blocks of size 4 and 6, at a 1:1 allocation. The Results state that 276 youth enrolled, that three were excluded for less than six months on ART, and that 273 were analysed (137 intervention, 136 comparison). Midline survey and blood draw were completed by 126 intervention and 115 comparison participants. The Methods state a sample size of 144 per group.

The registry record shows a start date of 2017-12-15, a primary completion date of 2019-02-19, a first submission date of 2019-10-02 and a registered enrollment of 276. The paper states that the trial was registered retrospectively. The registry lists viral suppression as its only primary outcome. Internalized stigma and the ART adherence treatment gap are listed as secondary outcomes.

## Audited Claims & Verbatim Quotes

The audited claims were the printed Table 1 counts, percentages and mean ages; the printed Table 2 exposure counts and percentages; the printed odds ratios with 95% confidence intervals for viral suppression, the ART adherence treatment gap and internalized stigma; and the printed registry-relevant statements about outcomes.

Table 1 gives "Mean age in years (range) 19.12 (15-24) 19.10 (15-24) 19.11 (15-24)" and "Female 82 (59.85) 80 (58.82) 162 (59.34)". Table 2 gives "Group YPM mtgs 0-4 54 (58.7%) 15 (44.1%) 69 (54.8%) 5-6 38 (41.3%) 19 (55.9%) 57 (45.2%)" and "Yes 42 (45.7%) 17 (50.0%) 59 (46.8%)" for caregiver engagement. The Results give odds ratios such as "[OR:1.49, 95% CI:1.08, 2.07]" for the change in viral suppression and "[OR:0.36, 95% CI:0.17,0.79]" for the pediatric-site baseline comparison.

The Methods state the outcome set in the following words: "The pre-determined outcomes for the primary analysis comparing the interventions versus the comparison arms over time (baseline versus midline) were VS (<1,000 copies/mL), ART adherence treatment gap, and internalized stigma among youth participants." The registry record lists the viral suppression measure under primaryOutcomes and the internalized stigma and adherence-gap measures under secondaryOutcomes.

## Deterministic Forensic Verification

Fourteen checks were recorded in proof.json, and all fourteen are clean recomputations. A registry comparison was also examined and is described below, but it is not a counted check. Printed values are the numbers in the paper. Derived values are computed from printed counts and denominators.

Three GRIM checks were run on the printed mean ages. The derived integer sums that reproduce the printed means at two decimals are 2619 or 2620 for 137 intervention participants (19.12), 2597 or 2598 for 136 comparison participants (19.10), and 5216, 5217 or 5218 for 273 participants (19.11). All three printed means are feasible under whole-year ages. Because 1/137, 1/136 and 1/273 are all smaller than the 0.01 reporting step, these GRIM checks have no power to detect an impossible mean and are not relied on for the verdict.

Four contingency checks were run on Table 1 and Table 2. For the sex split, the derived percentages are 82/137 = 59.85 and 80/136 = 58.82, and the arm totals of 162 female and 111 male are derived sums. For Table 2, the derived column percentages for the group-meeting, caregiver and orientation exposures reproduce the printed values at the printed decimals, with column totals of 92 viral-suppressed and 34 non-suppressed among the 126 midline intervention participants. No printed row or column total differs from the derived sum.

Seven odds-ratio checks tested whether each printed ratio lies within rounding bounds of the geometric midpoint of its printed confidence interval. The derived geometric midpoints and bounds (from endpoints rounded to two decimals, ratio rounded to two decimals) are: GEE viral suppression arm 1.03 (midpoint 1.0332, bounds 1.0278 to 1.0387); time 1.49 (1.4952, 1.4899 to 1.5005); pediatric baseline 0.36 (0.3665, 0.3599 to 0.3730); pediatric interaction 4.66 (4.6557, 4.6483 to 4.6630); adult time 2.99 (2.9901, 2.9832 to 2.9971); treatment-gap baseline 1.74 (1.7411, 1.7355 to 1.7468); and stigma interaction 0.39 (0.3834, 0.3775 to 0.3893). Each printed ratio falls inside its overlap region, so all seven are clean.

The registry comparison was examined and not counted. The registered primary-outcome list contains one measure, viral suppression, and the registry lists internalized stigma and the ART adherence treatment gap as secondary outcomes. The Methods describe all three as "pre-determined outcomes for the primary analysis", which names the baseline-versus-midline analysis rather than a primary-outcome designation. The analysed n of 273 against the registered enrollment of 276 gives a derived ratio of 0.9891. The interval from the start date to the first registry submission is 656 days (derived), and the paper states that the trial was registered retrospectively. Because the registry record was created after the trial was completed and the paper's wording admits a reading that agrees with it, the difference in labels is not a deterministic divergence.

The chi-squared p-values in the text were recomputed from the Table 2 2x2 tables, but they were not entered as checks because the printed values do not match their own tables (see below). Derived uncorrected Pearson values are chi-squared 2.1297 with p 0.1445 for the group-meeting table and chi-squared 0.1885 with p 0.6642 for the caregiver table.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram runs from printed counts and printed interval endpoints to derived percentages and geometric midpoints. Each derived percentage was compared with the rounding interval of its printed value, and each geometric midpoint was compared with the rounding interval of its printed odds ratio after allowing each endpoint to move by 0.005. The pediatric baseline ratio of 0.36 and the stigma interaction ratio of 0.39 lie closest to the edge of their overlap regions, and both remain inside. The registry wording difference does not depend on any numeric result: if the Methods phrase is read as naming the outcomes of the primary analysis, it agrees with a registry that designates one primary and two secondary outcomes.

The following printed values were not counted as checks because they fall within the non-counting categories or because the mismatch disappears under another plausible denominator. First, the Results text prints a p of 0.66 next to the group-meeting test and 0.14 next to the caregiver test. The recomputed uncorrected p values are 0.1445 for the group table and 0.6642 for the caregiver table, so the printed values appear swapped. Neither significance decision changes. Second, the Results print 63.7% for the comparison arm at baseline. Table 1 gives 86 (63.24) over 136, while 86/135 = 63.70%, so the text value uses a 135 denominator. Third, the Results print 34.4% for the intervention-arm treatment gap at midline. 43/126 = 34.13%, while 43/125 = 34.40%. Fourth, the Results print 39.7% for comparison-arm internalized stigma at midline. 46/115 = 40.00%, while 46/116 = 39.66%, and 116 equals 136 minus the 20 comparison participants reported lost to follow-up. Fifth, Table 1 prints the interquartile range of weeks between baseline and midline as "(30.00-41 71)", a single-cell typographical error. Sixth, the abstract prints "71.3.0%", another typographical error.

The Methods state a sample size of 144 per group for 85% power to detect 50% against 70% at a two-sided 5% level. The derived normal-approximation sample size for those inputs is 106.18 per group, or 107 when rounded up, and 134 after inflation by 1/0.8 for 20% loss to follow-up. The calculation method is not stated and no verifier covers power calculations, so the difference from 144 is reported here without being counted.

The retrospective registration interval of 656 days is disclosed in the paper and is listed here only for completeness.

## Falsification Checks & Alternative Explanations

For the registry comparison, the amendment search covered the Methods, Results and Discussion. The only described protocol amendment concerns sampling and the upper age for recruitment. The registry record was first submitted on 2019-10-02, after the primary completion date of 2019-02-19, and the paper states that registration was retrospective and done once the authors learned of the requirement. A registry created after completion cannot show a change from a prospectively registered outcome set, and the cached JSON contains no version history.

The Methods phrase "pre-determined outcomes for the primary analysis" can be read as covering all three outcomes analysed at midline, while the sample-size statement is framed around viral suppression alone. Under that reading the registry's primary and secondary labels agree with the paper. Because this benign reading cannot be excluded, the comparison is recorded as a discrepancy and not as a finding.

For the clean checks, the printed denominators were used first. Where a printed percentage matched only a different denominator, that case was recorded above as a non-counted discrepancy rather than as a check. The odds-ratio checks test symmetry and rounding only. They cannot detect model misspecification, and the GEE models were not refit.

## Limitations & Scope of Verdict

The verdict covers the article full text and the cached registry record. The two supplementary files listed by precheck were not fetched. Figures 2 to 6 were not read, so no value was taken from a figure image; subgroup counts for the pediatric and adult sites were not recomputed. The GEE models and inverse-probability-weighted models were not refit, since microdata are not available. The GRIM checks assume whole-year ages, which Table 1 reports as years.

The overall verdict is limited to the fourteen clean checks: the printed counts, percentages and mean ages in Tables 1 and 2, and the consistency of seven printed odds ratios with their intervals. The GRIM checks are uninformative at these sample sizes, so the verdict rests on the contingency and odds-ratio checks. It does not cover the registry wording difference, the swapped-looking text p values, or the denominator shifts listed above, none of which was counted. The clean checks confirm internal arithmetic only and make no statement about the trial's conduct.
