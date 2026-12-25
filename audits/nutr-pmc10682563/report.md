# Audit Report: Higher mortality among lean patients with non-alcoholic fatty liver disease despite fewer metabolic comorbidities

- Work ID: `nutr-pmc10682563`
- Track: `nutrition-epi`
- DOI: `10.1111/apt.17424`
- Journal: Alimentary pharmacology & therapeutics

## Target Work & Canonical Source Anchors

The audited article is a single-centre retrospective cohort of adults with non-alcoholic fatty liver disease (NAFLD) treated between 2012 and 2021. It compares lean patients with three heavier BMI groups (overweight, obesity class 1, and obesity class 2 to 3) for prevalence at baseline, incidence of cirrhosis, cardiovascular disease, type 2 diabetes and cancer, and mortality. The cross-sectional analysis covers 18,594 patients (2137 lean, 4692 overweight, 5234 class 1 obesity, 6531 class 2 to 3 obesity). The longitudinal analysis covers 13,420 patients (1454, 3373, 3830 and 4763).

The canonical source is the cached JATS full text, `pmc_pmc10682563`, which is the only source named in `source_snapshot.json`. All numeric checks use the printed tables and the printed text of that record. The JATS table identifiers are T2 (Table 1), T3 (Table 2), T4 (Table 3) and T5 (Table 4). Supplementary Tables S2 to S4 and Figures S1 and 2 are cited in the Results but are not in the cached source, so nothing taken from them was checked. Figures were not read, and no value in this report was read from a figure image.

Precheck reported four tables, two figures, one supplement reference and no funding, trial or retraction flags. The nhst scan count was 0, so the tables were opened before any check was drafted, as the brief requires. All four tables hold counts, percentages, odds ratios, hazard ratios, confidence intervals or p-values, so they are checkable.

## Audited Claims & Verbatim Quotes

The claims tested against the printed numbers are these.

1. Table 1 categorical rows report counts and percentages of each BMI group. Example printed cell: "Diabetes mellitus 288 (13.5%) 828 (17.7%) 1138 (21.7%) 1972 (30.2%)".
2. Table 4 reports cause-of-death counts and percentages of deaths. Example printed row: "Overall death 616/13,420 (4.6%) 111/1454 (7.6%) 162/3373 (4.8%) 136/3830 (3.6%) 207/4763 (4.3%)".
3. Results, cross-sectional analysis: "the obese groups (class 1 and class 2-3) had a significantly lower prevalence of CAD, CVA, PAD and any CVD (all p values < 0.001)".
4. Table 2 prints the coronary artery disease cell for obesity class 1 as "0.77 (0.63-0.94) 0.009" and the peripheral artery disease cell as "0.70 (0.56-0.89) 0.003".
5. Results, risk of overall mortality: the adjusted hazard ratios 0.54, 0.40 and 0.52 for overweight, class 1 and class 2 to 3 obesity against lean.

Claims 1, 2 and 5 are tested by the sealed checks. Claim 3 is contradicted by Table 2 for CAD and PAD, and both contradictions are sealed. The remaining claims are reported in the falsification section.

## Deterministic Forensic Verification

Rows run: 11 checks were sealed in `proof.json`. They cover 19 Table 1 rows with percentages, 16 Table 4 cause rows, the overall death row, and the two text claims. I also ran the log-ratio kernel by hand on all 42 printed odds and hazard ratio rows of Tables 2 and 3. Each row's CI midpoint and p-value agree with the printed ratio, so none is a finding. Those 42 rows are not sealed as separate checks because passing ratio rows do not need sealing and the verdict is carried by the sealed percentage checks.

Sealed results:

- Six contingency checks flag printed percentages that do not reproduce from their own printed counts and denominators. Table 1: the CKD stage 3-5 row (all four cells), the overweight diabetes cell (printed 17.7%, computed 17.647%), and the obesity class 1 other/unknown race cell (printed 6.3%, computed 6.248%). Table 4: the other neoplasms total (printed 11.3%, computed 11.364%), the obesity class 2 to 3 metabolic diseases cell (printed 7.3%, computed 7.246%), and the obesity class 2 to 3 musculoskeletal cell (printed 1.5%, computed 0.483%).
- Two claim-consistency checks (matched mode) flag the text statement that the CAD and PAD obesity class 1 p-values are below 0.001 against Table 2, which prints 0.009 and 0.003.
- Two contingency checks pass. Table 1 passing rows (16 rows, 64 cells) and Table 4 passing rows (13 rows, 65 cells) reproduce every printed percentage at its printed precision.
- One contingency check passes for the overall death row (5 cells with at-risk denominators).

Clean checks sealed: 3 (two passing-row percentage checks and the overall death row).

Rows run but not sealed, with reasons:

- Table 1 chi-square and similar p-values: the Table 1 p-values are not restated as kernel checks. Their test is not named in the Methods, so they are not counted.
- Table 2 cirrhosis (OR 1.66, p = 0.02) and CKD (OR 1.22, p = 0.02) ratio rows: the text gives p = 0.019 for cirrhosis. That value and the printed 0.02 agree at two decimals. Consistent, not sealed.
- Table 2 and 3 ratio rows: all 42 reproduce by hand, as above. Not sealed.
- Table 3 any cancer, obesity class 1: printed HR 0.75 (0.56-1.00), p = 0.049. The Results text states that there is no significant difference across groups for any cancer. The statement is a significance claim in prose and no kernel mode tests a decision against a stated threshold. Recorded here, not sealed.
- Abstract: "54.6% were women". The printed sex counts in Table 1 cover the 18,594 cross-sectional patients, where the derived share is 52.9% women (9827 of 18,594). The 54.6% figure is attached in the text to the 13,420 longitudinal cohort, which is not printed in any table. Not bound.
- Results: person-years. The text gives incidence per 1000 person-years for deaths (16.67, 10.11, 7.37 and 8.99). No table prints person-years. The person-years implied by the printed deaths and rates sum to between 64,121 and 64,200 (derived), which contains the printed total of 64,149. Consistent, not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each failing row has a single printed count and a single printed denominator, so the counterfactual is a printed-precision test. For each cell, the exact percentage is the count divided by the printed denominator. A cell reproduces only if the printed value lies within half a unit of the printed precision of the exact value. The derived values are these.

- CKD stage 3-5 (Table 1): 261/2137 = 12.21% (printed 12.3%); 754/4692 = 16.07% (printed 16.3%); 867/5234 = 16.56% (printed 16.7%); 953/6531 = 14.59% (printed 14.7%). Counts that would reproduce the printed value at the printed denominators: lean 262 or 263 (printed count 261); overweight, count 754 reproduces 16.3% at a denominator of 4,612 to 4,639 (printed total 4,692); lean and class 1 were not expanded beyond the integer counts stated above. The printed counts and column totals therefore do not reproduce the printed percentages as a set.
- Diabetes mellitus, overweight (Table 1): 828/4692 = 17.647% (printed 17.7%). A denominator of 4691 or fewer reproduces 17.7%, one patient below the printed group total of 4692. At denominator 4,692, the counts 829 to 832 reproduce 17.7%; the printed count 828 gives 17.6%.
- Other/unknown race, obesity class 1 (Table 1): 327/5234 = 6.248% (printed 6.3%). A count of 330 at the printed denominator would reproduce 6.3%. Printed count 327 does not.
- Other neoplasms (Table 4): 70/616 = 11.364% (printed 11.3%). No integer count at denominator 616 reproduces 11.3%.
- Metabolic diseases, obesity class 2 to 3 (Table 4): 15/207 = 7.246% (printed 7.3%). No integer count at denominator 207 reproduces 7.3%.
- Musculoskeletal and connective tissue, obesity class 2 to 3 (Table 4): 1/207 = 0.483% (printed 1.5%). The row count sums to the printed total (3+2+3+1 = 9), and the printed total percentage 9/616 = 1.46% is consistent with the printed 1.5%, so the count is consistent and the percentage in this cell is not.

For the two claim checks, the counterfactual is the printed table value. Table 2 prints p = 0.009 for CAD and p = 0.003 for PAD in obesity class 1. The text bound of 0.001 is below both, so each comparison fails at a tolerance of 0.001.

No sensitivity bound was run beyond the printed-precision and integer-count tests above. The largest derived gap is 1.02 percentage points (musculoskeletal, obesity class 2 to 3: 0.483 derived against 1.5 printed). The next largest is 0.23 (CKD overweight, 16.07 derived against 16.3 printed).

## Falsification Checks & Alternative Explanations

For each failing percentage, the alternative explanations were tested.

1. A different denominator. The article prints no missing-data note or alternative denominator for the affected rows. For CKD, a slightly smaller denominator in every group (for example, patients with a kidney-function value) would reproduce all four percentages, but no such denominator is stated. For CKD, the implied denominators fall in ranges that contain no printed group total. For the overweight diabetes cell, the alternative denominator of 4691 is one below the printed total, and no other printed denominator is in range.
2. A different rounding convention. The gaps run from 0.052 to 1.02 percentage points, against a half-unit tolerance of 0.05. Three of the smallest misses (17.647 printed as 17.7, 6.248 as 6.3, 7.246 as 7.3) would fit rounding upward, but 11.364 printed as 11.3 would fit only rounding downward, and the 134 percentage cells in the passing checks follow ordinary rounding. No single convention reproduces the set. These four misses are recorded as minor rounding-level findings; the CKD row and the musculoskeletal cell are larger.
3. A count error rather than a percentage error. For the musculoskeletal cell, the count sums to the printed total, so the percentage is the value that does not reproduce.

For the two text claims, the alternative is that the text phrase refers to a different comparison or threshold. The text names the obesity-class-1 comparison, the same population and adjustment as Table 2, and says all values are below 0.001. Table 2 prints a value above that bound for both cells.

Statements that reproduce from printed numbers (derived, not sealed): the lean group's Caucasian share is 80.7% (1724 of 2137), and the lean-group share of the 18,594 cross-sectional patients is 11.5%, consistent with the abstract's approximately 11%. The lean-group male share is 41.2% (881 of 2137), so the female share is 58.8%.

Statements that disagree with the printed tables, reported here and not sealed because they are prose counts or decisions with no kernel mode:

- Results, any cancer: "no significant difference across the groups" against Table 3, where class 1 obesity has p = 0.049.
- Abstract, "54.6% were women", as discussed above.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of nine printed percentages that do not reproduce, and two printed p-values that contradict a text statement. Each finding is recorded as provisional, as the brief requires, with a headline impact of does-not-affect-headline. None of the findings changes the direction of the mortality comparison, the sign or size of the reported hazard ratios, or the sample sizes.

The audit covers only the printed tables and the printed text of the cached JATS record. It does not cover the supplementary tables, the figures, the person-years data, the competing-risk and Cox model outputs, or the raw data. Several Results numbers depend on material that is not printed, so they could not be checked. Nothing in this report asserts a cause for any printed value, and nothing in it describes the intent of the authors. The statements above are limited to what the printed numbers do and do not reproduce.
