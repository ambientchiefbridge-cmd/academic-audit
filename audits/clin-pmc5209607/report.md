# Audit Report: The Use and Effectiveness of Mobile Apps for Depression: Results From a Fully Remote Clinical Trial.

- Work ID: `clin-pmc5209607`
- Track: `clinical-trials`
- DOI: `10.2196/jmir.6482`
- PMCID: `PMC5209607`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc5209607` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5209607&retmode=xml` (SHA-256: `6bde3ceb617859cec2f0476cf78ae49d6a1823f3e707a76d7615406ae757ccf5`)
- `ctgov_nct00540865` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00540865` (SHA-256: `4ae04cd4763ab8ee21ad758b2ea216debd2e0d14890fb0fa744cd6f261e268c6`)

The article reports a fully remote randomized field trial of three self-guided depression apps (Project: EVO, a cognitive-training app; iPST, a problem-solving therapy app; and Health Tips, a control app). It enrolled 626 adults, with 211 randomized to iPST, 209 to Project: EVO and 206 to Health Tips. Its main outcome tables are Table 1 (baseline characteristics by arm), Table 2 (predictors of app use and follow-up), and Table 3 (growth-model fixed effects for the PHQ-9 and Sheehan Disability Scale). The ClinicalTrials.gov record is pinned in the source snapshot but was not used for any check in this bundle. Study design, sample sizes, and the arm assignment counts used below are the ones printed in the article text and in the Table 1 column headers.

## Audited Claims & Verbatim Quotes

Every sealed check is a contingency check on a printed count and its printed percentage. Each check's `source_locator` is the Table 1 passage that prints the row, and the Table 1 column header passage supplies the arm denominators. The two text checks quote the Results sentence that prints the count, the denominator, and the percentage.

The Table 1 rows checked were: Male; University education; Married; Employed; Racial/ethnic minority; African American; Asian; White; more than one race; Native Hawaiian/Pacific Islander; Hispanic (any race); Psychotic symptoms (counts only); Psychiatrist; Therapist; Group; Book; and Medication. The header prints EVO n=209, iPST n=211, HT n=206, and Total n=626. The text sentences checked were "(494/626, 79.0%)" in the Participant Flow paragraph and "A total of 354/626 (56.6%)" in the Assessment Adherence paragraph.

## Deterministic Forensic Verification

Rows run: 18 Table 1 rows, 2 Results percentages, 22 Table 3 B/SE/p triples checked by hand, 15 Table 2 predictor rows examined by hand (5 block-1 P values matched their test; none of the 14 block-2 P values matched), and the Results p-values and counts listed in the inventory. In 16 of the 18 Table 1 rows the percentages were tested: 64 printed cells, of which 32 do not reproduce against the printed arm n or the Total n.

Rows sealed: 19 contingency checks. Sixteen are Table 1 rows with failing percentages, one is the Psychotic symptoms row total, and two are Results percentages. No passing row was sealed, because the verdict is a finding. Each sealed percentage check reports every printed cell of its row, so the passing cells of those rows appear in the same check with no anomaly.

Each arm's percentage was computed as count divided by its printed n, rounded half-up and half-even to the printed decimals. The three arm counts sum to the printed Total for every row except Psychotic symptoms, where they sum to 85 against 155. Among the 16 percentage rows, the printed HT value reproduces in 11 and the printed Total value in 15; the one failing Total cell is Employed (70.5 printed; 441/626 = 70.45%, which rounds to 70.4).

The Results sentence "494/626, 79.0%" gives 78.91%, which rounds to 78.9 at one decimal. The sentence "354/626 (56.6%)" gives 56.549%, which rounds to 56.5, so the printed 56.6 is 0.05 above the exact value at one decimal, beyond half a unit.

The number of checks named in this report (19) matches the `checks` list in `proof.json`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main pattern is in the two active-arm columns. In the ten demographic rows where the EVO cell fails (Male, University education, Married, Employed, Racial/ethnic minority, African American, Asian, White, more than one race, and Hispanic), the EVO cell reproduces with n=211. The iPST cell that fails against its printed n of 211 reproduces with n=209 in nine of those rows and in the Native Hawaiian/Pacific Islander row. The same counts therefore give the printed percentages when the two arms' n values are exchanged. The HT and Total columns reproduce with their printed n values in those rows, apart from the Hispanic HT cell. The article's text assigns 211 to iPST and 209 to Project: EVO, so the swap is not what the paper states. The swap is a diagnostic of the pattern only.

The second pattern is in the lower block (Psychiatrist, Therapist, Group, Book, and Medication). There, most cells reproduce on a common denominator of 209 for all three arms, not on their printed n values of 211 and 206. Two cells fail on 209 as well: Group, EVO (15/209 = 7.18%, which rounds to 7.2, against the printed 7.1) and Medication, HT (39/209 = 18.66%, which rounds to 18.7, against the printed 18.6). On the printed HT n of 206 that cell is 18.93%, so it fails on either denominator. No footnote gives a shared denominator for this block.

The Psychotic symptoms row is different in kind. Its three arm counts sum to 85 against a printed total of 155, a difference of 70. Unanswered items cannot explain this, because a row total equals the sum of its own arm counts however many people answered. The printed total percentage of 21 fits 85 over 396 (21.5%, derived) and does not fit 155 over 396 (39.1%) or 155 over 626 (24.8%), so the count 155 is the more likely misprint. The 396 is the sum of the 159 and 237 participants the Results classify by baseline SDS.

The percentages of the Psychotic symptoms and Other psychiatric treatment rows were not sealed. Table 1 places both rows under the heading "First-use variable", together with the SDS, GAD-7 and AUDIT-C, which were completed by fewer participants than were randomized. The Other psychiatric treatment percentages (58, 52, 56 and 56) do not fit the full arm sizes, but the total fits the smaller group: 222/396 = 56.1% (derived). The arm sizes of that group are not printed. This is a subgroup denominator, not a discrepancy.

The two text percentages are small: 494/626 = 78.9% against 79.0% printed, and 354/626 = 56.5% against 56.6% printed. Both gaps are just above half a unit at one decimal.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under every printed denominator that could apply: the arm n values 209, 211, and 206, and the Total n of 626. The listed matches in each `counterfactual_summary` are the only reproductions found. A reproduction under another printed denominator is not treated as clearing a cell, because the paper gives no reason for using that denominator and does not state a denominator note for Table 1. The verdict rests on the printed values and the kernel arithmetic, and the paper's own methods do not say which denominator applies to the percentages.

The only Table 1 footnote is the one quoted as `missing_data_footnote_quote` in each check: "EVO had a significantly higher rate of baseline medication use than iPST and HT." It concerns medication use and does not describe missing data, so it is cited as the closest printed note and not as a missing-data statement. The footnote does not explain any percentage in the table.

Sensitivity to rounding: each sealed cell misses by more than half a unit at its printed decimals, so the rounding tolerance does not account for any of them. For the 0 and 1.0 printed percentages in the Native Hawaiian/Pacific Islander and American Indian rows, the printed decimals are the printed decimals, and the values reproduce at those decimals; those cells were not sealed.

Other items in the article were checked by hand and not sealed. Table 3 p-values all lie inside the rounding range of their printed B and SE under a normal reference, with degrees of freedom not printed. One pair of counts conflicts on its labels and was not sealed. Table 1 prints 374 (59.7%) racial/ethnic minority participants, while the Results print 376/626 (60.1%) non-Hispanic white participants. The two sum to 750, above 626. The paper does not define minority status, so the pair is listed only. The remission counts and the chi-square statistics in the Results (for example 28/56, 39/79, 24/76 with chi-square 6.46 on 2 df giving p = 0.040) reproduce.

Table 2 contains two P value columns that cannot be assigned. In the first block, the P values match a log-scale Wald test on the Any-use odds ratio in all five rows tested. In the second block, none of the 14 printed P values matches either the Beta (SE) test or the Any-follow-up OR (SE) test within 0.005, and the paper does not state which statistic the column reports. The mismatch is listed in the inventory and not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed values in this article's Table 1 and two Results percentages. It does not test the outcome analyses. Table 3 was checked by hand, not by a sealed check, because its degrees of freedom are not printed. The Multimedia Appendix 1 material was not downloaded, so its follow-up analyses, adherence sensitivity results, and perceived-burden data are unavailable. The ClinicalTrials.gov registry record was pinned but not compared with the article's outcome list.

The Results text makes several further claims that could not be sealed: a Table 2 P of .001 for the GAD-7 rate ratio (table SE gives p about 0.05 on the log scale), the text's older-age follow-up statement (RR 1.08, P=.02, against a table Beta/SE giving p about 0.05), the minority-status OR of 1.26 with P<.001 (the table SE gives p about 0.008 on the log scale), and a 23% reduction stated for RR 0.78 (which is 22%). The count of 159 mild and 237 moderate disability participants sums to 396 against 626 randomized, which is consistent with the SDS being a first-use variable.

The appendix was not available, so a denominator note printed only there would not have been seen. The overall verdict is FINDING_CONFIRMED, and the headline impact is recorded as not affecting the headline, because the sealed cells are baseline descriptive rows and two Results percentages, and no outcome estimate is computed from them.
