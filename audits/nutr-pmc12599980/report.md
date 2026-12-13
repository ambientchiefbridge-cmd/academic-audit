# Audit Report: Digital Smoking Cessation Preferences of Predominately Low-Income and Latino Residents of the San Joaquin Valley in California: Qualitative Study

- Work ID: `nutr-pmc12599980`
- Track: `nutrition-epi`
- DOI: `10.2196/74105`
- PMCID: `PMC12599980`
- Journal: JMIR formative research (2025)

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS record for PMC12599980, anchored as `pmc_pmc12599980` (`jats_xml`, SHA-256 `c90a874e5d78cb5f9a550af75d544ea8447d4207b0d7d8fe89abdb16be1facfc`). The study is a qualitative design: a brief demographic survey, four focus groups (one in person in English, one online in English, two online in Spanish) with 29 adults who reported current smoking, and nine follow-up semistructured interviews. The paper's analysis is thematic. Its only data table is Table 1, the demographic characteristics of focus-group participants by site (printed group sizes Madera n=16, Fresno n=5, Merced n=8; overall N=29).

The cached source contains no figure images (the precheck counted zero). The precheck reported one supplement reference, which was not retrieved. The paper states that a limited dataset is available on request under a data-sharing agreement, and this audit did not request it. Values in this report are labelled as printed (stated in the paper's text or table), derived (computed by the audit from printed values), or figure-read (none in this bundle).

## Audited Claims & Verbatim Quotes

The audit tested two properties of Table 1. First, each row's printed overall count equals the sum of its site counts. Second, each printed percentage equals its count divided by the denominator implied by the printed cells. The verified locators are the table rows used as source anchors: "Female 10 (71.4) 4 (80) 0 (0) 14 (51.9)" for sex, "Non-Hispanic White 0 (0) 0 (0) 3 (37.5) 3 (11.1)" for race and ethnicity, "English 1 (7.1) 5 (100) 6 (85.7) 12 (46.2)" for preferred language, "Never expect to quit 1 (7.1) 1 (20) 1 (12.5) 3 (11.1)" for quitting intentions, "Within 5 minutes 1 (6.7) 1 (20) 3 (37.5) 5 (17.9)" for time to first cigarette, and "Yes 13 (86.7) 4 (80) 6 (75) 23 (82.1)" for voluntary 24-hour quit.

The prose percentages were compared with Table 1 as well. "82.1% (23/28)" for the 24-hour quit, "11.1% (3/27)" for never expecting to quit, "88.9%" for Latino participants (24/27), "51.9% (14/27)" for female participants, and "53.8% (14/26)" for Spanish preference all match Table 1. The prose claim "38.4% (10/26) reported limited English proficiency" does not match the half-up rounding of the same count and is discussed in the falsification section. The footnote "Percentages for all variables include only those participants who provided a response to survey items." is cited as the methods quote for every check.

## Deterministic Forensic Verification

Six `contingency` checks were run on Table 1. Each uses the three focus-group columns as table columns, the printed overall counts as reported row totals, and the printed percentages as reported percentages with the denominators implied by the printed cells. Every check returned REPRODUCED_CLEAN with no anomalies.

1. Sex (`chk-t1-sex-by-site-pct`): 2 by 3 table, row totals 14 and 13, eight percentages reproduced.
2. Race and ethnicity (`chk-t1-race-by-site-pct`): 2 by 3, row totals 3 and 24, seven percentages.
3. Preferred language (`chk-t1-language-by-site-pct`): 2 by 3, row totals 12 and 14, seven percentages.
4. Quitting intentions (`chk-t1-quit-intentions-by-site-pct`): 4 by 3, row totals 3, 9, 6 and 9, twelve percentages.
5. Time to first cigarette (`chk-t1-time-to-first-by-site-pct`): 4 by 3, row totals 5, 4, 15 and 4, twelve percentages.
6. Voluntary 24-hour quit (`chk-t1-quit24h-by-site-pct`): 2 by 3, row totals 5 and 23, eight percentages.

The overall denominators are 27 (sex, race, quitting intentions), 26 (preferred language) and 28 (time to first cigarette, 24-hour quit), all printed as row sums. The site denominators are derived as column sums of printed cells (for example Madera 14 for sex and 15 for time to first cigarette). These differ from the printed group sizes in the table header, which is consistent with per-item non-response that the table footnote discloses. No test statistic or p-value is printed in the paper, so no inferential check was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed percentage fixes a single integer count under its denominator. For the 24-hour quit row, 82.1 over 28 requires a count of 23: 22/28 gives 78.6 and 24/28 gives 85.7 (derived). For the sex row, 51.9 over 27 requires 14: 13/27 gives 48.1 and 15/27 gives 55.6 (derived). For the preferred-language row, 38.4 over 26 is not reproduced by any integer count under half-up rounding, because 9/26 gives 34.6, 10/26 gives 38.5 and 11/26 gives 42.3 (derived). The value 10/26 = 38.46 becomes 38.4 only under truncation, and this is the printed-truncation pattern discussed below.

Sensitivity to the denominator was tested for the footnote claim. If the four participants described as having missing data for all variables are removed from N=29, at most 25 participants contribute to any variable. The printed overall denominators of 27 and 28 would then be impossible (derived). Under the reading that the four skipped only some questions, the footnote's count of 26 complete responses plus four participants would total 30, which also exceeds N=29 (derived). The footnote therefore cannot hold in full under either reading, while the table cells are internally consistent with one another.

## Falsification Checks & Alternative Explanations

The methods quote was supplied for every check. No check returned a defect verdict, so no defect-level falsification was required.

Discrepancies seen but not counted:

- The prose figure "38.4% (10/26)" for limited English proficiency. Table 1 gives 7 "Not well" and 3 "Not at all" (10 of 26, derived). The exact value is 38.46 percent, and 38.4 lies 0.0115 point below the lower rounding bound of 38.45 (derived). No integer count over 26 rounds to 38.4 (derived), so the pattern is consistent with a printed truncation. A printed-truncation pattern is not a finding under the audit rules.
- The participant-count footnote. The footnote states that "Responses are complete for 26 participants" and that "Four participants skipped questions resulting in missing data for all the variables" within N=29. Those statements total 30 participants, and four participants with no data at all would leave at most 25 contributing participants, below the printed denominators of 27 and 28 (derived). The check types in the kernel verify table cells and do not test footnote prose, and the wording admits a reading the audit could not resolve from the text alone. This item is therefore recorded for reviewer attention and is not a checked finding.
- Group sizes in the table header (Madera 16, Merced 8) differ from the column sums of the printed cells (Madera 14 or 15, Merced 7 or 8). This is consistent with the per-item non-response disclosed in the table footnote and is not counted.

Alternative explanations for the reproduced rows are limited. The table is internally consistent with its own denominators, which is what a faithfully transcribed table would show. Whether the denominators reflect the analysed dataset cannot be determined from the printed material, because the dataset was not retrieved.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers six contingency checks on the printed counts and percentages of Table 1. It does not verify the thematic analysis, the focus-group or interview quotations, the coding, or the study's conclusions about digital cessation tools. The nine follow-up interviews are not tabulated in the paper, so they are outside the checks. The supplement and the limited dataset were not retrieved. The paper prints no test statistic or p-value, so none was verified. The one footnote discrepancy is flagged for reviewer attention and does not change the verdict on the printed table cells.
