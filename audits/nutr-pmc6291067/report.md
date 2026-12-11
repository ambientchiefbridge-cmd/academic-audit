# Audit Report: Computerization and the future of primary care: A survey of general practitioners in the UK

- Work ID: `nutr-pmc6291067`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0207418`
- PMCID: `PMC6291067`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

- `pmc_pmc6291067` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6291067&retmode=xml` (SHA-256: `4bce59dd8165b0ae7ac7a5c46652f1f59c86210886d17e20556fdf56bded5718`)

The target is a 2018 PLoS One cross-sectional online survey of UK general practitioners (GPs). Invitations went to 1,474 randomly selected GPs registered with Doctors.net.uk, and 720 responded (49%). Respondents rated how likely future technology is to fully replace a GP on six primary care tasks, and those who rated replacement likely gave a timescale. The survey also recorded workforce perceptions, burnout, satisfaction and basic demographics.

Before extraction I confirmed that the cached JATS XML hashes to the snapshot value above and that its article title matches the work title. The automated precheck counted three tables and no figures, and it flagged no leads in its fabrication, NHST, random-number or language sweeps. The precheck reports one editor and two supplementary files. The raw-data supplement (S2 File, XLSX) and the questionnaire (S1 File, DOCX) were not downloaded, so no value from them is used here. The article states that its data are in the manuscript and supporting files.

## Audited Claims & Verbatim Quotes

Quotations are the source locators returned by `desk.py quote`.

1. Table 1 demographics (`t001`): "Characteristic GPs (N = 720) Number (percent) Demographics Male 397 (55.1) Female 323 (44.9) Age 24-34 53 (7.4)". Male and female counts sum to 720.
2. Results, workforce and hours (`sec012`): "Among GPs who worked full time, the average number of patients seen per day was 34.7 (SD = 9.13) compared with 31.35 ( SD = 9.41) for part time GPs ( Table 1 )."
3. Table 1 overall row (`t001`): "Patients seen per day-mean no. (SD) 33 (9.4)".
4. Results, sex comparison (`sec012`): "with more male (82.6%) than female (77.4%) GPs believing physicians were likely to be replaced by technology ( p = 0.013, n = 720)."
5. Table 3 documentation row (`t003`): "Documentation (n = 578) 34.1 (30.2 to 38.1) 45.2 (41.0 to 49.3) 16.4 (13.5 to 19.7) 3.5 (2.1 to 5.3) 0.9 (0.3 to 2.0)".
6. Results, burnout (`sec012`): "38% (269/720) reported burnout."
7. Results, referral (`sec012`): "61% (444/720) considered it unlikely or extremely unlikely."
8. Abstract, documentation (`abstract`): "among them 261 (79%) estimated that the technological wherewithal would emerge during the next ten years."

## Deterministic Forensic Verification

Two checks are recorded in `proof.json`, and both reproduce.

- Check c1 (`table_ratio_and_subgroup`, subgroup mode) pools the printed full-time mean 34.7 (SD 9.13, n = 331) and part-time mean 31.35 (SD 9.41, n = 389). The pooled mean is 32.89, which the printed 33 reproduces (band [32.5, 33.5)). The pooled sample SD including the between-group term is 9.4252, which the printed 9.4 reproduces (band [9.35, 9.45)). The subgroup sizes 331 and 389 are the printed full-time count and its complement in N = 720.
- Check c2 (`contingency`) uses the printed sex row totals (male 397, female 323) and the printed percentages. A percentage of 82.6 on 397 respondents admits only the count 328, and 77.4 on 323 admits only 250. Both are integers, and 328 + 250 = 578, the printed documentation total in Table 3. The p = 0.013 printed for this comparison is not recomputed. The Methods state that group comparisons used the Mann-Whitney U test on ordinal Likert responses, and those responses are not printed, so a two-by-two table cannot reproduce that test.

Recomputations that were not counted as checks are listed for the reviewer. Each count-and-percentage pair in the text was tested against the stated denominator of 720 or the relevant subgroup total. The pair "489 (68%)" reproduces, since 489 / 720 = 67.92%. The pair "441 (61%)" reproduces, since 61.25%. Two pairs do not reproduce at the printed precision. "269 (38%)" gives 37.36%, which rounds to 37, not 38. "444 (61%)" gives 61.67%, which rounds to 62, not 61. The abstract pairs "261 (79%)" with the documentation total of 578, but 261 / 578 = 45.16%. The Discussion gives 79% for estimates of up to ten years, which matches 197 + 261 = 458 of 578 (79.24%). The Results body is internally consistent, and the abstract attaches the 5 to 10 year count to the combined percentage.

The Table 1 race rows sum to 718 (158 + 9 + 14 + 500 + 37), not 720, and no missing category is printed. The percentages printed for those rows are computed on 720. Table 1 hours, age and sex rows reproduce at printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed counts and means, through the recomputation step, to the comparison with the printed value. No printed value was changed to test sensitivity. For the subgroup pooling, the sensitivity to the choice of SD divisor is small: with a population SD (divisor N = 720) the pooled SD would be 9.4186 rather than 9.4252, and the printed 9.4 would still be the closest one-decimal value. For the documentation percentages, the counts 328 and 250 are the only integers that reproduce the printed percentages at one decimal, so no alternative count is available.

The denominators used are printed values or their complements in N = 720. The percentages reproduced here are derived from those counts. No value was read from a figure, and the paper has no figures. The Table 2 and Table 3 confidence intervals were not recomputed, because no kernel check covers proportion confidence intervals in this pipeline.

## Falsification Checks & Alternative Explanations

For the burnout and referral percentages that do not reproduce, the alternative explanation is a different denominator or a truncation convention. A burnout denominator other than 720 would fit 38%. For example, 269 / 707 = 38.05%. The article does not state a denominator for that item, so this alternative cannot be ruled out from the text. For 444 / 720, no denominator at or below 720 gives 61% under standard rounding, so truncation is the only reading that reproduces the printed value. The raw data in the S2 File would settle both points, and that file was not accessed.

For the abstract pairing of 261 with 79%, the alternative is that the abstract refers to a different subgroup. The text of the Results supports the reading given above, and the count 261 appears in the Results as the 5 to 10 year group.

For the sex comparison, the alternative is that the 82.6% and 77.4% figures use a denominator other than the printed row totals, such as respondents who answered the documentation item. The row totals sum to 720, and the documentation total of 578 is printed, so the printed denominators are the natural reading.

The race-row shortfall of two respondents may reflect a missing category that the table does not print. That is possible but not stated in the article.

## Limitations & Scope of Verdict

This verdict covers the printed Table 1 and Table 3 values, the abstract and Results sentences listed above, and the subgroup pooling of the two patient-volume means. It does not cover the Spearman correlations (for example rho = 0.511 and rho = 0.172), the Mann-Whitney p-values, the timescale distributions beyond the documentation row, or the Table 2 confidence intervals. Those depend on per-respondent responses. The S2 File raw data would allow those tests, and it was not downloaded, because downloading a file requires permission. The verdict is REPRODUCED_CLEAN on the two substantive checks. The discrepancies listed above are reported for the reviewer and were not counted as verdict findings. A reviewer applying a stricter rounding convention to single printed percentages could count the burnout and referral pairs, and I have left that choice to the reviewer.
