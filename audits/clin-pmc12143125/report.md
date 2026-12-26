# Audit Report: Safety and efficacy with esketamine in treatment-resistant depression: long-term extension study.

- Work ID: `clin-pmc12143125`
- Track: `clinical-trials`
- DOI: `10.1093/ijnp/pyaf027`
- PMCID: `PMC12143125`
- Journal: The international journal of neuropsychopharmacology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12143125, recorded in `source_snapshot.json`. The cached XML holds the main text, the Methods, the Results, the Discussion, both Tables and the Figure legends. The Supplementary Material (Tables S1 to S7, Figures S1 to S18 and the Supplementary Methods and Results) was not retrieved, so no value printed only in the supplement was tested. The study is an open-label, single-arm, long-term extension (SUSTAIN-3) of intranasal esketamine plus an oral antidepressant in adults with treatment-resistant depression, conducted from June 2016 to December 2022. The paper enrolled 1148 participants (458 entering through induction and 690 entering optimization or maintenance directly) and reports 3777 cumulative patient-years of exposure. The work metadata lists the registry identifiers NCT02782104 and NCT03434041; the registry records were not retrieved and no registry comparison was made.

## Audited Claims & Verbatim Quotes

The claims tested were the percentages in Table 1 (baseline demographics), the percentages in Table 2 (adverse events occurring in at least 10% of participants), and the percentage printed in the Results for the PHQ-9 moderately severe to severe category at baseline. Quotes below are verbatim from the cached source.

- Table 1 header and sex row: "Male 384 (33.4) Female 764 (66.6)", with "N = 1148".
- Table 1 race row: "Not reported 22 (1.9)" and "Asian 45 (3.9)".
- Table 1 employment row: "Other 174 (15.2)", with "Any type of unemployment 281 (24.5)".
- Table 1 hypertension history row: "Yes 271 (23.6) No 877 (76.4)".
- Table 1 region row: "Europe 486 (42.3)".
- Table 2 rows: "Headache 424 (36.9%)" through "Hypoesthesia 116 (10.1%)", with "Participants with adverse event(s) 1089 (94.9%)".
- Results PHQ-9 sentence: "decreased from baseline (56.5%, 258/456) to endpoint of the induction phase (20.5%, 93/454)".
- Methods: "were summarized by standardized Medical Dictionary for Regulatory Activities (MedDRA) preferred term".

## Deterministic Forensic Verification

Seven kernel checks were sealed (contingency checks with printed counts, printed denominators and printed percentages).

1. `chk-t1-sex`: sex, 384 and 764 over 1148. Reproduces (33.45% and 66.55%, printed 33.4 and 66.6).
2. `chk-t1-race`: seven race categories, 45, 45, 1, 996, 10, 29 and 22 over 1148. The counts sum to 1148, and each count reproduces its printed one-decimal percentage.
3. `chk-t1-employment`: 693, 281 and 174 over 1148. The counts sum to 1148. Reproduces (60.4, 24.5 and 15.2 percent).
4. `chk-t1-htn-history`: 271 and 877 over 1148. Reproduces (23.6 and 76.4 percent).
5. `chk-t1-region`: 486, 343 and 319 over 1148. The counts sum to 1148. Reproduces (42.3, 29.9 and 27.8 percent).
6. `chk-t2-ae-incidence`: 24 printed counts in Table 2 (the any-adverse-event row and 23 event terms) over 1148. Not a partition, so no total is tested. All 24 percentages reproduce at one decimal.
7. `chk-phq9-baseline-moderate`: 258 of 456 printed as 56.5%. Does not reproduce: 258 of 456 is 56.58%, which prints as 56.6. This is the one sealed finding.

Rows run: 7 kernel checks covering 5 Table 1 blocks, 24 Table 2 rows and 1 Results row. Rows sealed: 7. Of these, 6 reproduce and 1 is a finding.

Hand-recomputed values that reproduce and were not sealed, because they carry no second printed count or are single-row statements: the age 65 or older count of 122 (10.6%), the 9 deaths (0.8%), the 216 serious adverse events (18.8%), the 23 depression-related serious events (2.0%), the 28 suicidality-related serious events (2.4%) whose parts 15, 11, 1 and 1 sum to 28, the 74 adverse-event discontinuations (6.4%), the 8, 6 and 5 discontinuations for elevated blood pressure, depression and dissociation (0.7%, 0.5%, 0.4%), the 36 persistent dissociation events (3.1%), the 94 sedation participants (8.2%), the 75 markedly elevated blood pressure participants (6.5%), the 79, 24, 16 and 1 blood pressure terms, the dosing-session rates (10.4% of 3526, 4.4% of 130976, 3.0% of 3526, 1.0% of 130976, 3.6% of 3526, 1.0% of 130976), the clinically relevant sedation rates (6.1% of 458, 7.2% of 1110), the oxygen saturation counts (5 of 458, 9 of 1110, 4 of 1148), the efficacy and remission percentages (15.0% of 439, 49.2% of 455, 35.6% of 455, 48.5% of 788, 49.6% of 1110), the PHQ-9 percentages (19.8% of 454, 32.2% of 785, 33.9% of 1110, 20.5% of 454, 16.2% of 1110), the SDS percentages (44.8% of 388, 54.7% of 1084, 22.9% of 388, 37.0% of 1084), the exposure categories (728, 496 and 322 over 1148), the cumulative-duration categories (991, 867, 777, 582, 432 and 111 over 1148) and the 76769 of 79118 same-day resolutions (97%). Each of these was recomputed with exact division and rounded half-up at the printed precision.

Hypertension-history subgroup percentages (6.6% and 1.5% for systolic blood pressure of 180 or more; 9.2% and 3.6% for diastolic blood pressure of 110 or more) have printed denominators of 271 and 877 but no printed numerators, so they were not sealed. The values are attainable: 18 of 271 is 6.64%, 13 of 877 is 1.48%, 25 of 271 is 9.23% and 32 of 877 is 3.65%.

Count-only sums reproduce and are not substantive checks: 1148 = 458 + 690; 3777 = 2769 + 1008; 9 = 3 + 2 + 1 + 1 + 1 + 1 deaths; 28 = 15 + 11 + 1 + 1 suicidality events; 74 discontinuations as a sum of event categories is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The finding concerns the printed PHQ-9 percentage at baseline. With the printed denominator of 456, the attainable percentages near 56.5 are 56.36% (257 of 456) and 56.58% (258 of 456). The printed value of 56.5 is therefore not produced by any count over 456 at one decimal. The half-unit tolerance at one decimal is 0.05 percentage points, and the gap of 0.08 points is outside it. The only count that reproduces 56.5 with a printed-style rounding is 258 of 457 (56.46%), and the paper does not print a denominator of 457 anywhere in the cached text. The counterfactual value of 258 is the printed count; the denominator the printed percentage implies is 457, which is one more than printed.

The same sentence's second and third percentages, 20.5% (93 of 454) and 16.2% (180 of 1110), reproduce at their printed denominators, so the mismatch is confined to the baseline figure.

Values in this report are printed, derived or read off a figure image as follows. Every count, denominator and percentage is printed in the cached text or in Table 1 or Table 2. Every recomputed percentage, rate and candidate denominator was derived by exact arithmetic. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Each benign alternative was considered before sealing the PHQ-9 finding. A different baseline denominator (457) would reproduce 56.5%, but no 457 is printed. A numerator shift (257 or 259) does not reproduce the printed value over 456 or 457 (257 of 456 is 56.36%; 259 of 456 is 56.80%). A rounding convention (half-even instead of half-up) does not change any of these values, because 56.58% is not near a rounding boundary. The finding is sealed with the headline impact recorded as not affecting the headline, because the PHQ-9 sentence is a secondary description and the headline claims rest on the safety tables, which reproduce.

Unsealed items, each with the reason:

- Suicide attempts. The Results report 15 serious adverse events related to suicidality that include suicide attempt (1.3%). The Discussion reports 16 patients who attempted suicide (1.4%). Both percentages match their own counts over 1148. The two counts are not stated to describe the same events, so they were not compared as a matched claim.
- Suicide attempt rate. The Discussion gives 0.423 per 100 patient-years for 16 attempts. The recomputed value is 16 divided by 3777, or 0.4236 per 100 patient-years. The printed value differs from the recomputed value by 0.0006, which is more than the half-unit of 0.0005 at three decimals. No kernel mode tests a person-time rate, so this was not sealed. The suicide death rate (1 death, 0.0265) and all-cause mortality rate (9 deaths, 0.238) reproduce.
- Exposure. The abstract gives a mean exposure of 42.9 months for 1148 participants and a total of 3777 cumulative patient-years. The product of the first two is about 4104 patient-years. The combined-study figures show the same pattern (48.3 months, 4247 patient-years, product about 4621). The paper does not define how patient-years were accumulated under intermittent dosing, so the two measures may not be the same quantity and this is not sealed.
- Cognitive subgroups. The Results report about 965 participants under 65 and about 120 aged 65 or older, while Table 1 reports 122 participants aged 65 or older. The approximate symbols mean these are not exact counts, so no test was applied.
- Discontinuation for lack of efficacy (5.3%) is printed only as a percentage with no count, so it could not be tested.
- The SUSTAIN-2 remission comparison (47%) and the literature rates cited in the Discussion were not retrieved and were not tested.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the cached JATS XML. The Supplementary Material was not retrieved, so the supplementary tables that hold exact P values, per-dose breakdowns and cognitive effect sizes were not tested. No registry record was compared with the paper's outcomes.

The sealed finding is a single secondary percentage. It does not show which denominator the authors used or whether the printed count is wrong. The six reproducing checks show that the demographic and adverse-event percentages agree with their printed counts at the printed precision.

Percentages with no printed counts were not tested by any kernel mode, and the per-patient-year rate in the Discussion was recorded as unsealed. The verdict makes no statement about the clinical efficacy or safety of esketamine, the interpretation of the cognitive findings, or the authors' intent.
