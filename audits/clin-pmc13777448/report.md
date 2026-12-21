# Audit Report: The Peezy Device Compared With Midstream Clean Catch in an Obstetric Population: A Randomized Controlled Trial.

- Work ID: `clin-pmc13777448`
- Track: `clinical-trials`
- DOI: `10.1055/a-2884-8743`
- PMCID: `PMC13777448`
- Journal: American journal of perinatology

## Target Work & Canonical Source Anchors

- `pmc_pmc13777448` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13777448&retmode=xml` (SHA-256: `e5743868cae43f6334c420b1e997a84e05027024f7b2c398edf604c4d3cd78b6`)

This is a two-arm randomized controlled trial of a urine collection device (Peezy) against standard midstream clean-catch collection. It was run at one academic obstetric clinic (Loyola University Medical Center) between August 2022 and January 2024. The paper gives the registration as NCT 05554081. Eligible participants were English-speaking patients over 18 years old, under 20 weeks' gestation, randomized 1:1 by random block allocation. The printed flow is 801 screened, 549 eligible, 258 randomized, and 218 analyzed (119 control, 99 Peezy). The primary outcome is urine culture contamination. The JATS full text above is the only source used. The precheck found no supplementary files for this article, and the trial registry record was not retrieved.

## Audited Claims & Verbatim Quotes

The abstract states the primary result as: "61.3% ( n = 73/119) for control participants and 52.5% ( n = 52/99) for Peezy participants (odds ratio = 0.7, 95% confidence interval: 0.4-1.2; p = 0.19)".

Further printed claims audited were the level-of-contamination p-values (0.44 overall, 0.69 for BMI below 30, 0.52 for BMI 30 or above), the asymptomatic bacteriuria (ASB) p-values (0.99 overall, 0.60 and 0.46 by BMI stratum), the interaction p of 0.69 stated in the Results text, the Table 1 race, ethnicity, insurance, mean age and mean BMI blocks, and the Table 3 repeat-sample counts. Table-row quotes were extracted with the desk quote tool, for example "Control 46 (38.7%) 50 (42.0%) 23 (19.3%)" from Table 2 and "Control 70 (95.9%) 3 (4.1%)" from Table 3.

## Deterministic Forensic Verification

Rows run: 15 kernel rows; rows sealed: 15, all REPRODUCED_CLEAN. Thirteen are contingency reconciliations (chk-1 to chk-13) and two are subgroup weighted-mean conservation checks (chk-14, chk-15). Sealed rows are listed in proof.json.

- chk-1: primary 2x2 table (73 of 119 contaminated, 52 of 99 contaminated). The printed 61.3% and 52.5% reproduce, and the printed p of 0.19 reproduces under the uncorrected chi-square (derived p 0.1899; Wald p 0.1906).
- chk-2 and chk-3: ASB by BMI stratum, Fisher exact p of 0.60 (BMI below 30, derived 0.596) and 0.46 (BMI 30 or above, derived 0.463).
- chk-4: overall ASB counts (12 of 119 control, 10 of 99 Peezy). Row percentages reproduce. The printed overall p of 0.99 is not sealed (see below).
- chk-5 to chk-7: Table 2 level-of-contamination counts (overall, BMI below 30, BMI 30 or above). Each reconciles to its row and column totals. The printed percentages reproduce except one value, listed below.
- chk-8 to chk-10: Table 3 repeat-sample counts (overall, BMI below 30, BMI 30 or above). Each reconciles. The contaminated denominators (73, 52, 35, 27, 38, 25) match the Table 2 contamination counts, for example 50 + 23 = 73.
- chk-11 to chk-13: Table 1 race, ethnicity and insurance count blocks. Each reconciles to 119, 99 and 218. The printed percentages reproduce except one value, listed below.
- chk-14 and chk-15: Table 1 weighted-mean conservation for age (29.6 and 29.9 give 29.7) and BMI (30.0 and 29.9 give 30.0), including the pooled SD identity. Both are the sibling variables with printed means and SDs, and both reproduce.

Sibling rule: every split of each Table 2 and Table 3 block (overall, BMI below 30, BMI 30 or above) was run. No sibling split failed.

Derived values that were not sealed:

- Level-of-contamination p-values. The chi-square test gives 0.422, 0.661 and 0.496 for overall, BMI below 30 and BMI 30 or above. The exact Fisher-Freeman-Halton test, enumerated over all tables with the same margins, gives 0.438, 0.692 and 0.517. These round to the printed 0.44, 0.69 and 0.52. The kernel has no exact r x c test, so these rows are reported here and not sealed.
- Interaction p of 0.69. A grouped logistic regression on the four arm-by-BMI cells gives an interaction coefficient of -0.228 (SE 0.577), a Wald p of 0.692, and a likelihood-ratio chi-square of 0.157 (p 0.692). The kernel has no logistic-interaction check, so this is not sealed.
- Stratum odds ratios, derived from the printed counts: Peezy versus control 0.77 for BMI below 30 and 0.61 for BMI 30 or above. The arm odds ratio adjusted for BMI alone is 0.71.

Printed versus derived: every count and percentage in the sealed checks is printed in the paper. Sums, odds ratios, confidence limits and p-values beyond the printed values are derived. No value was read from a figure image. The CONSORT diagram and the bar chart were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the printed flow from randomization to the primary contamination outcome. The primary contrast is 73 of 119 contaminated under clean catch against 52 of 99 under Peezy. The derived Peezy-to-control odds ratio is 0.697, which rounds to the printed 0.7. Its Wald 95% interval is 0.41 to 1.20, which rounds to the printed 0.4 to 1.2.

The printed p of 0.19 depends on the test variant. The uncorrected chi-square gives 0.190 and the Wald test gives 0.191. The Yates-corrected chi-square gives 0.241 and the two-sided Fisher exact test gives 0.217. The Results text does not name the test, so the printed value matches the uncorrected or Wald version only.

For the comorbidity percentages in Table 1, the printed values reproduce only under denominators the table does not state. The printed 13.4% for pregestational diabetes in the total column is 15 of 112 (13.39%), not 15 of 218 (6.88%). The printed 14.3% for chronic hypertension is 14 of 98. The arm-level values are 9 of 67 (13.4%, control), 6 of 45 (13.3%, Peezy), 9 of 59 (15.3%, control) and 5 of 39 (12.8%, Peezy). Under the stated valid N of 218, the Results sentence describing 13.4% as the incidence of pregestational diabetes does not reproduce.

For the Table 3 cell printed as 42.4% (total "No" for BMI below 30), the value reproduces only with a denominator of 139, which is not printed anywhere in the paper. The same row and column give 59 of 62 (95.2%).

Rounding bounds on the weighted means: with each printed subgroup mean allowed a half-unit of rounding, the feasible total mean for BMI spans 29.90 to 30.00, so the printed 30.0 sits at the upper edge of its range. For age, the feasible range is 29.69 to 29.79, and the printed 29.7 lies inside it.

## Falsification Checks & Alternative Explanations

The following alternatives were tested or considered.

1. Test family for the primary p. As described above, only the uncorrected chi-square and Wald variants give 0.19. The paper's Methods describe a multivariable logistic model for the primary aim. The printed odds ratio of 0.7 matches the unadjusted two-by-two value (0.697). The BMI-adjusted grouped model gives 0.706 under a model with arm and BMI terms only. The printed value therefore matches the unadjusted calculation.
2. Comorbidity denominators. Two alternatives were considered: a valid-subset denominator (112 and 98 patients) and the stated N of 218. The subset reading reproduces every printed comorbidity percentage. The stated N does not. The paper does not describe the subset, so this is recorded as unresolved and not counted.
3. Rounding-only discrepancies, not counted. Each of these misses its half-unit bound by less than 0.2 point: Table 1 insurance, private total printed 47.3% (computed 47.25%, which rounds to 47.2%); Table 2 BMI below 30, control major contamination printed 10.5% (computed 10.45%, which rounds to 10.4%); Table 3 Peezy repeat sampling printed 3.9% (computed 3.85%, which rounds to 3.8%); Results text 258 of 549 printed as 46.9% (computed 46.99%, which rounds to 47.0%).
4. Printed-truncation pattern, not counted. The overall ASB p is printed as 0.99. The uncorrected chi-square gives 0.9967 and the Fisher test gives 1.00. The printed value matches a truncation of 0.9967.
5. Single-cell typo, not counted. The Table 3 total "No" cell for BMI below 30 is printed as 42.4%. The correct value is 95.2% (59 of 62). The adjacent cells (34 of 35 and 25 of 27) and the row total of 62 contradict the printed value.
6. Exact versus chi-square level p-values. The printed level-of-contamination p-values match the exact Fisher-Freeman-Halton test and not the chi-square test. The decision at each stratum is the same under both, so this is not counted.
7. Power statements. The Methods state 39 per group gives 81.0% power for a 60% reduction (BMI 30 or above) and 56 per group gives 80.5% power for a 50% reduction (BMI below 30). These assume a 58% baseline. Under that baseline and an exact two-sided Fisher test at alpha 0.025, the derived powers are 77.9% and 77.3%. The stratum-specific baseline and the simulation method are not stated, so these values are not counted.
8. Analysis population. The Study Design says the analysis follows the intention-to-treat principle. The Discussion says the study is "strengthened by its per-protocol analysis." The analyzed sample is 218 of 258 randomized. The paper itemizes 15 Peezy withdrawals and gives no control-arm withdrawal count, so the 40 participants not analyzed are not fully accounted for.
9. Summary statistic. The Methods describe demographic continuous variables as median (interquartile range). Table 1 prints mean (SD) for age and BMI. The mean checks reproduce, but the Methods description does not match the table.
10. Power adequacy in the Discussion. The Discussion calls the study adequately powered. The design assumed relative reductions of 50% and 60%. The observed relative reductions are 14.4% overall (52.5 divided by 61.3), 12.3% for BMI below 30 (45.8 divided by 52.2) and 14.5% for BMI 30 or above (62.5 divided by 73.1). Post hoc power was not computed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on 15 sealed checks: the printed counts, the printed percentages for the sealed rows, and the primary, ASB and mean-conservation values reproduce. The verdict does not assess trial conduct, the device, the clinical conclusions, or the appropriateness of the statistical model. The audit used only the printed aggregate tables and text from the JATS full text. No individual-level data were available.

Several values were derived from the printed counts and are not sealed checks: the level-of-contamination exact p-values, the interaction p-value, the stratum odds ratios and the power figures. The trial registry record (NCT 05554081) and the figure images were not retrieved. No value was read from a figure. The verdict does not decide the intention-to-treat versus per-protocol question, the unstated comorbidity denominators, or the power assumptions, which are recorded above as unresolved.
