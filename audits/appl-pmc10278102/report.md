# Audit Report: Impact of state legislation and institutional protocols on opioid prescribing practices following pediatric tonsillectomy

- Work ID: `appl-pmc10278102`
- Track: `applied-econ`
- DOI: `10.1002/lio2.1074`
- PMCID: `PMC10278102`
- Journal: Laryngoscope investigative otolaryngology

## Target Work & Canonical Source Anchors

- `pmc_pmc10278102` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10278102&retmode=xml` (SHA-256: `a7a5800c1473b135e490415dd3be9186b366c5a7339c3b99804c764d29684395`)

This is a single-center retrospective cohort of pediatric tonsillectomy patients at one academic children's hospital, covering 2014 to 2021. The outcome is the number of oxycodone doses per discharge prescription. Table 1 gives a total cohort of 1522 children, split into Period 1 (N = 837, before 1 January 2018), Period 2 (N = 483, 1 January 2018 to 1 March 2020) and Period 3 (N = 202, after 1 March 2020). The abstract gives 1552 records instead of 1522. Every value below is either printed in the JATS tables (Tables 1 to 4) or computed from them; a value is labelled derived when it was calculated from printed counts. Figures 1 and 2 are images and no value was read from them. Tables 2 and 3 print relative rates and hazard ratios with confidence intervals and significance marks, but no standard errors or test statistics.

## Audited Claims & Verbatim Quotes

The audit tested three things: whether the Table 1 counts reconcile to the printed period and total Ns, whether the raw means in Table 1 reconcile to the total-cohort means, and whether the Table 4 event counts reconcile to their printed column totals. Each check is anchored to a verbatim Table 1 or Table 4 row through `desk.py quote`. The Methods sentence used as the methods anchor is the Period definition and mean-and-SD description in section 2.4. The narrative claims that restate table values were also compared with the tables. Those comparisons are listed in the Deterministic section and are not counted as checks.

## Deterministic Forensic Verification

Rows run: 21 categorical rows of Table 1, each across Periods 1 to 3 and the total column, giving 84 printed percentage cells. Eight partitions were run as count-sum reconciliations across the same four columns, giving 32 partition-column sums. Four raw unadjusted means were run (oxycodone doses, age, length of stay, prior-year encounter count). The Table 4 column totals were run as contingency margins. Twelve checks were sealed as REPRODUCED_CLEAN: eight denominator reconciliations (sex, race and ethnicity, county, surgery site, insurance and encounter type at the total column; ASA status and surgical indication at Period 2), three raw-mean reconciliations (age, length of stay, prior-year encounters) and one Table 4 margin check.

Sibling-variable failures, listed as required before any conservation check is counted. Surgical indication, Period 1: 787 + 49 = 836 against a printed N of 837 (one short). Surgical indication, total: 1458 + 63 = 1521 against 1522 (one short). ASA status, total: 196 + 975 + 349 = 1520 against 1522 (two short), and the printed ASA 3-or-more total of 349 conflicts with its own period cells, 256 + 66 + 29 = 351. Oxycodone doses, raw mean: at point values the subgroup means imply a total of 43.83 (derived), against a printed 43.6. These four failures are not sealed, for the reasons in the Falsification section.

Rows that miss or sit near a threshold, all derived from printed counts. Surgical indication total, percentage 95.9 printed: 1458/1522 gives 95.80 (derived, difference 0.105 points); it reproduces at 95.86 with the 1521 row-sum denominator. ASA 3-or-more, Period 1: 256/837 gives 30.59 (derived) against a printed 30.5, a difference of 0.085. Surgical indication, Period 1: 787/837 gives 94.03 (derived) against a printed 94.1, a difference of 0.074. Recurrent tonsillitis, Period 1: 49/837 gives 5.85 (derived) against a printed 5.9, a difference of 0.046. Every other printed percentage cell is within 0.05 points of its derived value.

Table 4 p-value. The printed p of .182 is not attributed to a named test. The uncorrected chi-square on the printed 7 by 3 counts gives chi-square 18.90 with 12 degrees of freedom and p of 0.091 (derived). The Methods name chi-square and Fisher exact tests without assigning them to this table. Because most expected counts are small, an exact test would be the usual comparison; it was not computed here.

Narrative claims compared with the printed tables (not sealed). The abstract gives 1552 records; Results and Table 1 give 1522. Results give Period 2 emergency visits as 19 of 483, while the Table 4 column total is 22. Results give Period 3 as 3 percent (5 of 202); the derived value is 2.5 percent. Results give Period 3 as 23 plus or minus 17 for doses; Table 1 prints 16. The abstract gives the Period 1 range as 4 to 493; Table 1 prints 3 to 493. Results give males as 47 percent and females as 53 percent; Table 1 prints males as 803 (52.8 percent) and females as 719 (47.2 percent). The abstract and Results give a 9 percent per-year decline with interval -13 to -5 percent; Table 2 prints an adjusted rate ratio of 0.92 (0.88, 0.96), which is a derived 8 percent decline with interval 4 to 12 percent. Table 1 labels the median row "Medium (IQR)".

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity thresholds follow the kernel tolerance. A printed one-decimal percentage is flagged only when the derived and printed values differ by more than two half-units, that is more than 0.10 points. Applied to all 84 cells, one cell exceeds 0.10 (the surgical-indication total at 0.105 points), and it is not sealed because it misses its own rounding interval by less than 0.2 points and reproduces with the 1521 denominator. Two further cells lie between 0.05 and 0.10 points. For denominator checks the kernel tests exact equality of the subgroup sum with the stated N, so any nonzero gap would flag.

For the doses mean, the printed subgroup means are integers, so each can sit up to 0.5 above or below its printed value. Under those bounds the derived total mean spans 43.33 to 44.33 (derived), which contains the printed 43.6. The point-value discrepancy of 0.23 is therefore a rounding effect of the printed precision, and the row is not sealed.

For the ASA total, the printed 22.9 percent corresponds to a count of 349 (derived 22.93), while the period cells imply 351 (derived 23.06 percent, printed as 23.1). The printed percentage and the period cells therefore point to different counts, and both are stated.

For the surgical indication in Period 1, the printed 94.1 and 5.9 percent reproduce with a denominator of 836 (derived 94.14 and 5.86). With N = 837, 94.1 reproduces only if the SDB/OSA count is 788 (derived 94.15), which conflicts with the printed 787 and with the total column of 1458. The counts that would make the row sum to 837 are therefore not uniquely identified.

## Falsification Checks & Alternative Explanations

The surgical-indication gaps (one patient in Period 1, one in the total) could arise from a missing indication field or a transcription error. Neither the text nor a footnote mentions a missing category, so the gap is reported here and not sealed. The same is true of the ASA total, where the printed 349 conflicts with the period cells, and the printed percentage matches 349 while the cells and N match 351.

The doses mean fails at point values but is consistent under the rounding bounds of its integer-printed subgroup means. It is reported and not sealed, so the sealed mean checks use only age, length of stay and prior-year encounters, whose subgroup means are printed to one decimal and whose totals reconcile at point values.

The Table 4 p of .182 cannot be recomputed without naming the test. The uncorrected chi-square (p of 0.091, derived) differs from the printed value, but a test-choice difference would explain it, so it is not sealed. The narrative figures (abstract record count, Period 2 emergency count, Period 3 percentage, Period 3 standard deviation, minimum range, sex split, and the 9 percent per-year decline) each conflict with a printed table value; each could be a transcription slip in the text. None of them changes a sealed check.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on twelve checks: eight denominator reconciliations, three raw-mean reconciliations and one contingency margin check. It does not assert that the paper's inferential claims are correct. The regression and hazard-ratio tables (Tables 2 and 3) were not recomputed because they print no standard errors or test statistics, and the standardized mean differences were not recomputed because the comparison pair is not stated. The Table 4 test was not identified, and no exact test was computed. Figures 1 and 2 were not read. No patient-level data were available, so the one-patient gaps and the doses rounding question cannot be resolved from the paper alone.
