# Audit Report: Action Planning for Reducing Sugar-Sweetened Beverage Intake in Appalachian Adults: Longitudinal Process Evaluation of a Digital Behavioral Health Intervention.

- Work ID: `clin-pmc13263013`
- Track: `clinical-trials`
- DOI: `10.2196/71241`
- PMCID: `PMC13263013`
- Journal: JMIR mHealth and uHealth

## Target Work & Canonical Source Anchors

- `pmc_pmc13263013` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13263013&retmode=xml` (SHA-256: `6016d8d0689a2fa5a49a8292a10b4a70481d0cba1686a807686aa0974e30d9fd`)
- `ctgov_nct05030753` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05030753` (SHA-256: `6588dbb1a707c7b84c9461cb386037c18912e14766536279747378f57a374420`)

The paper is a process evaluation of a digital action-planning component within the iSIPsmarter intervention. It reports 119 participants who completed at least one action plan, out of 127 enrolled in the intervention arm (Methods, Participants; Results, Sample and Demographics). The analysis is descriptive: frequencies and percentages for each Core, and barrier and strategy counts aggregated across completed action plans (Data Analysis). The registry record NCT05030753 lists an actual enrollment of 249, which equals the 127 and 122 arm counts given in the Methods. Figures 2 to 4 are images that were not retrieved, so no value read from a figure is tested here. No supplementary file is listed in the source record.

## Audited Claims & Verbatim Quotes

The audit covered the counts and percentages in Table 1 (N=119) and Table 2, the barrier totals in Tables 3 and 4, and the percentages in the Results text and abstract that restate printed counts. Each check quotes the printed cells or sentence together with its denominator. Quotes used as anchors include:

- Table 1 caption: "Baseline characteristics of iSIPsmarter intervention participants (N=119)."
- Table 1 Ethnicity row: "Hispanic/Latino and Latina 3 (2)." This row is sealed as a discrepancy (chk-13).
- Table 1 income row: "≥55,000 60 (51.2)." This row is sealed as a discrepancy (chk-14).
- Results, SSB Action Plan Engagement: "of the 119 participants who completed at least 1 action plan (Core 2), 95 (80%) completed all 5 (Cores 2-6)."
- Results, Weight Action Plan Engagement: "6% (7/119) of participants skipped weight action planning."
- Results, Weight Goal Achievement: "At the beginning of the intervention, 86.6% (103/119) of participants set a weight goal to lose weight."

The claims in the abstract that restate these counts (53 (45%) changed SSB barriers, 63 (53%) changed strategies, 95/119 completing all five SSB plans, 57% (54/95) and 46% (44/95) at Core 6, and 61% (57/94) of the weight-loss group at 9 weeks) were compared with the same counts in the body and pass.

## Deterministic Forensic Verification

The contingency kernel was run on 14 checks. 12 checks reproduce (chk-01 to chk-12), and 2 checks are sealed as FINDING_CONFIRMED (chk-13 and chk-14). Across the 14 checks, 41 printed percentages were tested: 39 reproduce from their printed count and denominator at the printed decimals, and 2 do not. Each percentage was recomputed as count divided by denominator and rounded half-up to the printed decimals. All derived values below were computed from the printed counts.

The passing checks are: race (106, 8, 2, 3 of 119; chk-01), sex (23, 96; chk-02), education (13, 40, 27, 39; chk-03), rural-urban code (13, 54, 52; chk-04), BMI (1, 17, 27, 74; chk-05), Table 2 SSB columns (53 and 63 of n=119; chk-06), Table 2 weight columns (69 and 82 of n=112; chk-07), the weight action plan distribution (7, 8, 29, 8, 34, 33 of 119; chk-08), SSB Core completions (113, 106, 101, 95 of 119; chk-09), baseline weight goal (103 and 16 of 119; chk-10), weight goal achievement at 9 weeks and 6 months (57 of 94, 49 of 90, 1 of 14, 1 of 13; chk-11), and Core 6 goal achievement (54 and 44 of 95; chk-12).

The two sealed discrepancies are as follows.

- chk-13, Ethnicity. The printed count 3 over N=119 gives 2.52% (derived), which rounds to 3 at zero decimals, not to the printed 2.
- chk-14, income of 55,000 or more. The printed count 60 over N=119 gives 50.42% (derived). Over the block's own four-count sum of 117 it gives 51.28% (derived), which rounds to 51.3. No integer denominator gives 51.2% from a count of 60 at one decimal.

The verification diagram is shown below.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For chk-13, the denominator 127 (the enrolled count) was tested, because the Methods print 127 for the intervention arm. Under 127, 3 of 127 is 2.36% (derived), which would print as 2. The same denominator fails the race block, where 106 of 127 is 83.46% (derived) against the printed 89.1%. The race, sex, education, rural-urban and BMI blocks all reproduce on 119 and fail on 127 (for example, 23 of 127 is 18.1% against the printed 19.3%). The denominator of Table 1 is therefore 119. On that denominator the printed 2% is produced by a count of 2 (2 of 119 is 1.68%, derived). Changing the printed count from 3 to 2 closes the discrepancy. The printed values cannot show which of the two numbers is correct, so the mechanism is not identified.

For chk-14, the two denominators that the paper allows were tested: N=119 and the block sum of 117. On 117, the rows 6.8, 20.5 and 21.4 reproduce (8 of 117 is 6.84%, 24 of 117 is 20.51%, 25 of 117 is 21.37%, all derived). The 51.2 row does not reproduce on either denominator. On 119 the same three rows do not reproduce (6.72%, 20.17% and 21.01%), so the income block appears to be computed on 117 while the 51.2 cell is the single row that does not match that reading. The implied counts are also impossible: 51.2% on 117 implies a count between 59.85 and 59.96, and on 119 between 60.87 and 60.99. Neither interval contains an integer.

Neither failing cell is used in the abstract or the Results text. The Results sentence on income (nearly half with household incomes below US $55,000) is not affected by the 51.2 row, because it does not quote that cell. The two findings therefore do not affect the paper's stated headline claims.

A second count discrepancy was examined but not sealed. The Methods state that participants selected two SSB barriers per completed action plan. Table 3 sums to 1069. The Results give Core completions of 119, 113, 106, 101 and 95 (derived total 534 completed SSB plans), so two barriers per plan gives 1068. The same rule applied to weight barriers closes exactly: the weight plan distribution (0 to 5 plans, counts 7, 8, 29, 8, 34, 33) gives 391 plans (derived), and Table 4 sums to 782, which equals twice 391. The SSB difference of one count cannot be attributed to a row from the printed values.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for each sealed check (127 and 117 for chk-13 and chk-14, respectively, as described above). Neither alternative clears the discrepancy. No missing-data footnote is printed for Table 1. The only statement about the analysis sample is the Methods sentence that 119 of 127 completed at least one action plan, which supports N=119 as the denominator for the demographic blocks.

The following items were not sealed. Each is listed with its printed numbers and the reason.

- Age block (Table 1). The counts 7, 56, 53 and 2 sum to 118. The printed percentages 5.9, 47.1, 44.5 and 1.7 reproduce on 119 and not on 118 (derived values 5.93, 47.46, 44.92, 1.70 on 118). No missing count is printed and the paper does not state that the age item was complete, so the one-person shortfall is not sealed under the block rule.
- Income block (Table 1). The counts sum to 117. Three of the four percentages reproduce on 117. The shortfall of two responses is not explained by a printed missing count, so the block shortfall is not sealed. The 51.2 row is sealed as chk-14.
- SSB barrier total (Table 3). The rows sum to 1069, which equals the printed total. The expected total from the two-barrier rule and the printed Core completions is 1068. No kernel mode tests a per-plan multiplicity identity, so the one-count difference is listed here rather than sealed.
- Order of the weight barriers (Results text against Table 4). The Results list the five most common weight barriers as sweets, portion sizes, too busy or tired, difficulty staying motivated, and snacking. Table 4 prints "Eat out often" at 86, above "Hard time staying motivated" at 61 and "Snack throughout day" at 59, so the fourth-ranked barrier is missing from the text list. No kernel mode tests a ranked list, so this is listed here rather than sealed.
- Average difficulty ratings (Abstract and Results). The shares 48%, 29% and 24% are averages across Cores taken from Figure 2, which was not retrieved. They sum to 101 and are not one partition, so they are not tested.
- Weekly goal attainment. The Results give an average of about 45% and the Discussion about 46%. Both are approximations of the same figure from Figure 3, which was not retrieved, so they are not tested against each other.
- Weight loss ratio. The Discussion describes the average 6-month loss in the lose-weight group (-2.1%) as nearly double that in the maintain group (-1.2%). The printed means give a ratio of 1.75 (derived). The wording is interpretive and no kernel check applies.
- Descriptive means and standard deviations (age 42 (11.9), SSB intake 43.2 (23.6), barrier and strategy means). No individual-level data are available, so these cannot be recomputed, and a GRIM test at one decimal on n of 10 or more is not substantive.
- Text against table. The Results give RUCC 3 as 54 (45%) and RUCC 4-9 as 52 (44%). Table 1 gives 54 (45.4) and 52 (43.7), which agree at whole-percent rounding. The Results give 119 of 127 (94%), which is 93.7% (derived), consistent with the printed value.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED applies only to two cells of Table 1: the Ethnicity percentage and the income percentage of 55,000 or more. It does not assess the intervention's effectiveness, the choice of action-planning measures, or the interpretation of the process data. The passing checks show that printed percentages agree with printed counts and denominators; they do not show that the underlying counts are correct, and no individual-level data were available.

Figures 2 to 4 were not retrieved, so statements drawn from them were not tested. No supplementary file is listed in the source record. The registry record was compared only for enrollment.

Both sealed discrepancies are assessed as not affecting the headline claims, because neither cell is quoted in the abstract or the conclusions. The unsealed count differences (age shortfall, income shortfall, and the one-count SSB barrier total) are open items for the authors to check against their records. This bundle does not establish whether any printed value is wrong in the source data.
