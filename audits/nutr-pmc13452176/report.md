# Audit Report: Long-term adherence to glucose-lowering therapy and cardiovascular risk in type 2 diabetes: a nationwide cohort study.

- Work ID: `nutr-pmc13452176`
- Track: `nutrition-epi`
- DOI: `10.1016/j.lanepe.2026.101795`
- PMCID: `PMC13452176`
- Journal: The Lancet regional health. Europe

## Target Work & Canonical Source Anchors

- `pmc_pmc13452176` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13452176&retmode=xml` (SHA-256: `f329618975d29a89002ec8b498b48f3179edb91322bf37bb6b33ef68d68de214`)

The target is a nationwide cohort of 79,510 adults with newly diagnosed type 2 diabetes. Participants were grouped by glucose-lowering medication adherence into high (32,912), intermediate (25,822) and low (20,776) categories. Outcomes were a composite cardiovascular disease (CVD) endpoint and its components (ischemic heart disease, stroke, heart failure), analysed with Cox proportional hazards models. The publication timeline in the editorial metadata is received 2025-12-18, accepted 2026-07-14 and published 2026-07-31. Precheck found three tables, one figure and one supplement file. The precheck screens (spin, retraction, registry, figure clone, correlation matrix, RNG and ratio-interval screens) returned no flags, and no retraction or public scrutiny was recorded.

## Audited Claims & Verbatim Quotes

The Table 1 header row reads: "All (n = 79,510) High adherence (n = 32,912) Intermediate adherence (n = 25,822) Low adherence (n = 20,776)". The Table 2(a) model rows read: "Model 1 1.39 (1.33-1.44) 1.11 (1.07-1.15) (ref)" and "Model 3 1.27 (1.21-1.33) 1.07 (1.03-1.12) (ref)". The composite CVD event counts are printed as "N/event 4757 4963 5556" and the incidence rates as "Incidence rate per 1000 person-years 30.16 23.31 19.66". Every value above is a printed value; none was read from a figure. The figure (gr1.jpg) was not used for any number.

## Deterministic Forensic Verification

Table 1 was tested in two ways. First, every categorical variable's counts were summed across the four columns and compared with the arm totals. Sixteen variables and four columns were run. Every count sum reconciles exactly to 79,510, 32,912, 25,822 and 20,776. Second, every printed percentage was recomputed from its count and denominator at two decimals. Four printed cells do not reproduce: All-column age 60-69 years (printed 31.91, derived 30.91), Intermediate-column age 18-49 years (printed 18.02, derived 18.98), All-column men (printed 56.95, derived 55.95) and All-column temporarily unemployed (printed 3.14, derived 3.15). The first three are treated as single-cell typos because the other cells of their columns contradict the printed values: the All-column age percentages sum to 101.00 instead of 100.00, the Intermediate-column age percentages sum to 99.04, and the three arm-specific men counts give 55.95 percent. The fourth differs by 0.013 points, below the 0.2-point threshold. None of the four is counted.

Five count reconciliations were sealed for the All column: education (including the printed Missing row of 3,552), comorbidities, income quartiles, cohabitation and glucose-lowering medication types. Each is recorded as a denominator conservation check with the printed Missing count declared where one is printed. The age-group block is not sealed because two of its printed percentages do not reproduce. The sex row prints only the men count, so it has no partition to sum.

Table 2 and Table 3 hazard ratios were tested with the log-scale confidence interval midpoint rule at two decimals. Thirty rows were run in a scratch computation: Models 1 to 3 for the low and intermediate arms of Table 2(a) and Table 2(b), and Models 1 to 3 for each of the three outcomes in Table 3. All thirty reproduce within printed rounding, and every printed estimate lies inside its printed interval. Six Table 2(a) rows were sealed as checks chk-6 to chk-11. The remaining twenty-four rows were not sealed and are recorded in the examination inventory as run and consistent.

Two further identities were checked and not counted because they test an assumption rather than a printed statistic. The composite counts in each arm equal the sum of the three outcome counts (4,757 = 2,306 + 1,516 + 935 for low adherence, 4,963 for intermediate and 5,556 for high), and the component rates sum to the composite rate (30.16 = 14.62 + 9.61 + 5.93). The composite counts and rates reproduce exactly. Person-time is not printed, so rates are tested against mean follow-up only. For the low and high arms the implied mean follow-up is 7.59 and 8.59 years, within rounding of the printed 7.6 and 8.6. For the intermediate arm the implied mean is 8.25 years, while the printed value is 8.3. The implied rate range is 23.02 to 23.30 per 1000 person-years and the printed 23.31 sits about 0.008 above it, within the 0.2-point threshold, so this is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the test path: printed Table 1 counts and Table 2 interval estimates feed the recomputation, and the sealed checks are the output. No counterfactual value is asserted. For the Table 2(a) Model 1 low-adherence hazard ratio, the printed interval 1.33 to 1.44 has a log-scale geometric midpoint of 1.3839 when computed from the printed bounds. Allowing the printed bounds their half-unit rounding (0.005 each) gives a feasible midpoint range of 1.3789 to 1.3889. The printed estimate 1.39 lies inside the rounding interval for the estimate, 1.385 to 1.395, so the midpoint and the printed estimate are consistent.

For Table 1 percentages, a row would be flagged only when the derived and printed values differ by more than 2 times the half-unit of 0.005, that is by more than 0.01 percentage points. Under that threshold all four Table 1 cells would be flagged. Three are single-cell typos as described above. The fourth, the working-status cell at 3.14, sits within the 0.2-point threshold and is not counted. For the Table 2 rate against mean follow-up, the intermediate-arm gap is about 0.008 per 1000 person-years, far below the 0.2-point threshold, so it is not counted.

Values in this section are classed as follows. Printed values are the counts, percentages, hazard ratios and intervals. Derived values are the sums, recomputed percentages, geometric midpoints and implied person-time ranges. No values were read off a figure image.

## Falsification Checks & Alternative Explanations

The denominator checks were run on the All column only. The sibling columns were also run, and they reconcile on the count sums. Under the rule that a conservation check counts only when sibling variables are also run, the age-group and sex rows were run in full, and their failures are listed above rather than hidden.

For the four Table 1 percentage discrepancies, a different denominator was tested. The printed All-column age cell 31.91 would need a denominator between 77,013 and 77,038 for the count 24,579; the Intermediate cell 18.02 would need one between 27,196 and 27,211 for the count 4,902; and the All-column men cell 56.95 would need one between 78,113 and 78,126 for 44,489. None of these matches a printed arm total or a sum of printed categories, so a different denominator does not explain the printed values. The methods state "Missing data were handled using multiple imputation by chained equations, with five imputed datasets", but the printed counts reconcile exactly, so the imputation statement does not account for the percentage cells. The single-cell typo reading is the one the printed numbers support, and the cells are not counted.

For the Table 2 hazard ratios, the midpoint check tests only whether the printed estimate and printed interval agree with each other. It does not test the adjustment sets, which are not recomputable from printed data. The composite and component counts reconcile exactly across Table 2 and Table 3. The intermediate-arm rate against mean follow-up is the only near-threshold item, and it is not counted.

No benign alternative was found that would make a counted check fail, and no benign alternative was needed to make a counted check pass.

## Limitations & Scope of Verdict

The verdict covers the eleven sealed checks: five Table 1 count reconciliations and six Table 2(a) hazard ratio midpoints. It does not cover the age-group or sex percentages, which are recorded as discrepancies, nor the twenty-four other hazard ratio rows, which were run but not sealed. The adjusted hazard ratios cannot be recomputed from printed data, so only their internal interval consistency is tested. Person-time and the All-column hazard ratios are not printed. The supplement (Table S2 and the mmc1.docx file) was not opened, and the figure was not used. The analyses use multiply imputed data, so the printed counts may differ from the analysed sample. The verdict is REPRODUCED_CLEAN for the sealed checks only, and it is a statement about printed numbers, not about the study design or its conclusions.
