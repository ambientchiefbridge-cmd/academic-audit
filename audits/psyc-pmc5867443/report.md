# Audit Report: Providing feedback following Leadership WalkRounds is associated with better patient safety culture, higher employee engagement and lower burnout

- Work ID: `psyc-pmc5867443`
- Track: `psych-behavior`
- DOI: `10.1136/bmjqs-2016-006399`
- PMCID: `PMC5867443`
- Journal: BMJ quality & safety

## Target Work & Canonical Source Anchors

The target is a cross-sectional survey of healthcare workers across 31 Michigan hospitals, administered in 2015 through a state hospital association. The article relates whether staff report receiving feedback about actions taken after Leadership WalkRounds to scale scores for safety culture, engagement, burnout, and work-life climate. The Results report 16 797 returned surveys out of 23 853 administered.

The canonical anchor is the JATS XML full text retrieved from the NCBI efetch endpoint, recorded in `source_snapshot.json` as `pmc_pmc5867443` with SHA-256 `7b90bd5e282ffc74da4d106ce5493ad75a3b0bc9def3258e89c4760caaa88667`. The cached XML contains two tables (Table 1, respondent characteristics; Table 2, correlation matrix with alphas and intraclass correlations in the diagonal), two figures, and one supplementary file. This audit used the Table 1 and Table 2 cells, the Results text, the Methods text, and the Discussion text. The figure images and the supplementary file were not used, so no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited. The first group is the survey response figures and the shares of respondents reporting Leadership WalkRounds exposure and WalkRounds with feedback. The second group is the Table 1 role counts and shares. The third group is the Table 2 correlation significance statements and the intraclass correlation range given in the Results. The Methods define exposure as follows: "Participating in at least one instance of WR was categorised as a 'yes'." Each quoted sentence was located with `python tools/desk.py quote` and is stored in `proof.json` as a verified `source_locator`.

## Deterministic Forensic Verification

Three checks were run. A printed value is a number that appears in the paper. A derived value was computed in this audit from printed values, using the stated totals of 23 853 administered surveys and 16 797 returned surveys.

Check chk-1 is a contingency check with the verdict REPRODUCED_CLEAN. The response rate is 16 797 divided by 23 853, which is 70.42 percent (derived) and rounds to the printed 70.4. The participation count of 5 497 gives 32.73 percent of 16 797 (derived), rounding to the printed 32.7. The WalkRounds-with-feedback count of 4 074 gives 24.25 percent (derived), rounding to the printed 24.3. The not-sure count of 4 571 gives 27.213 percent (derived), rounding to the printed 27.21.

Check chk-2 is a contingency check with the verdict REPRODUCED_CLEAN. The 18 role rows of Table 1 sum to 16 797 (derived), counting the role-missing row once. The printed shares for nurses, administrative support, technicians, technologists and therapists reproduce at one decimal place: derived 6.75 percent for technologists rounds to the printed 6.8, and derived 4.29 percent for therapists rounds to the printed 4.3. The derived shares for nurses, administrative support, and technicians are 27.08, 11.77, and 5.59 percent, which round to the printed 27.1, 11.8, and 5.6.

Three further printed shares are recorded as uncounted observations rather than a check. The text reads "Overall, 34.8% of respondents reported exposure to WR, and 25.8% reported exposure to WR with feedback", and the Results give 10 127 respondents, or 64.50 percent, who "gave the same response to both questions". On the stated total of 16 797, the counts give 32.73 percent, 24.25 percent, and 60.29 percent. Rounding each printed share to its stated decimals gives implied denominators of 15,773 to 15,819 for 34.8 percent, 15,760 to 15,821 for 25.8 percent, and 15,699.6 to 15,702.0 for 64.50 percent. No denominator is stated for these three shares, but the paper prints both 32.7 and 34.8 percent for the same 5 497 count, which indicates two different denominators rather than an arithmetic error.

Discrepancies seen and not counted are listed here. The Results state 839 work settings in one sentence, while the Table 2 caption and the hypothesis-testing paragraph use 829 (the latter gives "795 of the 829 (96%)", and 795 divided by 829 is 95.9 percent, which is consistent). The Results state that ICCs "ranged from 0.07 to 0.26", but the smallest printed diagonal ICC in Table 2 is 0.08 (job uncertainty). A value printed as 0.08 at two decimals lies at or above 0.075, so the 0.07 in the text does not come from the same rounding. The Results state that 9 048 respondents (53.9 percent) reported at least 10 years in specialty. The table categories below 10 years sum to 9,048 (derived), which equals the stated count, but the category "5–10 years" straddles the 10-year boundary, so the count is not resolvable from the table. The printed work-setting mean of 19.2 respondents does not match 16 797 divided by 829 (20.26) or by 839 (20.02), which would require about 880 respondents (for 829 settings) without a work-setting assignment; the paper does not state such a number. Finally, the Table 2 correlation of 0.09 is printed with p = 0.02 and the correlation of −0.04 with p = 0.27. With n = 829, the two-sided p-values are 0.0095 and 0.2500; with n = 795 they are 0.0111 and 0.2600; with n = 839 they are 0.0091 and 0.2471. None of these reproduces the printed 0.02 for r = 0.09, and the sample size used for these correlations is not stated, so this is recorded but not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram compares each printed share with the share computed from its count on 16 797 returned surveys (derived). For the WalkRounds exposure count of 5 497, the computed share is 32.73 percent, against printed values of 32.7 and 34.8. For the feedback count of 4 074, the computed share is 24.25 percent, against printed values of 24.3 and 25.8. For the same-answer count of 10 127, the computed share is 60.29 percent, against a printed 64.50.

The printed 32.7, 24.3 and 27.21 percent values are reproduced on the 16 797 denominator. The printed 34.8 and 25.8 percent values imply denominators between about 15,773 and 15,819, and between about 15,760 and 15,821, which overlap each other. The 64.50 percent value implies a denominator near 15,700, which overlaps neither. No single alternative denominator reproduces all three printed shares.

## Falsification Checks & Alternative Explanations

Three explanations were considered for the uncounted shares. The first is an item-level denominator, for example respondents who answered a given WalkRounds item, and for the same-answer share, respondents who answered both items. This fits all three printed values: the two exposure shares imply overlapping denominators near 15,800, and the both-items share implies a smaller denominator near 15,700, the direction expected when two items each have some non-response. The Methods do not describe such a denominator. The second is a transcription error in the printed shares. The third is a subset of work settings, which is excluded arithmetically because the implied denominators are far larger than the 829 or 839 work settings. Because the first explanation is plausible and unrefuted, the shares are not counted as a finding.

The Table 1 footnote states no denominator for the WalkRounds items, and that the Table 1 Missing rows are not defined for those items. The quoted Missing row is a shift-pattern row in Table 1. The check does not establish which explanation applies.

For chk-1 and chk-2 the falsification field records the Methods definition of exposure. Both checks test only whether printed percentages follow from printed counts and stated totals; they do not test whether the counts are themselves correct.

## Limitations & Scope of Verdict

This audit covers the Table 1 and Table 2 cells, the Results text, the Methods text, and the Discussion text of the cached full-text XML. The figures (including the figure showing WalkRounds exposure and feedback across work settings and the quartile comparison figure) were not read, and neither were the supplementary appendix and the respondent-level replication. The respondent-level data are available only on request, so no record-level recomputation was possible. The work-setting mean and standard deviation of exposure shares (34.46 and 22.04; 26.68 and 19.18) depend on the work-setting file and were not checked. The Cohen's d values and the quartile t-tests depend on the figure and on the unpublished data, and were not checked.

The overall verdict is REPRODUCED_CLEAN. It rests on the response rate, the Table 1 role totals, and the 32.7, 24.3 and 27.21 percent shares, which reproduce on the stated total of 16 797. The 34.8, 25.8 and 64.50 percent shares and the other discrepancies listed above are recorded but not counted. The verdict does not evaluate whether WalkRounds with feedback is causally related to the safety culture, engagement, or burnout outcomes.
