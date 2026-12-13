# Audit Report: Correlates of urinary concentrations of phthalate and phthalate alternative metabolites among reproductive-aged Black women from Detroit, Michigan.

- Work ID: `nutr-pmc7994206`
- Track: `nutrition-epi`
- DOI: `10.1038/s41370-020-00270-9`
- PMCID: `PMC7994206`
- Journal: Journal of exposure science & environmental epidemiology

## Target Work & Canonical Source Anchors

The target paper reports correlates of urinary concentrations of 14 phthalate metabolites and 2 DINCH metabolites among 754 reproductive-aged Black women from the Study of the Environment, Lifestyle and Fibroids (SELF) cohort in Detroit. Urine samples were drawn from a case-cohort subset: a random subset of 592 women free of UL at baseline plus all incident UL cases during follow-up. Baseline samples from 754 women are the analytic sample for the correlates reported in Table 1 and Table 3 (Methods, Study design).

The canonical source is one JATS XML record, `pmc_pmc7994206`, retrieved from the NCBI E-utilities efetch endpoint for PMC7994206. Its SHA-256 digest is `ac309099eb141af6469698ebdb80050622b9132d7e1339ed4deabc57791a0ccb`, as recorded in `source_snapshot.json`. The automated precheck parsed three tables and four figures from this record. The precheck found no retracted references, no trial registration identifiers, and no editors. It detected one supplement file, which this audit did not examine.

Two metadata fields in the scaffold disagree and neither is used in any calculation here. The scaffold lists a publication year of 2021, while the cached editorial metadata gives a published date of 2020-09-26.

## Audited Claims & Verbatim Quotes

The audit tested the printed numbers in three tables. Table 1 gives counts and percentages for baseline correlates (n=754). Table 3 gives prevalence ratios (PR) with 95% confidence intervals for detectable DINCH metabolite concentrations. The verbatim source locators used by the checks are the following.

- Table 1, educational attainment: "Advanced degree 62 (8.2)".
- Table 1, annual household income: "<$20,000 342 (45.4)".
- Table 1, body mass index: "142 (18.8)" for the category below 25 kg/m2.
- Table 1, parity: "Nulliparous 285 (37.8)".
- Table 3, MHiNCH, advanced degree versus bachelor's degree: "Advanced degree 0.34 (0.14, 0.85)".
- Table 3, MCOCH, some college versus bachelor's degree: "2.43 (1.13, 5.25)".

The running text also states several percentages that can be compared with the Table 1 counts. Four of these comparisons did not match and are not counted as defects (see the counterfactual section). The prose statements were quoted from the cached JATS text: "Twenty-one percent had 12 or fewer years of education", "46% had an annual household income of less than $20,000", "36% used any IUD", and "3% used a hormonal patch or implant".

## Deterministic Forensic Verification

Six checks were run with the repository's kernels. Each returned REPRODUCED_CLEAN. Printed values come from the cached Table 1 and Table 3. Derived values were computed by the kernel or by the arithmetic stated here. No value was read from a figure image.

- chk-1 (contingency, education): the five printed counts sum to 754, which matches the printed n. The computed percentages are 6.233, 15.517, 50.531, 19.496 and 8.223. Each matches its printed value (6.2, 15.5, 50.5, 19.5, 8.2) at one decimal place.
- chk-2 (contingency, household income): the three counts sum to 754. The computed percentages are 45.358, 37.666 and 16.976, which match the printed 45.4, 37.7 and 17.0.
- chk-3 (contingency, body mass index): the five counts sum to 754. The computed percentages are 18.833, 20.822, 20.027, 16.844 and 23.475, which match the printed 18.8, 20.8, 20.0, 16.8 and 23.5.
- chk-4 (contingency, parity): the four counts sum to 754. The computed percentages are 37.798, 27.188, 17.109 and 17.905, which match the printed 37.8, 27.2, 17.1 and 17.9.
- chk-5 (log-ratio CI midpoint, MHiNCH advanced degree): the printed PR of 0.34 with CI (0.14, 0.85) has a log-scale CI midpoint of 0.3450 (derived). The printed point estimate lies within the half-step rounding bounds of that midpoint.
- chk-6 (log-ratio CI midpoint, MCOCH some college): the printed PR of 2.43 with CI (1.13, 5.25) has a log-scale CI midpoint of 2.4357 (derived), again inside the rounding bounds.

The PR checks test only whether the printed estimate and interval are arithmetically consistent with a symmetric log-scale interval. They do not recompute the adjusted models, because the individual-level data are not public.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested here is simple arithmetic. If the printed counts were wrong, the percentages or the interval midpoints would fail to match. Because all six checks matched, no counterfactual count or interval is required to reproduce a printed value.

Four prose percentages were compared with the table counts and do not match at the printed precision. They are recorded here and not counted.

- Income: 342 of 754 is 45.358 percent (derived), which rounds to 45, while the prose states 46. The Methods state that income was imputed for 7 women. If the denominator is the 747 complete-case women, the same count gives 45.783 percent (derived), which rounds to 46. This is one candidate explanation. It was not confirmed against the paper.
- Education: the counts for less than high school and high school/GED sum to 164, and 164 of 754 is 21.751 percent (derived). This rounds to 22, while the prose states 21. Over 747 the figure is 21.954 percent, which also rounds to 22.
- Any IUD: 82 of 232 is 35.345 percent (derived), while the prose states 36 percent. A denominator would need to fall between 225 and 230 to round to 36 percent, and no reported count supports those denominators.
- Patch or implant: 5 of 232 is 2.155 percent (derived), which rounds to 2, while the prose states 3. The table lists 3 implant users and 2 patch users.

These four differences are small, and at least one has a plausible denominator explanation. The reviewer should decide whether prose-level discrepancies of this size should be recorded as defects.

## Falsification Checks & Alternative Explanations

Each check carries a methods quote. For the contingency checks the methods quote is the sentence stating the baseline sample: "At baseline, the 754 women included in this analysis (Table 1) had a mean age of 28.6 years". For the PR checks it is the sentence stating the log-binomial model: "For DINCH metabolites where detection frequencies were relatively low, we used log-binomial regression to estimate prevalence ratios (PRs) for having a detectable vs. non-detectable concentration for each metabolite."

Several benign explanations were considered. Rounding was tested by carrying the half-step bounds through each calculation, which the kernel does for the PR checks. A non-Wald interval method would produce asymmetric intervals, and the kernel did not flag asymmetry, so this explanation was not needed. The Methods state that multiple imputation with five data sets was used for missing values, including income for 7 women. Table 1 counts therefore may be post-imputation counts, which is consistent with the total of 754 in every category, and the prose percentages may use a different base. This is the only alternative offered for the income difference, and it was not verified against the source.

## Limitations & Scope of Verdict

The verdict covers six checks: four Table 1 count and percentage sets and two Table 3 interval midpoints. Table 2 concentrations, the percent differences quoted in the text, Supplemental Tables 1 to 3, and Figures 1 to 4 were not checked. The supplement file detected by precheck was not examined.

Adjusted PR estimates cannot be recomputed without individual-level data, so the checks confirm only the internal arithmetic of the printed values. The verdict does not assess the case-cohort weighting, the imputation model, the choice of exposure parameters, or the causal interpretation of any association. The four prose percentages above are recorded and not counted, and the reviewer should weigh them with that scope in mind.
