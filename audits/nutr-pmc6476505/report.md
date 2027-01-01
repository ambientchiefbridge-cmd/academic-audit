# Audit Report: Cardiovascular disease risk factor burden and cognition: Implications of ethnic diversity within the Hispanic Community Health Study/Study of Latinos.

- Work ID: `nutr-pmc6476505`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0215378`
- PMCID: `PMC6476505`
- Journal: PloS one

## Target Work & Canonical Source Anchors

This audit covers a 2019 cross-sectional analysis in PLoS ONE of baseline data from the Hispanic Community Health Study/Study of Latinos (HCHS/SOL), collected in 2008 to 2011. The analytic sample is 7,121 adults aged 45 to 74 from six self-reported Hispanic/Latino backgrounds. Participants were grouped by a count of five cardiovascular risk factors (hypertension, diabetes or impaired fasting glucose, hypercholesterolemia, obesity, current smoking) into lowest (0 to 2), middle (3) and highest (4 or 5) burden groups.

The canonical source is the PMC JATS XML record for PMC6476505, retrieved from the NCBI efetch endpoint. Its SHA-256 digest is recorded in the source snapshot: c60c871142ed4dd28cf2841a206dde7d4888e30abc64b622b9f7bfd30991c9fd.

Five tables are printed. Tables 1 and 2 report survey-weighted percentages and means with 95% intervals; Table 2 also prints p-values from survey Wald tests. Tables 3 to 5 report unstandardized survey linear-regression coefficients with 95% intervals. No figures are printed. The supplement, the analysis dataset and any reviewer material were not retrieved.

## Audited Claims & Verbatim Quotes

Three numeric statements in the Results text were compared with the printed tables.

1. Group size. The Results state: "The lowest-burden group had 2,759 participants, the middle-burden group had 2,499 participants, and the highest-burden group had 1,827 participants." The Table 1 header prints "Lowest (0-2) n = 2795", and the Table 3 footnote prints "Lowest (n = 2,795)".

2. Model 2, recall. The Results state: "group continued to differ from the lowest burden group on total recall post-interference (Beta = -0.22, 95% CI [-0.41, -0.02], p<0.05)." Table 3, Model 2, B-SEVLT recall, middle vs lowest, prints "-0.24 [-0.43, -0.04] a".

3. Model 2, letter fluency. The Results state: "group became associated with lower letter fluency also compared to the lowest-burden group (Beta = -0.80, 95% CI [-1.39, -0.21], p<0.01)." Table 3, Model 2, 2-letter fluency, highest vs lowest, prints "-0.86 [-1.45, -0.27] b".

The Results sentences name Model 2 and list the same covariates as the Table 3 footnote, so both sides of each comparison refer to the same model and contrast. Quotations are verbatim from the cached JATS XML. Table cells are quoted in flattened form.

## Deterministic Forensic Verification

Rows run and counts, from the script that tested them:

- Text-to-table matched comparisons: 4 coefficient or count values that the Results text prints were checked against the tables. Three differ and are sealed. The fourth, Model 1 fluency for highest vs middle burden (-0.55, CI -1.06 to -0.04), matches Table 3.
- Coefficient rows (Table 3: 24; Table 4: 15; Table 5: 15): 54 run. Each row was tested for the CI containing beta and for the CI midpoint equalling beta within two-decimal rounding. 53 passed. One row did not: Table 3, Model 1, letter fluency, middle vs lowest (beta -0.64, CI -1.39 to -0.11, midpoint -0.75). It is not sealed; see the falsification section.
- Count sums: the Table 1 group sizes 2,795 + 2,499 + 1,827 = 7,121, equal to the printed N (pass). The Table 2 background counts 2,836 + 1,110 + 1,142 + 597 + 749 + 542 + 145 = 7,121 (pass, count-only). The Table 4 and 5 cell sizes sum to 2,739 (lowest), 2,449 (middle) and 1,788 (highest). Each difference from its group size (56, 50 and 39) totals 145, the printed Other count. This is consistent and is not substantive on its own.
- Implied p-values (derived, normal approximation from each printed beta and CI): Model 2 recall, middle vs lowest, 0.016; Model 2 fluency, highest vs lowest, 0.004; Model 1 learning, highest vs lowest, 0.0015; Model 1 recall, highest vs lowest, 0.0008; Model 1 digit symbol substitution, highest vs lowest, 0.0009. The footnote bands p<0.05, p<0.01 and p<0.001 are consistent with the corresponding values, with the learning exception noted in the falsification section.
- Table 1 and Table 2 percentages are survey-weighted and cannot be recomputed from the printed unweighted n's. The category percentages in Table 2 (education, income, marital status, physical activity) each sum to 100.0. This is recorded as observed and was not tested.

The sealed checks are chk-lowest-group-n-text-vs-table1 (tier 3), chk-m2-recall-middle-text-vs-table3 (tier 2) and chk-m2-fluency-highest-text-vs-table3 (tier 2). Each is a claim_consistency check in matched mode. Each bound the text value and the table value to exact tokens in the quotations above. The sum 2,759 + 2,499 + 1,827 = 7,085 falls 36 short of the printed N of 7,121 (derived). The two printed betas for recall differ by 0.02 (-0.22 and -0.24), and the two printed betas for fluency differ by 0.06 (-0.80 and -0.86). The matched rule allows a gap of two half-units, 0.01 at two decimals, so each gap exceeds the tolerance. The rounding intervals of the two recall values, [-0.225, -0.215) and [-0.245, -0.235), do not overlap; the same holds for the two fluency values, [-0.805, -0.795) and [-0.865, -0.855).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Group size. If the text value of 2,759 were correct, the three groups would sum to 7,085, and a fourth group of 36 participants would be needed to reach the printed N. No fourth group is printed. The value that reproduces the printed N is 2,795, the value printed in Table 1 and in the Table 3 footnote. The digits 59 and 95 are transposed, and correcting the transposition closes the sum exactly (derived).

Model 2 recall. The printed Table 3 value of -0.24 sits at the midpoint of its printed interval (-0.235, derived). The text value of -0.22 sits at the midpoint of its own interval (-0.215, derived). No printed table cell equals -0.22. The text coefficient and the table coefficient differ by 0.02, which exceeds the two-decimal rounding tolerance of 0.01. Both values fall in the p<0.05 band and both are negative, so the direction and the significance band are unchanged under either value. Implied two-sided p for the table value is 0.016 (derived); for the text interval it is 0.027 (derived).

Model 2 fluency. The printed Table 3 value of -0.86 equals the midpoint of its interval. The text value of -0.80 equals the midpoint of its interval. No printed cell equals -0.80. Implied two-sided p is 0.004 for the table row and 0.008 for the text interval (derived). Both fall in the p<0.01 band that the paper prints.

Sensitivity. The headline statements in the abstract concern lower fluency and digit symbol substitution for the highest burden group, and background modification of learning and recall. The three sealed mismatches touch the middle-burden recall result and the highest-burden fluency result, and the size of the association changes by about 0.02 to 0.06 points without changing its sign or its significance band. The group-size mismatch changes no estimate.

## Falsification Checks & Alternative Explanations

Each sealed check was tested against the alternatives that the paper does not rule out.

For chk-lowest-group-n-text-vs-table1, the alternative is that the text reports a different analytic subset. The paper prints one analytic sample (N = 7,121), and the printed group sizes sum to it only with 2,795. No printed subset gives 2,759. The transposition explanation closes the sum exactly, so the mismatch is recorded as a tier 3 count defect.

For chk-m2-recall-middle-text-vs-table3, the Methods section (Statistical analyses) describes a different Model 2 covariate set: marital status, the Six-Item Screener score and CESD-10 are included, and physical activity is not named. The Results sentence and the Table 3 footnote name the same covariates as each other and include physical activity. If the text coefficient came from the Methods covariate set, that model is not printed and could not be rerun from the printed values. This alternative is recorded, not cleared. Neither the sign nor the p<0.05 band depends on which value is right.

For chk-m2-fluency-highest-text-vs-table3, the same Methods covariate difference applies. The paper prints no second Model 2 fluency estimate, so the alternative cannot be tested. Both values keep the same sign and the p<0.01 band.

Items not sealed, with reasons:

1. Table 3, Model 1, letter fluency, middle vs lowest: beta -0.64, CI -1.39 to -0.11, footnote c (p<0.001). A symmetric Wald interval is centred on its beta, and this one is centred on -0.75. Under a symmetric interval the implied standard error is 0.327 and the implied two-sided p is 0.050 (derived), not below 0.001. The regression kernel was run on this row (beta -0.64 with its interval) and returns REPRODUCED_CLEAN, because without a printed standard error or t statistic it tests only that the interval contains the beta. No kernel mode tests a linear-regression CI midpoint. The row is reported as a hand-computed discrepancy.

2. Table 3, Model 1, recall, middle vs lowest: beta -0.21, CI -0.43 to -0.00, footnote a (p<0.05). The implied two-sided p from the printed values is 0.056 (derived). Below 0.05 only at the extreme of rounding, where the minimum is 0.045 (derived). Not sealed because rounding allows the printed band; no printed standard error is available.

3. Results, Model 1 statement: "significantly lower scores (... p-values<0.001) on all cognitive tests except letter fluency." Table 3 prints footnote b (p<0.01) for Model 1 learning, highest vs lowest, and the implied p from the printed interval is 0.0015 (derived), so p<0.001 is not reproduced for that cell. The same sentence excludes letter fluency, yet Model 1 fluency, highest vs lowest (-1.31, CI -1.90 to -0.71), carries no footnote while its interval excludes zero. These are statements about significance, and no printed p-value or standard error for them is a kernel input, so they are listed for the reader and not sealed.

4. Covariate lists. Methods list Model 2 as sex, education, health insurance, income, marital status, language preference, Six-Item Screener score, CESD-10 and Hispanic/Latino background. The Results and the Table 3 footnote list age, sex, education, insurance, income, language preference, background and physical activity. The Table 4 and 5 footnotes add CESD-10. The specification is not consistent across the paper. Because the two comparisons cite the Results/Table 3 specification, they were tested on that basis; the covariate question is not resolved here.

5. Results, Table 2 statement: "no other characteristics were significantly different across CVD-RF burden groups." Table 2 prints physical activity with p<0.001, and the Results then name physical activity as a covariate. This is a text statement against a printed p-value; it is not a numeric kernel input and it is not sealed.

6. Participant flow. The Participants section removes 188 with stroke, 347 with substance abuse, 1,051 on psychotropic medication and 516 with missing covariates (total 2,102 removed). The starting N of the age-eligible pool is not printed, so the flow cannot be summed to 7,121. Not sealed.

7. Statements of prevalence by background (for example hypertension 43 to 48 percent, current smoking 26 percent against 10 to 17 percent) and the 2.0 and 2.5 percent shares with 0 or 5 risk factors have no printed table by background or denominator. Not testable.

8. Typographical items that carry no number: Table 2 low-activity cell "13.6][11.7, 15.5]"; the Methods phrase "0 or 2 CVD-RFs" where 0 to 2 is meant.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on three sealed text-to-table mismatches. The sealed checks are matched comparisons of printed values, so they establish that two printed numbers for the same quantity disagree. They do not establish which value is correct, and they do not establish the cause.

The audit used the printed text and tables only. Survey-weighted percentages and means, and the p-values from survey Wald tests in Table 2, were not recomputed because the weights and design variables are not printed. No standard errors are printed for Tables 3 to 5, so p-values were checked only through the interval and footnote bands, and the Model 1 fluency row is reported without a kernel result. The supplement and the analysis dataset were not retrieved. No statement here concerns intent or the quality of the underlying cohort.

Each sealed finding is marked does_not_affect_headline: the sign and the significance band of the associations it describes are unchanged under either printed value. The scope of this verdict is the printed values in this paper as cached on the audit date.
