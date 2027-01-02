# Audit Report: Virtual Coach-Guided Online Acceptance and Commitment Therapy for Chronic Pain: Pilot Feasibility Randomized Controlled Trial.

- Work ID: `psyc-pmc11584538`
- Track: `psych-behavior`
- DOI: `10.2196/56437`
- PMCID: `PMC11584538`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

The audited article is a stage IB pilot feasibility randomized controlled trial of a virtual coach-guided online Acceptance and Commitment Therapy program for veterans with chronic pain (VACT-CP, n=20) compared with a waitlist plus treatment-as-usual group (WL+TAU, n=22), 42 randomized participants in total. The full text was taken from the cached PMC JATS record. The trial registration, NCT03655132, was taken from the cached ClinicalTrials.gov JSON record, including its posted baseline and outcome results. The registry lists enrollment of 42 as an actual count, which matches the paper.

Two anchors were used: the PMC full-text XML (`pmc_pmc11584538`, SHA-256 recorded in `source_snapshot.json`) and the ClinicalTrials.gov record (`ctgov_nct03655132`). Table 1 (baseline characteristics), Table 2 (baseline differences in secondary outcomes), Table 3 (module completion), Table 4 (qualitative themes, not numeric) and Table 5 (pre-post secondary outcomes) were read in full. Figure 1 (participant flow) is a figure image and was not read numerically. The supplement listed in the cache was not retrieved.

## Audited Claims & Verbatim Quotes

The claims tested are the baseline group sizes and percentages in Table 1, the overall means for age and baseline pain, the module completion counts in Table 3, the within-group Wilcoxon z statistics and p values quoted in the Results text, the percentages in the Results and Methods text, and the registered primary outcomes. Verbatim quotes for each sealed check are stored in `proof.json`, with their XML or registry locators.

Representative quotes used as checked sources:

- Table 1: "Women 7 (17) 5 (25) 2 (14)" (the WL+TAU women count is 2 and the printed percentage is 14).
- Table 1 total column: "Doctoral degree 2 (2) 1 (5) 1 (5)".
- Results: "Most participants (38/42, 91%) had applied for and received VA disability compensation".
- Results: "and 10% (2/22) in the WL+TAU group".
- Methods: "Intervention completion was operationalized as completing 5 out of the 7 modules, which would be 63% of the program completed".
- Results: "chronic pain acceptance total scores ( z score=-3.48; P <.001)".
- Registry: "Usability Survey and SUS data will be input into REDCap".

Statements that could not be sealed are listed in the next section because no kernel check expresses them. They include a four-cell sum presented as a percentage and two counts for the same participants that the paper does not tie together.

## Deterministic Forensic Verification

Precheck found 5 tables, one figure and one supplement, with no flagged NHST, fabrication, spin or correlation leads. The lead script reported four count or percentage leads. Each was examined: the Doctoral degree total (2% printed against 4.76%) and the WL+TAU women percentage were sealed as checks; the 22 (100) lead is the WL+TAU count in the "Not Hispanic or Latino" row and reproduces against its column n of 22; the 10% (2/22) text lead was sealed; the 38/42 and 91% text lead was sealed.

Run counts, by the audit script after the last change:

- Table 1 percentages recomputed: 45 cells across the three columns (total, VACT-CP, WL+TAU), 43 reproduce, 2 do not (WL+TAU women 14%, total Doctoral degree 2%).
- Table 1 block sums: gender, race, ethnicity and education each sum to 42, 20 and 22 for the total, VACT-CP and WL+TAU columns. No block shortfall.
- Table 3: 8 count rows recomputed, all 8 reproduce, counts sum to the printed N=19.
- In-text percentages matched by the scan: 33 statements; 30 reproduce; 3 rows do not (the 38/42 statement, matched by two patterns, and the 2/22 statement).
- Wilcoxon z statements with printed p: 7 tested. 6 reproduce under the two-sided normal p; 1 does not (the VACT-CP noncompleter CPAQ comparison, sealed below).
- Registry: the posted SUS (79.6, SD 12.8, n=17) and CSQ-8 (23.7, SD 5.2, n=17) values match the text, and the posted medians and p values for CPAQ, MEAQ, POQ and CPVI match Table 5 where compared. The registry also posts a Usability Survey primary outcome that the paper does not report (see below).

Sealed checks: 17 in total. 10 reproduce (six Wilcoxon z-to-p checks, two raw-mean subgroup conservation checks for Table 1 age and baseline pain, and the Table 3 completion check, plus the WL+TAU gender pass row). 7 report discrepancies:

1. `chk-t1-wl-women-pct`: the WL+TAU women count of 2 is printed as 14%; 2/22 = 9.09%.
2. `chk-t1-doctoral-total-pct`: the total Doctoral degree count of 2 is printed as 2%; 2/42 = 4.76%.
3. `chk-text-38of42-91pct`: 38/42 is printed as 91%; 38/42 = 90.48%. GRIM arithmetic for n=42 fails.
4. `chk-text-2of22-10pct`: 2/22 is printed as 10%; 2/22 = 9.09%. GRIM arithmetic for n=22 fails.
5. `chk-text-5of7-63pct`: 5 of 7 modules is described as 63% of the program; 5/7 = 71.43%.
6. `chk-nhst-noncompleters-cpaq-z`: z = -2.06 is printed with P = .03; the two-sided normal p is 0.0394, which prints as .04.
7. `chk-registry-usability-survey`: the registered primary outcome "Usability Survey" is not reported in the paper.

Discrepancies seen but not sealed, with the reason:

- Race counts against the registry. Table 1 lists 2 multiracial VACT-CP participants and 4 overall; the registry lists 4 and 6 under "More than one race". The registry uses the NIH/OMB race categories, and the paper reports its own survey categories (for example "Asian American or Pacific Islander"). Neither source states how answers were assigned, so this is not a like-for-like comparison of the same classification.
- Discussion: recruitment completed "in 66% of the time originally projected (in 10 months vs the originally anticipated 15 months)". 10/15 is 66.67%, which rounds to 67%. Both durations are rounded to whole months, and 9.9 months would give 66%, so the difference is inside the rounding of the durations.

- Results and Discussion: 15/17 (88%) versus 17/19 (89%) for the SUS above 68. Both statements concern the SUS score of VACT-CP website users, but the populations are labelled differently (respondents versus website users). Seventeen users above 68 would require more respondents above 68 than the 15 stated, so the two sentences cannot both be read for the same population. The paper does not tie the two denominators together, so the pair is reported here and not sealed.
- Discussion: 57% of participants with an associate's degree or higher. Table 1 rows (5 + 10 + 8 + 2) sum to 25, and 25/42 = 59.52%. 24/42 would give 57.14%. The claim is a four-cell sum and no kernel check binds it, so it is reported here unsealed.
- Results: 44 veterans "scheduled for a baseline study appointment" (44/86 = 51.16%) and "2 (4%) of the 46 veterans" declining at the baseline appointment. The text does not state that the two groups are the same people, so the 44 and 46 counts are reported unsealed. The arithmetic within the second sentence (46 - 2 = 44) is consistent.
- Table 1, VACT-CP and WL+TAU race rows: White 16 (paper) against 15 (registry) and Black or African American 1 against 0. Each difference is one count, inside the one-count tolerance for integers, and the registry total (42) matches. Reported here unsealed.
- Table 5 and Table 2 p values: only medians and IQRs are printed, so no test statistic can be recomputed. The registry's posted p values for CPAQ (.78 and below .001), MEAQ (.13 and .07), POQ (.54 and .59), CPVI (.64 and .30) and CSQ-8 agree with the paper where compared.
- Registry intervention description: one registry field says "8 online-module based weekly sessions" and the arm description says "7". The paper states 7 modules. This is not an outcome and no kernel check tests it; it is reported here.
- Intention-to-treat last-observation-carried-forward counts: 3 (baseline) + 2 (week 3) + 37 (week 7) = 42. The sum agrees with the 42 randomized participants.

Mechanism of the sealed discrepancies: the table-cell, text percentage and p value errors are each single printed values that differ from the numbers printed beside them, with no footnote or missing-data statement that explains the gap. The registry discrepancy is an unreported registered primary outcome. The unreported outcome is described in the registry as reported descriptively, and the paper does not report it.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual check for each finding is stated in its `counterfactual_summary` in `proof.json`. Values printed in the paper are used as given. Derived values are computed from printed counts and denominators. No value was read from the figure image.

For the WL+TAU women cell, the printed 14% corresponds to 3 of 22 (13.6%), which is the women and transgender count combined. The printed row alone is 2 of 22 (9.1%). For the total Doctoral degree cell, the printed 2% corresponds to 1 of 42 (2.4%), while the VACT-CP and WL+TAU cells for that row sum to 2. These alternative counts are reported only to show which values would reproduce the printed figures; they are not asserted as the correct values.

For the 91% statement, no integer count from 38 to 42 gives a percentage within half a point of 91%. For the 10% statement, the only denominator up to 22 that gives 10% with two events is 20, the VACT-CP group size. For the 63% statement, no count out of 7 gives 63%: 4/7 is 57.14% and 5/7 is 71.43%. 5/8 is 62.5%, which would print as 63%; one registry field describes an 8-module program, but the paper states 7 modules throughout.

For the Wilcoxon statements, the sensitivity check is the choice between the normal approximation and an exact test. The normal approximation reproduces six of the seven printed p values. The remaining one, the noncompleter CPAQ comparison, gives 0.039 against a printed .03. An exact test does not explain it: for groups of up to 7, every arrangement of ranks that gives z = -2.06 has an exact two-sided p of 0.0625.

## Falsification Checks & Alternative Explanations

Alternative explanations for each sealed finding were considered. A typographical error in a single printed value is the most direct explanation for the two table percentages and the three text percentages; a denominator other than the printed one was tested for each text percentage and none reproduces the printed value within rounding, except the 2/22 case, which only matches the VACT-CP denominator of 20 that is not printed for that statement. The table footnotes define the abbreviations and give no alternative counts for these rows. The missing-data text was searched for the affected rows and none is stated.

For the registered primary outcome, the alternative explanation is that the Usability Survey was dropped from the protocol after registration. The paper states that no changes were made to the planned methods after the pilot commenced. The registry's posted results for that outcome (six measurement rows, with analyses against the number of modules completed) show that data were collected, so the omission is not explained by a lack of data. The ClinicalTrials.gov change history was not retrieved, so whether the registration was amended before the paper was written could not be checked.

For the unsealed items, the alternatives that could not be excluded are named in the discrepancy list above: the population behind the SUS denominators, the population behind the 44 and 46 counts, and the four-cell composition of the associate's-or-higher percentage.

Retrospective registration was checked. The registry record lists a study start of 2022-03-17 and a first submission of 2018-08-29, so the registration preceded the start by several years and the check does not flag it. The record was last updated in 2026, which is after the study's primary completion date of 2023-05-30.

## Limitations & Scope of Verdict

This audit covers the PMC full text and the cached ClinicalTrials.gov record for this trial. The supplement listed in the cache was not retrieved, and any values that appear only in a supplement were not checked. Figure 1 is a participant-flow image, and its values were not read numerically. The registry's change history was not retrieved.

Several values depend on information the paper does not provide: individual participant data and the populations behind some counts. Those items are reported unsealed. The six Wilcoxon z-to-p checks reproduce under the normal approximation, but the paper does not state which approximation it used, so those checks confirm arithmetic consistency only.

The verdict is limited to the seven sealed discrepancies and the ten clean checks. It does not evaluate the clinical conclusions, the statistical power of the pilot, or the choice of outcomes beyond the registry comparison. Other tables and text statements not listed here were checked by script or by hand where they are arithmetic statements; statements that depend on methods not printed in the paper were not tested.
