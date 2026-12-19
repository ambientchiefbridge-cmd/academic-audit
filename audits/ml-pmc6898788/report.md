# Audit Report: Integrative molecular and clinical modeling of clinical outcomes to PD1 blockade in patients with metastatic melanoma.

- Work ID: `ml-pmc6898788`
- Track: `ml-compbio`
- DOI: `10.1038/s41591-019-0654-5`
- PMCID: `PMC6898788`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a Nature Medicine research article published 2019-12-02. The canonical source is the PMC JATS XML, cached as `pmc_pmc6898788` with the SHA-256 recorded in `source_snapshot.json`. The paper reports a cohort of 144 patients with metastatic melanoma treated with anti-PD1 immune checkpoint blockade (nivolumab or pembrolizumab), with whole-exome and whole-transcriptome sequencing of pre-treatment tumors. The article contains one table (Table 1, cohort clinical characteristics) and fifteen figures.

Crossref lists one correction, DOI 10.1038/s41591-020-0975-4, dated 2020-06-19. The correction concerns an author surname; it is recorded in the `prior_scrutiny` field of `proof.json`. The paper names two public GitHub repositories for its data and analysis code. Neither was retrieved for this audit.

## Audited Claims & Verbatim Quotes

Table 1 reports cohort characteristics as counts with percentages. Its footnote reads: "The number of patients with the given characteristic is shown, with the number in parentheses indicating the percentage of patients represented." The total row reads "Total cohort 144 (100)". Nine blocks of categories in the table were checked against that denominator. Within each block the printed categories are treated as mutually exclusive. The LDH and ECOG blocks include explicit "Unknown" rows.

The results text describes the same cohort's prior ipilimumab exposure in a different place. The Fig. 1 summary sentence reads: "A total of 44% (n = 64) of patients had previous treatment with ipilimumab, whereas 56% (n = 80) were naive to ipilimumab." Table 1 reads "Previous ipilimumab Yes 60 (41.7) No 84 (58.3)". A later Results passage reads "patients with previous exposure to ipilimumab in anti-CTLA4 ICB (n = 60) and patients who were naive to ipilimumab (n = 84; Fig. 3a)." The Fig. 3b legend also prints "naive (n = 84) and pretreated (n = 60)". The three places that print 60 and 84 agree with each other. The Fig. 1 sentence is the only place that prints 64 and 80.

Verbatim locators for each block were extracted with `desk.py quote` and are stored in `proof.json`.

## Deterministic Forensic Verification

Ten rows were run and nine are sealed. No check was released.

The nine sealed checks are denominator reconciliations (`supplement_conservation`, mode `denominator_conservation`). Each block's counts are summed and compared with the total of 144. The printed percentages were recomputed as count divided by 144, rounded half-up to one decimal place. All nine blocks conserve the denominator, and all 27 printed percentages reproduce. Printed values are the counts and percentages in Table 1. Derived values are the exact percentages: drug 40.97 and 59.03; sex 41.67 and 58.33; stage 6.94, 5.56, 12.50 and 75.00; brain metastases 11.11 and 88.89; LDH 49.31, 48.61 and 2.08; ECOG 68.75, 25.69, 1.39, 0.69 and 3.47; primary site 72.92, 13.19, 6.94 and 6.94; line of therapy 49.31 and 50.69; prior ipilimumab 41.67 and 58.33. The ECOG value of 68.75 lies exactly on a rounding boundary and reproduces as 68.8 under round-half-up.

The tenth row compared the Table 1 count of 60 patients with prior ipilimumab exposure with the Fig. 1 sentence count of 64 (and 84 with 80 for the complement). The difference is four patients in each cell. Table 1, the Fig. 3 Results passage and the Fig. 3b legend all print 60 and 84, and the subgroup analyses use those counts. The Fig. 1 sentence is the only place that prints 64 and 80. Because the sentence is contradicted by three other places in the paper, it is treated as a transcription-level discrepancy under the audit rules and is not counted. It is not in the checks list.

Near-threshold rows and discrepancies that were not sealed as findings:

- Fisher's exact test, printed as P = 0.06, compares cutaneous and occult melanomas (51 responders among 124) with acral and mucosal melanomas (4 responders among 20). Recomputed as a two-sided Fisher test with all other patients as non-responders, the table gives P = 0.085. With progressors only as the comparator (51 of 103 against 4 of 17) the recomputed value is P = 0.065. Both values are above 0.05, so the significance decision is unchanged. This row is excluded from the checks list.
- The Mann-Whitney-Wilcoxon P values throughout the figure legends (for example P = 0.026, P = 1.1 × 10^-6 and P = 0.27) cannot be recomputed. The per-patient values are not in the article and were not retrieved from the repositories.
- Fig. 1 response categories are printed as 45% progressive disease, 14% stable disease, 3% mixed response, 26% partial response and 12% complete response, with an overall response rate of 38%. The Fig. 1 legend gives 65 progressors, 55 responders and 24 SD or MR patients. Recomputed against 144, these are 45.1%, 38.2% and 16.7%, consistent with the printed precision (14% plus 3% is 17%). The legend counts were read from the figure legend text, not from the image.

Rows run: 10. Rows sealed: 9. Rows released: 0.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the uncounted ipilimumab discrepancy. Table 1, the later Results passage and the Fig. 3b legend carry 60 and 84. The Fig. 1 sentence carries 64 and 80. Each route matches its own printed percentages: 60 of 144 gives 41.7%, as in Table 1, and 64 of 144 gives 44.4%, which rounds to the sentence's 44%.

Counterfactual values. If 60 and 84 are correct, the Fig. 1 sentence would read 41.7% and 58.3%, and the printed 44% and 56% would be the non-matching figures. If 64 and 80 are correct, Table 1 would need to read 64 (44.4%) and 80 (55.6%) to conserve the denominator of 144 and reproduce the printed percentages in the sentence. The printed percentage 44% admits counts of 63 or 64, because 63 of 144 gives 43.75%, which rounds to 44%. The printed 41.7% admits only 60, because 59 gives 41.0% and 61 gives 42.4%. The Table 1 cell is therefore the more precisely determined of the two.

Sensitivity. The denominator reconciliations have no tolerance question, because each block either sums exactly to 144 or does not. Each printed percentage is compared with its recomputed value at one decimal place.

## Falsification Checks & Alternative Explanations

Alternative explanations for the ipilimumab mismatch were considered. First, a missing-data exclusion: Table 1 has no unknown row for ipilimumab, and the 60 and 84 cells sum exactly to 144, so no exclusion reconciles 64 with 60. Second, a different population: the Fig. 1 sentence describes the total cohort in the same paragraph as the 144 total, so no subset is identified. Third, a different time anchor: both statements describe prior ipilimumab exposure, and neither identifies a different treatment window. Fourth, a rounding explanation: 41.7% is printed for Table 1, and only 60 gives that value, so rounding does not explain the gap of four patients. Fifth, transcription: the 60 and 84 counts appear in three places and the 64 and 80 counts in one, so a transcription-level error in the one sentence is not ruled out. That explanation places the row on the audit's never-finding list, so it is not counted.

For the nine denominator checks, the alternative explanations were the inclusion or exclusion of rows labelled Unknown. The LDH block includes 3 Unknown patients and the ECOG block includes 5. Both are printed as rows within the 144 total, so they were included as part of the partition rather than inferred from the sum. No block required an alternative denominator. The methods quote used for all nine checks is the Table 1 footnote quoted above.

For the Fisher's exact test row, the paper names the test and the alternative denominators tried above (progressors only, and all other categories) bracket the printed P = 0.06 at 0.065 and 0.085. The significance decision is unchanged under both, so the row is recorded in the discrepancy list only.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on nine Table 1 denominator reconciliations. The prior ipilimumab discrepancy (60 in Table 1 and two other places, 64 in the Fig. 1 sentence) is recorded and not counted. The verdict covers the JATS XML of the article only. Figures were not read as images. The individual-level data and the two GitHub repositories were not retrieved, so the Mann-Whitney-Wilcoxon tests, the Fisher test P values and the response and mutational-load models were not recomputed.

The subgroup analyses that split patients by ipilimumab exposure (Fig. 3) print 60 and 84 in their text and legend. The prior correction (2020-06-19, DOI 10.1038/s41591-020-0975-4) corrects an author surname and does not concern these counts.
