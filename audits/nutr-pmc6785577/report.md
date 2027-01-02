# Audit Report: Effects of a Mindfulness-Based Intervention on Distress, Weight Gain, and Glucose Control for Pregnant Low-Income Women: A Quasi-Experimental Trial Using the ORBIT Model.

- Work ID: `nutr-pmc6785577`
- Track: `nutrition-epi`
- DOI: `10.1007/s12529-019-09779-2`
- PMCID: `PMC6785577`
- Journal: International journal of behavioral medicine (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6785577` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6785577&retmode=xml` (SHA-256: `aa47aa27a8d636c86cecd2b0b58ca01dc4e9565fc4cbb7090b501809ebb2db51`)
- `ctgov_nct01307683` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01307683` (SHA-256: `7e47aeecae32b62dca5bd1086cf1f391548b1555fcf8160abbf3bf75117d119f`)

The article reports a non-randomized, parallel-group trial of a group mindfulness program (Mindful Moms: eight weekly two-hour sessions, two telephone boosters and one postpartum booster) against usual prenatal care among low-income pregnant women. The article states 879 women screened, 415 eligible, 110 enrolled to the intervention and 105 to usual care (215 total), six pregnancy losses, leaving 209. Weight outcomes are available for 95 intervention and 90 control participants. The registry entry lists the primary outcome as adequacy of gestational weight gain under Institute of Medicine categories, which matches the article. The printed analysis comprises Table 1 (baseline characteristics), Table 2 (psychosocial and eating outcomes), Table 3 (gestational weight gain categories) and Table 4 (glucose tolerance, postpartum weight retention and physical activity).

Precheck found four tables, two figures and one registry record. The cached precheck lists no retracted references, the work metadata records the article as not retracted, and the cached full text contains no correction notice. The figure images were not read for values. The supplement was not retrieved. Every value below is either printed in the article or derived from printed values, and each derived value is labelled as such.

## Audited Claims & Verbatim Quotes

The audited claims are the printed table cells that carry a percentage, the odds ratios and confidence intervals, the continuous change-score estimates, and the corresponding sentences in the Abstract and Results. The sealed checks quote the following passages verbatim from the cached article text.

- Table 3 below-IOM intervention cell: "Below IOM recommendations 10 (11.1) 19 (20.2)" (`chk-t3-mmt-below-pct`), with the denominator from "Our final sample included 95 intervention and 90 TAU participants who had weight outcomes" (`chk-t3-mmt-below-pct`).
- Results odds ratio for below-IOM gain: "OR 3.83, 95% CI 1.24, 11.83", compared with Table 3 "Below IOM recommendations 10 (11.1) 19 (20.2) 3.56 1.17, 10.87 0.026" (`chk-text-t3-or-vs-table`).
- Table 4 odds ratio for impaired glucose: text "OR 0.34, 95% CI 0.12, 0.97", compared with Table 4 "Impaired (> 130 mg/dL) 14 (20.6) 6 (8.3) 0.34 0.12, 0.95 0.04" (`chk-text-t4-or-ci-vs-table`).
- Table 1 intervention race cell: "Other/multiracial 16 (15.2) 21 (19.2)", with header "Control ( n = 105) MMT ( n = 110)" (`chk-t1-race-mmt-pct`).
- Table 1 control food-insecurity cell: "Food insecure 43 (41.4) 44 (41.9)" (`chk-t1-food-control-pct`).
- Table 1 intervention activity cell: "Moderate or vigorously on most days 20 (19.2) 23 (22.6)" (`chk-t1-pa-mmt-pct`).
- Final sample: "141 study participants (141/180 = 78% of final sample)" compared with "Our final sample included 95 intervention and 90 TAU participants who had weight outcomes (185/ 209)" (`chk-final-n-180-vs-185`).
- Size of the program group: Abstract "assigning 115 pregnant women to MMT" compared with "110 were enrolled in the intervention" (`chk-abs-mmt-115-vs-110`).
- Results glucose means: "the TAU group had significantly higher mean levels of 111 mg/dL", compared with Table 4 "OGTT glucose levels (mg/dL) (24 weeks) ( n = 141) 111.8 (27.7) 100.3 (23.3)" (`chk-text-tau-glucose-vs-table4`).

The inventory in `proof.json` lists 33 items, covering the primary outcome table, every Table 1 block that carries a percentage, the Table 2 rows cited in the text, the Table 4 continuous and categorical rows, the Abstract sentences that report numbers, and the Results sentences that report percentages or sample sizes.

## Deterministic Forensic Verification

Checks sealed: 9, all of them findings. Four are count and percentage checks and five are matched comparisons of two printed values. Values that reproduce are listed in the inventory and were checked by hand.

Contingency percentage checks. Each percentage was tested against the printed count and the printed denominator, with the kernel's tolerance of half a unit at the printed decimal.
- Table 3, intervention below IOM: 19 of 95 gives 20.00%, against the printed 20.2%. The only denominator that reproduces 20.2% is 94, which the article does not print (Tier 2).
- Table 1, intervention race: 21 of the printed header n of 110 gives 19.09%, against the printed 19.2%. On the 109 that the race counts sum to, the value is 19.27%, also not 19.2% (Tier 3).
- Table 1, control food insecurity: 43 of the printed header n of 105 gives 40.95%, against the printed 41.4%. On 104 the value is 41.35%, also not 41.4% (Tier 3).
- Table 1, intervention physical activity: 23 of the printed header n of 110 gives 20.91%, against the printed 22.6%. On the 102 that the intervention activity counts sum to, the value is 22.55%, rounding to 22.5% (Tier 3).

Claim-consistency checks (matched). The matched mode requires the same endpoint, arm, time, population, adjustment, scale and unit on both sides, and tests the values at the tolerance of half a unit at each side's printed decimals.
- Odds ratio, below-IOM gain: text 3.83 (1.24, 11.83) against Table 3 3.56 (1.17, 10.87). The estimate differs by 0.27 against a tolerance of 0.01 (Tier 2). Both intervals exclude 1, so the direction and the significance decision agree.
- Odds ratio, impaired glucose: text upper limit 0.97 against Table 4 upper limit 0.95. The difference of 0.02 exceeds the tolerance of 0.01 (Tier 3). The estimate (0.34) and lower limit (0.12) agree.
- Final sample: 180 in the Methods against 185 in the Results, both called the final sample (Tier 2).
- Size of the program group: 115 in the Abstract against 110 in the Results and Table 1 (Tier 2).
- Results glucose mean: 111 mg/dL against Table 4 111.8 mg/dL for the control group. The difference of 0.8 exceeds the tolerance of 0.55 (Tier 3). The intervention mean (100 against 100.3) agrees.

Hand checks that were not sealed, with the reason for each. The Results weight-status percentages sum to 105% (4 + 54 + 47). The article prints no 100% total for that partition, and the flow mode needs a printed total to bind, so the sum is reported here rather than sealed. Table 1 merges normal and overweight (111 of 209 = 53.1%), against 58% from the text. Table 1 block totals below the printed n (race in the intervention group at 109 of 110; marital status, smoking and activity in the control group at 104 of 105; smoking and activity in the intervention group at 104 and 102 of 110; weight status at 104 and 105) are survey-type or self-report blocks with no printed missing count, so the shortfalls are reported but not sealed under the block rule. The intervention OGTT percentage (6 of 73 = 8.2%, printed 8.3%) is not sealed because the denominator 73 is a sum of printed cells and is not printed. The Results percentages described as approximate (39% with high school education or less, and 8% above 130 mg/dL) fall within five points of a round value and are not sealed. The text's 42% food insecurity reproduces on the 209 answered counts. The text's 67% married matches the intervention group alone and cannot be bound to a combined printed count. 

Two sets of differences are explained and are not sealed. First, the Abstract coefficients (stress -0.16, depression -0.21, activity 0.26, glucose -0.23) differ from the tables because they are standardized: half the table difference divided by the outcome SD gives -0.16, about -0.23, 0.26 and -0.23. That 0.26 is also the lower limit for activity in Table 4 is a coincidence. Second, the Results give change-score differences of -2.01, -2.00 and 3.39 for stress, depression and acceptance, against -2.09, -1.95 and 3.96 in Table 2. The text values are labelled as adjusted for age and pre-pregnancy BMI, while Table 2 names no adjustment, so they may come from different models.

The Table 4 odds ratio of 0.55 for postpartum weight sits on the row for women at or below their earlier weight, yet that share is higher in the program group (30.0% against 21.9%). The text reads the ratio as lower weight retention, which fits the counts. The row label is unclear, and because the ratio is adjusted this is not sealed.

The registry enrolment of 202 differs from the article's 215, and no kernel check compares enrolment counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed percentage was recomputed from its printed count and printed denominator. Where a second denominator reproduces the printed percentage, that denominator is stated. For Table 3 the printed 20.2% is reproduced only by 19/94 (20.21%), and the article states 95. For Table 1 race, the printed 19.2% is not reproduced by 110 (19.09%) or 109 (19.27%). For Table 1 food insecurity, 41.4% is not reproduced by 105 (40.95%) or 104 (41.35%). For Table 1 activity, 22.6% is not reproduced by 110 (20.91%) and 22.5% is the value on 102 (22.55%).

The matched comparisons report the size of each gap and the tolerance it exceeds. None is small enough to be rounding. For the odds ratio in Table 3, the printed p of 0.026 reproduces from the table's own interval on the log scale (z = 2.23), so the table is internally consistent and the text's 3.83 is the value that differs. The crude odds ratio from the Table 3 counts is 2.85, so 3.83 is not the unadjusted value.

The headline comparison is the larger share of intervention participants below the IOM range. The table odds ratio (3.56, 95% CI 1.17 to 10.87) and the text odds ratio (3.83, 95% CI 1.24 to 11.83) both exclude 1. Substituting 19/94 for 19/95 changes the intervention percentage from 20.0% to 20.2% and leaves the comparison unchanged.

## Falsification Checks & Alternative Explanations

For each contingency mismatch, the falsification fields required for CONTINGENCY_MARGIN_IMPOSSIBILITY were completed. Table 1 and Table 3 carry no footnote defining a denominator or a missing-data count, and the only missing-data statement in the article ("Due to missing data, there were fewer who completed the questionnaires at both timepoints") concerns questionnaires rather than the baseline or weight variables. The Table 3 footnote states the adjustment, and the Table 4 footnote names the covariates used for its coefficients.

For each text mismatch, the matched context was checked first. The Results sentence with the odds ratio of 3.83 does not name its adjustment. It sits in the paragraph that discusses Table 3, and the Methods describe one model for this outcome (age, pre-pregnancy BMI and parity), so it is treated as the same model. The sentence with the odds ratio of 0.34 names the same three covariates as the methods for Table 4.

A different adjusted model, a different sample or a different unit would each change a printed estimate. For the two odds ratios the article prints no second main model; the sensitivity analysis that left out women with gestational diabetes is described separately and its odds ratio is not given. For the weight-status sum, the three percentages might use different bases, but the text describes them as categories of one sample. For the final sample, no group of 180 is defined. For the 115, the article describes no women who were assigned and then not enrolled.

No alternative explanation was found that would reconcile the sealed percentages with the printed denominators. The text-versus-table mismatches were not resolved by any printed supplementary table, because the supplement was not retrieved.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Abstract, and the Results sentences that report percentages, odds ratios, change-score differences, sample sizes and glucose means. Each sealed check compares a printed value with another printed value, or a printed value with its printed denominator. The verdict does not address the trial design, the randomisation or allocation procedure, the choice of outcomes, the adjustment strategy, the statistical power, or the interpretation of the findings.

Not retrieved or read: the supplement, the figure images (Figures 1 and 2), and any table not present in the cached full text. Values that depend on these are recorded as unavailable or untested in the inventory. The registry record was read from the cached snapshot and was not refreshed.

Two sealed discrepancies concern the below-IOM row of the primary outcome: its odds ratio in the text against the table, and its intervention percentage. Neither changes the direction of the primary comparison or its significance decision. The unsealed block shortfalls in Table 1 and the OGTT denominator are recorded in the inventory with their reasons, and would need the authors' missing-data counts to be resolved.
