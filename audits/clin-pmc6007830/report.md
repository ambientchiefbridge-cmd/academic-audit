# Audit Report: The association of lifetime alcohol use with mortality and cancer risk in older adults: A cohort study.

- Work ID: `clin-pmc6007830`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002585`
- PMCID: `PMC6007830`
- Journal: PLoS medicine (2018)

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC6007830 (`pmc_pmc6007830`, SHA-256 `39185998f535e95838ef57bbcd4461235ebd3d8aa0f5859d5f2739c6e6fac60b`). The bundle also lists the ClinicalTrials.gov record NCT00339495 (`ctgov_nct00339495`, SHA-256 `52087134cc89458ad2af09120bdf912538dde9631239264f96e5d882f2f22a78`). That record was not compared against the text in this pass; no registration claim was tested.

The study is a population-based cohort of 99,654 analysed adults aged 55 to 74 years (abstract). The participant flow in the Cohort selection paragraph starts at 154,952 individuals, lists five exclusion counts, and states that 99,654 were eligible. Table 1 gives baseline characteristics for eight categories of average lifetime alcohol intake, reported separately for men and women, with a Total column for each sex. The Table 1 footnote states that percentages in the participant-number row are percentages of all participants and that all other percentages are sex-specific.

Not retrieved: the nine supplementary files, the hazard-ratio forest plots (Fig 3) and the restricted cubic spline figure (Fig 2). No values were read from them. The STROBE flow diagram (Fig 1) is not in the cached source; it was read by eye from the publisher image and is used only as support for the flow check. The Cox model estimates were not recomputed because individual-level data are not in the bundle.

## Audited Claims & Verbatim Quotes

Five groups of printed claims were tested against each other or against Table 1.

1. Abstract: the sample is "99,654 adults (68.7% female)".
2. Results, Participant characteristics: "Our analysis included 99,654 individuals, including 51,306 women (68.7%) and 48,348 men (31.3%)."
3. Table 1, Total column, Number of participants row: women "51,306 (51.5)", men "48,348 (48.5)".
4. Cohort selection: "A total of 154,952 individuals agreed to participate in the trial," followed by the five exclusion counts, and "After exclusions, 99,654 individuals were eligible for analysis."
5. Table 1, continuous rows for the men block (energy, processed meat, red meat, fruit and vegetable, fibre, calcium) and for the women block, each with eight column means, eight column SDs and a printed Total mean and SD.

Each quoted locator is stored in `proof.json` and was produced by the quote tool against the cached XML. The HR and confidence-interval sentences in the Results were also read (14 triples), but they were not sealed as separate checks.

## Deterministic Forensic Verification

Counts and percentages. Table 1 has 15 binary or count rows (seven for men, eight for women, including hormone replacement therapy) and one participant-number row. The 153 printed percentages were tested by rounding the exact value half-up to the printed decimals. All 153 reproduce, and each column count sums to its printed Total. None of these rows was sealed as its own check, because each reproduces; they are counted as run and passed.

Continuous rows. The seven continuous rows were tested for each sex with the subgroup weighted-mean kernel, using the eight column counts as weights and the printed Total mean and SD. Fourteen checks were run. Seven pass and seven fail. All fourteen are sealed.

Failing checks (sealed as FINDING_CONFIRMED, separate checks):
- Men, energy: weighted mean 1,870.08 kcal; printed Total 1,418.
- Men, processed meat: 8.69; printed Total 5.5.
- Men, red meat: 27.33; printed Total 21.5.
- Men, fruit and vegetable: 1.82; printed Total 2.4.
- Men, fibre: 9.28; printed Total 11.
- Men, calcium: 419.37; printed Total 706.5.
- Women, calcium: 706.83; printed Total 706.5. The gap is 0.325 against a rounding tolerance of 0.10 (two half-units of one decimal). This is the smallest failure in the table.

Passing continuous checks (sealed as REPRODUCED_CLEAN): men age (65.42 against printed 65), and women energy, processed meat, red meat, fruit and vegetable, fibre and age. The closest passing rows are women fibre (10.97 against 11), women fruit and vegetable (2.43 against 2.4) and women processed meat (5.47 against 5.5).

Text against table. Three sex-share claims were sealed as claim-consistency matches. The abstract's 68.7% female, and the Results' 68.7% women, each against Table 1's women Total of 51.5 (computed 51,306 / 99,654 = 51.48%). The Results' 31.3% men against Table 1's men Total of 48.5 (computed 48.52%). Each gap is 17.2 percentage points, against a tolerance of 0.1. Both claims match the never-drinker column share instead (8,368 of 12,180 women = 68.70%; 3,812 of 12,180 men = 31.30%).

Participant flow. The flow check was sealed as a claim-consistency flow mismatch. The printed eligible count (99,654) plus the five printed exclusions (10,096, 4,920, 33,245, 5,221, 1,761; sum 55,243) equals 154,897. The printed starting count is 154,952, a shortfall of 55.

Text hazard ratios. Fourteen printed ratio-and-interval triples in the Results were tested with the log-ratio midpoint kernel at two decimals. All pass. None were sealed.

Checks sealed in total: 18 (14 weighted-mean, 3 matched, 1 flow). The verifier's own count is reported after the final seal.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing men's row, the printed men's Total cannot be the mean of the men's own columns. Every men's column mean lies between the minimum and maximum shown below. Any weighting of values in that range must also lie in it, so no subset of those column means can produce the printed value. Printed men's totals and the printed column ranges are: energy 1,418 against 1,703 to 2,253; processed meat 5.5 against 7.3 to 9.1; red meat 21.5 against 23.5 to 29.3; fruit and vegetable 2.4 against 1.5 to 2.1; fibre 11 against 7.8 to 10.3; calcium 706.5 against 366.9 to 469.2. The printed men's totals for these six rows are identical to the printed women's totals for the same rows.

Benign alternatives were rerun for each failing row. An unweighted mean of the eight men's column means gives 1,899.38, 8.63, 27.33, 1.80, 9.19 and 416.45 respectively. Weighting by the combined men and women counts with the women's column means gives 1,637.18, 7.03, 24.31, 2.13, 10.15 and 567.36. None reproduces the printed Total. The pooled-SD identity also fails for energy, processed meat, red meat, fruit and vegetable and calcium, with feasible men's SDs of about 986, 10.0, 22.4, 1.1 and 250.2 against printed 700, 7.1, 18.9, 1.3 and 539.4.

For women's calcium, the weighted mean is 706.83 against 706.5. The printed means are at one decimal, so rounding of the eight means and the Total can move the weighted value by at most 0.10. The unweighted mean (679.19) does not reproduce the Total either. The women's pooled-SD range (540.75 to 540.85) differs from the printed 539.4 by about 1.4. The kernel's SD tolerance is 2 percent of the printed SD, which absorbs that gap, so the SD difference is noted here and not sealed as a separate finding.

For the three sex-share matches, the subset alternative was tested (the never-drinker column). It gives 68.70% for women and 31.30% for men, and it is a different population from the whole analysed cohort. For the flow count, overlap between exclusion categories would raise the eligible count rather than lower it, so overlap cannot account for the printed 99,654. Closing the 55-person gap would need an unlisted exclusion, and the paragraph names none.

## Falsification Checks & Alternative Explanations

Missing data. The paper excludes individuals with missing alcohol or key confounder data before analysis (n = 1,761). No missing-data count is printed for the Table 1 continuous rows, and the men's and women's column counts sum exactly to the printed Totals for the categorical rows. The continuous-row checks therefore use the printed column counts with `missing_data_disclosed` set to false, and the men's total is not explained by any subset of those columns.

Rounding. Tolerances use one decimal for means and SDs where the printed values use one decimal. Integers printed in a one-decimal row (for example "2" or "9") were read as one-decimal values with a dropped zero. With integer tolerance, the men's fruit and vegetable total would pass (gap 0.58 against tolerance 1.0), so the one-decimal reading was used, and it is the one that fails.

Matched-claim context. The abstract, Results and Table 1 all describe the analysed cohort. The Table 1 footnote defines the participant-number percentages as percentages of all participants, which is the quantity the text reports.

Flow alternatives. Overlapping exclusions were considered and rejected, as described above. An extra exclusion box in Fig 1 was also considered. The figure shows none. It prints 154,897 randomised, 55,243 excluded and 99,654 analysed, which closes exactly and equals the total recomputed here. The discrepancy is therefore between the starting count in the text (154,952) and the rest of the flow.

Sensitivity to the Cox analysis. The hazard ratios depend on individual data not in the bundle. The headline defects are confined to descriptive values and the sample description, so no hazard ratio was recomputed and none is affected by the sealed checks as far as the printed values show.

Unsealed observations. Two SD differences (women energy: printed 700 against a feasible 696.0 to 697.1; women calcium: printed 539.4 against 540.7 to 540.8) are within the kernel's 2 percent SD tolerance and are not sealed. The average median intakes in the Results (1.78, 4.02 and 0.80 drinks per week) cannot be recombined from printed values, because they are medians. The 836,740 person-years and the 8.9-year median follow-up are not testable from the printed values. The 9,599 deaths and 12,763 cancers appear only in text and cannot be cross-checked against a table.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached JATS XML and the arithmetic that can be recomputed from them. It does not cover the supplementary files, Figs 2 to 4, or the individual-level data behind the Cox models, none of which were retrieved. The defects are in Table 1, the sex-share sentences in the abstract and Results, and the cohort flow count. These are descriptive or count-level. The verdict makes no claim about the validity of the hazard ratios or the exposure measurement, which were not tested. Within the printed material, the seven failing continuous checks, the three sex-share mismatches and the flow shortfall are all sealed, and each is reproducible from the quoted values.
