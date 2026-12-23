# Audit Report: A Phase 4, Open-Label, Non-Randomized, Multicenter Study to Evaluate Efficacy (and Safety) of Intravenous Administration of Optison for Contrast-Enhanced Echocardiography in Pediatric Patients

- Work ID: `clin-pmc13144270`
- Track: `clinical-trials`
- DOI: `10.1007/s00246-025-03993-4`
- PMCID: `PMC13144270`
- Journal: Pediatric Cardiology
- Registry: NCT03740997

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13144270 (`pmc_pmc13144270`, `jats_xml`), listed in `source_snapshot.json`. The paper reports a single-visit, open-label, multi-dose-level study of intravenous Optison in children aged 9 to under 18 years. Two dose levels were given to each participant, with dosing set by weight group (Table 1). Each participant had a non-contrast echocardiogram and contrast echocardiograms at each dose, read by three blinded readers. Demographics are in Table 3. The registry record lists an actual enrollment count of 39, a completed status, and one primary outcome: the mean total endocardial border delineation (EBD) score across 12 segments. The Methods state that the study was reduced to 30 patients after SARS-CoV-2 pandemic restrictions. The Results report 39 consented, two withdrawn before dosing, 37 dosed, and 30 who completed the protocol (28 at dose level 1 and 30 at dose level 2).

## Audited Claims & Verbatim Quotes

Claim 1, demographic denominators (Table 3). The sex, race and ethnicity rows are printed as counts with percentages for the two weight groups (8 and 29 patients) and the overall group (37). The table source is quoted from the locator for each variable. Gender: "Gender, n (%) Male 5 (62.5) 18 (62.1) 23 (62.2) Female 3 (37.5) 11 (37.9) 14 (37.8)". Race: "Race, n (%) White 6 (75.0) 20 (69.0) 26 (70.3)". Ethnicity: "Ethnicity, n (%) Hispanic or Latino 3 (37.5) 15 (51.7) 18 (48.6) Not Hispanic or Latino 5 (62.5) 13 (44.8)".

Claim 2, population text. The Results state: "Thirty-seven subjects across 8 sites received at least 1 dose of Optison." They also state: "Most of the study population was white (n = 26, 70.3%)."

Claim 3, sample size reduction. The Methods state: "Subsequently, the size of the study was reduced to 30 patients which would 70% power the initial efficacy estimations, which was adequate for dose determination."

## Deterministic Forensic Verification

Values are labelled below as printed (read from the table or text), derived (computed here from printed values), or read from a figure (none were used).

Rows run and sealed. Three contingency checks were run on Table 3, one per variable: sex (`chk-1`), race (`chk-2`) and ethnicity (`chk-3`). Each check tests the printed row totals and column totals against the cell counts, the stated subject total of 37, and the printed percentages at one decimal place. The sealed checks cover 28 of the 30 percentages printed in these three blocks; the other two (ethnicity not reported, 1/29 at 3.4 and 1/37 at 2.7) were recomputed separately and also reproduce. All three returned REPRODUCED_CLEAN. Each is a denominator reconciliation whose printed percentages reproduce, so each counts as substantive. Three of three rows run were sealed.

Sibling variables. Before counting the conservation checks, the same test was applied to the other variables of Table 3. Prior medical history and concomitant medication rows are not partitions, so they were not counted as conservation checks. Their printed percentages were recomputed by hand and all reproduce to one decimal place: any prior history 7/8 (87.5), 26/29 (89.7), 33/37 (89.2); congenital 5/8 (62.5), 16/29 (55.2), 21/37 (56.8); cardiac 1/8 (12.5), 5/29 (17.2), 6/37 (16.2); respiratory 2/8 (25.0), 8/29 (27.6), 10/37 (27.0); any medication 4/8 (50.0), 21/29 (72.4), 25/37 (67.6). No sibling failure was found.

Table 4 (pooled contrast-duration counts). Each category row sums across the two weight groups to the printed Overall column, and each weight-group column sums to its printed n: Dose 1 gives 18, 66 and 84; Dose 2 gives 21, 69 and 90. Table 4 has no printed percentages, so it was not counted as substantive. The totals equal 3 readers times 28 patients at dose 1 and 3 times 30 patients at dose 2, which matches the Results text. Table 5 (per-protocol) column sums reproduce as 27 and 31 for the two doses, but it has no printed population n, so it was not counted.

Reader-level percentages in the Results text. All 33 fraction-and-percent pairs about reader counts were recomputed, plus two adverse-event pairs (9/12 at 75%, 10/12 at 83.3%). Of these 35 pairs, 32 reproduce at their printed precision. The other three are Discrepancies 1 to 3 below, and they were not counted.

Discrepancy 1 (not counted; single-digit denominator pattern). "Reader 2 ... 16/22 [69.6%]" for the >40 kg group at dose level 1. Derived: 16/22 = 72.7%. The printed 69.6% equals 16/23 (derived 69.57%). Printed counts for the same group use 22 subjects: Table 4 gives 66 = 3 x 22, and Reader 1 (20/22) and Reader 3 (19/22) use 22.

Discrepancy 2 (not counted; same pattern). "Reader 3 ... 19/22 [82.6%]" for the same group. Derived: 19/22 = 86.4%. The printed 82.6% equals 19/23 (derived 82.61%).

Both printed percentages imply a denominator of 23, which is the printed dose-level-2 >40 kg denominator, while the counts use 22. Derived gaps are 3.1 and 3.8 points. The paper discloses that 2 of the 30 completers had protocol deviations at dose level 1. The printed denominators (22 at dose level 1, 23 at dose level 2) imply that one of those two was in the >40 kg group. The two percentages are therefore what results from dividing by all 23 completers in that group instead of the 22 with dose level 1 data. Because a plausible alternative denominator reproduces both printed values, these are reported as a discrepancy and not as a counted finding. The paper does not say which denominator was intended, and the direction of the comparison (dose level 2 above dose level 1 for both readers) is the same under either.

Discrepancy 3 (not counted; below threshold). "Reader 2 ... 20/23 [86.9%]" at dose level 2. Derived: 86.957%, which rounds to 87.0. The printed value is 0.057 points lower, inside two half-units at one decimal (0.1 point) and below the 0.2-point threshold.

Discrepancy 4 (not counted; power is not a kernel check). The Statistical Consideration states that n = 50 gives "at least 90% power" for a 0.7-minute difference with SD 1.5 minutes. Derived with a paired two-sided t-test at alpha 0.05 (noncentral t, df 49, d = 0.467): 89.9%. The paper does not state sidedness or the SD of paired differences, and a one-sided test would give a higher value, so the difference is reported but not counted. For n = 30 the same calculation gives 69.5%, against the printed "70%".

Not testable. The paired t-test p values (for example, LVWS p < 0.001) cannot be recomputed because the SD of paired differences is not printed. The mean plus or minus SD values for LVWS and EBD scores were not run through GRIM or GRIMMER in this audit.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the sealed checks relate to the printed table. Each sealed check takes a printed count, its printed denominator and its printed percentage and tests whether the three agree. The sensitivity threshold is taken from the one-decimal rounding window. For a percentage printed to one decimal, the half-unit is 0.05 points. A row would be flagged only if the derived and printed values differ by more than two half-units, which is 0.1 points. Under that threshold, the Table 3 rows do not flag (their largest derived-minus-printed gap is at or below 0.05 points). The reader-level discrepancies in Discrepancy 1 and 2 would flag (gaps of 3.1 and 3.8 points). Discrepancy 3 (0.057 points) would not flag under the two-half-unit window. Had the printed reader percentages been computed on 22 subjects, the values in Discrepancy 1 and 2 would be 72.7% and 86.4%. If the >40 kg dose-1 denominator were 23 instead of 22, both reader values would reproduce, but the printed counts for that group would then conflict with the 22 used elsewhere. No value in this audit was read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative 1: the Table 3 percentages use a different denominator. This was tested. Each of the 28 printed percentages in the three sealed checks reproduces against the column total for its weight group (8 or 29) or the overall total (37). A different denominator would break at least one of these reproductions, so the alternative was ruled out for the sealed rows.

Alternative 2: the reader discrepancies reflect a different denominator for dose level 1 in the >40 kg group. This is plausible for the printed percentages, since they reproduce on 23. The printed counts and Table 4 use 22. The disclosed dose level 1 protocol deviations account for the step from 23 completers to 22, so the two percentages are compatible with division by all completers. The paper does not state that this was done, so the question is left open. It is recorded here for the reader to weigh.

Alternative 3: the sample-size reduction changes the analysed population. The paper discloses the reduction and the protocol deviations (7 excluded, leaving 30 completers). The completer split by weight group is not printed; Table 4 implies 7 and 23 at dose level 2, and this derived split was not used in any check.

Alternative 4: the registry primary outcome differs from the published outcome. The registry lists the mean total EBD score as the primary outcome, and the paper reports this as its primary aim through the EBD score. No divergence was found, and the registry enrollment of 39 corresponds to the paper's 39 consented participants.

Uncounted wording difference: the abstract says 30 subjects had complete echocardiograms at both dose levels and 2 had usable images at dose 2 only, while the Results give 28 at dose level 1 and 30 at dose level 2. Table 4 matches the Results. No sealed check uses these numbers.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the three sealed contingency checks on Table 3. It covers the printed counts and percentages for sex, race and ethnicity by weight group and overall. It does not cover the statistical tests in the Results text, because the paired t-test standard deviations are not printed. It does not cover the power calculation beyond the numerical discrepancy recorded above.

Table 1 (dose levels by weight group) and Table 6 (dose suitability summary) yielded no text in the extracted JATS XML, so their contents were not checked. Figures 3 to 6 are image-based and were not read. The per-protocol population sizes are not printed, so Table 5 was not tied to a denominator.

Two discrepancies (Discrepancy 1 and 2) concern printed reader percentages whose denominator is inconsistent with the printed counts. They were not counted under the audit rules for this run, and they are reported for the reader to weigh rather than settled here.

Three checks were sealed and the overall verdict is REPRODUCED_CLEAN. No check was released.
