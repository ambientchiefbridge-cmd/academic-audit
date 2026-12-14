# Audit Report: Association between Lipoprotein(a) and diet quality with cardiovascular disease risk: the multi-ethnic study of atherosclerosis

- Work ID: `nutr-pmc13261220`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajpc.2026.101627`
- PMCID: `PMC13261220`
- Journal: American Journal of Preventive Cardiology

## Target Work & Canonical Source Anchors

- `pmc_pmc13261220` (`jats_xml`): cached PMC full text for PMC13261220 (SHA-256 recorded in the sealed source snapshot)

The paper is a short report from the Multi-Ethnic Study of Atherosclerosis (MESA), a prospective cohort of 6814 adults aged 45 to 84 at baseline. The analysed sample is 6400 participants. Participants were divided into four groups by lipoprotein(a) (50 mg/dL cut-point) and by the Alternative Healthy Eating Index (top quintile as a healthy diet). Table 1 gives baseline characteristics by group, and Table 2 gives events, incidence rates, and hazard ratios from three nested Cox models plus a fourth model. The audit used only the cached JATS full text. The Kaplan-Meier figure (Fig. 1) was not read, and no supplementary data were available for this paper.

## Audited Claims & Verbatim Quotes

The Results state the sample and group sizes: "A total of 6400 participants were included (mean age 62.3 ± 10.2 years; 52% female). Of these, 1274 (20%) had elevated Lp(a) concentrations (≥50 mg/dL), and 1284 (20%) had healthy diets."

Table 1 prints the female count and percentage for each group as "650 (63.5)", "1960 (47.8)", "192 (73.8)", and "566 (55.8)". The table footnote gives the reporting convention: "Categorical variables displayed as total count (%)."

Table 2 prints the events and percentage for each group, for example "111/1024 (10.8)", and gives the primary model 3 hazard ratios "1.47 (1.13, 1.90); 0.004" for Group 4. The Methods section describes the model: "Cox proportional hazards (CPH) models were used to evaluate the association between Lp(a), diet, and ASCVD events."

## Deterministic Forensic Verification

Four checks were run and sealed. Values are labelled as printed (read from the paper), derived (computed here from printed values), or rounding bound (computed across the printed precision).

Two contingency checks recompute percentages in the tables. The first (Table 1, female) uses the printed group sizes (1024, 4102, 260, 1014) and the female counts (650, 1960, 192, 566). The derived percentages are 63.48, 47.78, 73.85, and 55.82, which round to the printed 63.5, 47.8, 73.8, and 55.8. The group sizes sum to 6400 (derived), matching the stated total. The second (Table 2, events) uses the printed event counts (111, 485, 33, 137). The derived percentages are 10.84, 11.82, 12.69, and 13.51, which round to the printed 10.8, 11.8, 12.7, and 13.5. The four event counts sum to 766 (derived), matching the Results text.

Two regression-consistency checks recompute the p-value from the printed hazard ratio and its 95 percent interval. The check works on the log-hazard scale. For Model 2, Group 4 (HR 1.48, 95% CI 1.14 to 1.91, printed p 0.003), the derived Wald z is about 2.98 and the derived two-sided p is 0.0029. For Model 3, Group 4 (HR 1.47, 95% CI 1.13 to 1.90, printed p 0.004), the derived z is about 2.91 and the derived p is 0.0036. Both round to the printed values. Rounding bounds from the printed two-decimal hazard ratio and interval limits give p ranges of 0.0023 to 0.0036 and 0.0030 to 0.0045, which contain the printed values.

Each of the four checks reproduces its printed value. None produced a discrepancy that counts as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram lays out the four joint groups with their printed sizes, event counts, and primary-model hazard ratios. The sensitivity question for the hazard-ratio p-values is how much rounding in the printed two-decimal hazard ratios and interval limits can move the derived p. Across the printed precision, the derived p for Model 3, Group 4 ranges from 0.0030 to 0.0045 (rounding bound), so the printed 0.004 is reproduced without any counterfactual value. No counterfactual scenario was needed to reproduce a printed value.

Rounding bounds were also computed for every hazard-ratio row in Table 2 (all four models and four groups, twelve rows with a printed p). Each derived p range contains the printed p. The widest difference between a derived point value and the printed p is about 0.014 absolute, for Model 1, Group 2 (printed 0.356, derived 0.370) and Model 1, Group 3 (printed 0.468, derived 0.482). Both differences are below the 0.2-point tolerance and are recorded as discrepancies that were not counted, as the Falsification section explains.

## Falsification Checks & Alternative Explanations

The percentage checks depend on the printed denominators. An alternative explanation for a small percentage mismatch would be a different denominator, such as the number of participants with complete covariates. The paper does not describe missing-data handling in the Methods, so this alternative could not be tested. The printed percentages match the full-group denominators, which is the reading the paper's own totals support.

The hazard-ratio checks are Wald-type checks built from the printed interval. They do not test whether the Cox assumptions hold. The paper states that proportional hazards were assessed with Schoenfeld residuals and that no significant violations were observed, but the residual tests are not printed and were not reproduced. The model 3 p-value for Group 2 (printed 0.036, derived 0.041) is inside its rounding range, so it is not a discrepancy.

Discrepancies that were seen but not counted:

- The text states that 52% of the sample is female. The printed counts sum to 3368 female participants out of 6400 (derived 52.6%). The printed 52% matches a truncated value rather than a rounded one. This is a printed-truncation pattern and was not counted.
- Table 1, Hispanic, Group 1: printed 19.1%, derived 19.04% (195/1024). The gap is 0.01 point, below the 0.2-point tolerance, so it was not counted.
- Table 1, Lipid-lowering therapy, Group 2: printed 15.1%, derived 15.04% (617/4102). Gap 0.01 point, not counted.
- Table 1, Lipid-lowering therapy, Group 3: printed 21.6%, derived 21.54% (56/260). Gap 0.01 point, not counted.
- Model 2 is described in the Methods as adjusted for age, gender, and race. The Table 2 footnote describes it as adjusted for age, sex, race, and ethnicity. Model 3 is described in the Methods as tobacco use and physical activity, and in the footnote as pack-years and physical activity. These are wording differences and were not counted.
- Model 1 hazard-ratio p-values for Group 2 (printed 0.356, derived 0.370) and Group 3 (printed 0.468, derived 0.482). Both derived values sit inside the rounding range of the printed hazard ratio and interval limits, and the differences are below the 0.2-point tolerance, so they were not counted.
- The Results report separate models with Lp(a) of 50 mg/dL or more (HR 1.20, p = 0.044) and healthy diet (HR 0.81, p = 0.027). Those models are not printed in any table, so they could not be recomputed. The HR 0.81 and HR 1.20 are reported without confidence intervals.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, scoped to four sealed checks: two percentage checks in Tables 1 and 2 and two hazard-ratio p-value checks in Table 2. The Cox models were not refitted, because participant-level data are not in the paper. The interaction test, the proportional-hazards residual tests, the Kaplan-Meier figure, and the separately reported Lp(a) and diet models have no printed numbers that were recomputed here. The verdict does not address exposure measurement from a single food-frequency questionnaire, residual confounding, or the interpretation of additive versus synergistic effects. Those are limitations the paper itself lists in part, and they are outside the scope of a deterministic recomputation.
