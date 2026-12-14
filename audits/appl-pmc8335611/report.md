# Audit Report: Mobile Ecological Momentary Assessment and Intervention and Health Behavior Change Among Adults in Rakai, Uganda: Pilot Randomized Controlled Trial.

- Work ID: `appl-pmc8335611`
- Track: `applied-econ`
- DOI: `10.2196/22693`
- PMCID: `PMC8335611`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

- `pmc_pmc8335611` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8335611&retmode=xml` (SHA-256: `3a875f5f0c69633f5b8003a1f7c3c9f9825c2bf6b88b2ecacc80e7f62c371ed4`)
- `ctgov_nct04375423` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04375423` (SHA-256: `4d2fc3bfc12c3a7f46672976b464bce87c21538eb3e35de38bc39eacd1a0426d`)

The target work is a pilot randomized controlled trial published in JMIR formative research in 2021. It enrolled 48 adults in Rakai, Uganda, and randomized them after a 30-day baseline period into a control arm (n=24) and an intervention arm (n=24). Participants reported five behaviors (fruit, vegetables, alcohol, cigarettes, and sex without a condom with a non-long-term partner) through a mobile app. From randomization onward, intervention-arm participants also received health messages tied to their reports. The authors describe the analysis as primarily descriptive.

The canonical source for every check below is the PubMed Central JATS XML for PMC8335611, hashed above. The ClinicalTrials.gov record for NCT04375423 was retrieved into the snapshot but was not used for any check in this bundle. The article has three figures; none was read, and no value in this report was read off a figure image.

Labels used in this report: a value is "printed" when it appears in the article, "derived" when it was computed here from printed values, and "read off a figure" when it came from an image. No values were read off a figure.

## Audited Claims & Verbatim Quotes

The claims selected for checking are the ones that can be recomputed from printed numbers: the baseline comparisons in Table 1 and the t statistics in Table 2. The methods text and the Table 1 footnote state the tests used.

- Methods text: "examined the comparability of participant characteristics by arm at baseline using chi-square and two-tailed Student t tests."
- Table 1 footnote: "Two-sided P value calculated using chi-square tests for categorical variables and Student t test for continuous variables."
- Table 1 row: "Female, n (%) 12 (50) 11 (46) 23 (48) .77"
- Table 1 row: "Age at enrollment (years), mean (SD) 32.7 (7.1) 30.1 (6.7) 31.4 (7.0) .10"
- Table 2 row: "Total event-contingent reports, mean (SD) 108.6 (67.5) 99.8 (46.4) 0.53 (46) .60 0.15 (-0.44 to 0.75)"
- Table 2 row: "Sex with non-long-term partner without a condom 1.9 (0.04) 6.6 (0.1) -1.74 (46) .09 -0.50 (-0.96 to -0.05)"

The results text states: "There were no significant differences in participant characteristics or behaviors at enrollment between the study arms (Table 1)." The results text also reports two between-arm vegetable comparisons with P=.01 and P=.002 (Table 4). Those values match the printed Table 4 entries but could not be recomputed; see the Counterfactual section.

## Deterministic Forensic Verification

Six checks were counted. Each is a recomputation from printed numbers, and each reproduced the printed value at its printed precision.

- chk-1 (contingency, Table 1 female by arm): the printed counts are 12 of 24 in control and 11 of 24 in intervention. The uncorrected Pearson chi-square, derived here, gives p = 0.7726, which matches the printed .77.
- chk-2 (contingency, Table 1 education, 3 categories by 2 arms, df = 2): printed counts give a derived p = 0.9421, which matches the printed .94.
- chk-3 (contingency, Table 1 occupation, 4 categories by 2 arms, df = 3): printed counts give a derived p = 0.5312, which matches the printed .53.
- chk-4 (t test, Table 2 total event-contingent reports, df = 46): printed t = 0.53 gives a derived two-sided p = 0.5987. Across the rounding interval of the printed t (0.525 to 0.535), p ranges from 0.5952 to 0.6021, which contains the printed .60. Derived Cohen d = 0.53 x sqrt(2/24) = 0.1530, which matches the printed 0.15.
- chk-5 (t test, Table 2 period 1 sex without a condom, df = 46): printed t = -1.74 gives a derived two-sided p = 0.0885, with a rounding range of 0.0877 to 0.0894, which contains the printed .09. Derived d = -0.5023, which matches the printed -0.50.
- chk-6 (GRIM, Table 1 control-arm age mean, n = 24): a mean of 32.7 is arithmetically possible for n = 24 with integer ages, since 785 / 24 = 32.708 rounds to 32.7. This assumes whole-year ages, as the row label "years" indicates; the methods text does not state it explicitly.

Two further derived checks were run but not counted. First, the uncorrected Pearson chi-square reproduces the printed p values for the other binary rows of Table 1 that were tested (smartphone app 0.5623, feeling comfortable with texting 0.1486, alcohol 0.7628, vegetables 0.6366, fruit 0.3122, sex without a condom 0.4386, all printed to two decimals). Second, Table 4 arithmetic: all 15 printed period-to-period differences and all 15 difference-of-differences reproduce from the printed Table 3 means within a tolerance of 0.1 to 0.2 points, which is the expected spread from one-decimal rounding of six means.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counted check failed, so no counterfactual value is proposed. The sensitivity question for the counted checks is whether the rounding interval of each printed statistic could move the result across the .05 decision threshold. It cannot. For chk-4 the derived p range is 0.5952 to 0.6021, and for chk-5 it is 0.0877 to 0.0894. Both ranges lie entirely on one side of .05 in their respective directions, so the non-significant decision holds under every value in the interval.

The article's only reported between-arm significant results are the vegetable comparisons in Table 4 (printed P=.01 for periods 1 to 3 and P=.002 for periods 2 to 3). These cannot be recomputed from the printed values. A two-sample t test on change scores needs the standard deviation of within-participant change in each arm, and that is not printed. Table 3 confidence intervals give only period-level standard deviations, derived here from the half-widths as SD = half-width x sqrt(24) / t(0.975, 23): for vegetables, about 26.9 (control, period 2), 28.8 (control, period 3), 25.2 (intervention, period 2), and 22.7 (intervention, period 3), in percentage points. The standard deviation of change also depends on the unprinted within-person correlation between periods, so the Table 4 p values are outside what this bundle can check.

## Falsification Checks & Alternative Explanations

The methods check was run for every counted check. The body text states two-tailed tests for the baseline comparisons, and the Table 1 and Table 2 footnotes state two-sided P values. The tail convention matters for one row. The printed age p of .10 matches a one-sided test on the printed mean, SD, and n (derived p = 0.0992), but the derived two-sided p is 0.1985. The article states two-sided tests, so this row is treated as a discrepancy and is not counted.

The following discrepancies were seen and are not counted. None changes a significance decision.

1. Table 1 age row: printed p = .10. The derived two-sided p from printed means, SDs, and 24 per arm is 0.1985. Both values are above .05.
2. Table 2, intervention-minus-control smoking in period 1: printed t = 1.26 and p = .22. The derived p is 0.2140 (rounding range 0.2122 to 0.2158), which would print as .21. Both values are above .05.
3. Table 2, event-contingent reports in period 1: printed t = 0.47 and p = .63. The derived p is 0.6406 (range 0.6370 to 0.6441). Both values are above .05.
4. Table 1, Trader in the total column: printed "8 (16)". 8 of 48 is 16.7 percent. The results text gives "17% (8/48)," so this single cell is contradicted by the text.
5. Results text and Table 1 on fruit and vegetables: the text gives "47/48, 98%" for vegetables and "43/48 (90%)" for fruit. Table 1 gives vegetables as 43 (90) and fruit as 47 (98). The labels appear swapped between text and table. This is a text-table contradiction that is not on the list of non-findings, so it is reported here rather than counted.
6. Table 2, intervention smoking in period 1: the SD is printed as 0.03. The Table 3 interval (-0.1 to 3.0) implies a derived SD of about 0.037 on the same proportion scale. This is a single-cell difference of roughly 0.007.
7. Units in Table 2: means are printed as percentages while SDs are printed on a proportion scale (for example "79.0 (0.2)"). The Table 3 intervals are consistent with the proportion scale. This is a labeling issue and is not counted.

Alternative explanations for the non-counted items are benign rounding, a different tail convention for the age row, and a transcription difference in one cell. None of these affects the counted checks. The authors also note that the period-based contrasts are descriptive and that seasonality and reporting effects could explain the vegetable changes, which is a substantive interpretation outside this audit.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers six counted checks: three contingency recomputations on Table 1 (sex, education, occupation), two t-test recomputations on Table 2 (event-contingent reports, and sex without a condom in period 1), and one GRIM feasibility test on the control-arm age mean. The Table 3 and Table 4 arithmetic was reported above as derived consistency and is not counted.

The verdict does not cover the Table 4 p values for vegetable consumption, which are the article's only reported between-arm significant results, or the article's conclusions about intervention effects. The ClinicalTrials.gov record was not compared with the reported outcomes. The three figures were not read. The verdict reports only that the printed numbers in the checked rows are consistent with the stated tests. It does not judge whether the pilot's conclusions are supported.
