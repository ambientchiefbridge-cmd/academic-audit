# Audit Report: T-cell immune checkpoint inhibition plus hypomethylation for locally advanced HER2-negative breast cancer

- Work ID: `clin-pmc11873355`
- Published DOI (from precheck external metadata): `10.1136/jitc-2024-010294`
- PMCID: `PMC11873355`
- Journal: Journal for immunotherapy of cancer (2025)

## Target Work & Canonical Source Anchors

The target is a non-randomized, open-label, multicohort phase 2 window trial of decitabine followed by pembrolizumab before standard neoadjuvant chemotherapy in locally advanced HER2-negative breast cancer. The only canonical source used is the PMC JATS XML, `pmc_pmc11873355`, recorded in `source_snapshot.json`. Precheck found three printed tables, four figures, two NCT identifiers, zero retracted references, and no prior-scrutiny notice.

The trial registration NCT02957968 was cached and read. Its registered primary outcome is the percentage increase in tumor and stromal TIL from baseline to post-treatment biopsy, which matches the paper's stated primary endpoint. Its registered actual enrollment is 46, matching the printed total of 46. The registration was posted on 2016-11-08, before the registered start date of 2017-01-24, so the precheck retrospective-registration flag is false. The second identifier, NCT05673200, is a different, suspended metastatic trial and was not audited.

## Audited Claims & Verbatim Quotes

Four printed contingency results in Table 2 were audited. Each quote was extracted with `desk.py quote` and is the `source_locator` of the matching check in `proof.json`.

1. Table 2 pCR block: pCR by cohort (Cohort A n=20, Cohort A2 n=7, Cohort B n=16, total n=43), with counts and percentages.
2. Table 2 cCR block: cCR by cohort, same denominators.
3. Table 2 pCR versus sTIL change (sTIL change below 10% n=19; at least 10% n=17), printed P = 0.0551.
4. Table 2 cCR versus sTIL change, printed P = 0.1751.

The text states that 14 of 43 patients (32.6%) achieved pCR, with 11 of 27 (40.7%) in Cohorts A/A2 and 3 of 16 (18.8%) in Cohort B. It also states that 24 of 43 (55.8%) achieved cCR. These sentences are consistent with Table 2 and were used as the methods quotes for the count checks.

## Deterministic Forensic Verification

Rows run through the contingency kernel: six. Rows sealed: four (checks 1 to 4, each REPRODUCED_CLEAN). The two unsealed rows are the PD-L1 CPS splits, described below. Every printed value was read from the table or the text. Derived values are the recomputed p values and the row, column, and total sums. No value was read from a figure image.

- Check 1, pCR by cohort: row sums 29 and 14 and column sums 20, 7, and 16 reproduce the printed totals. All eight printed percentages reproduce at one decimal (for example 3/16 = 18.75, printed 18.8, a tie rounded upward).
- Check 2, cCR by cohort: row sums 19 and 24 and column sums 20, 7, and 16 reproduce. All eight printed percentages reproduce.
- Check 3, pCR versus sTIL: the 2 x 2 table [[17, 2], [10, 7]] has Fisher two-sided p = 0.05512, which rounds to the printed 0.0551. Printed percentages 89.5, 10.5, 58.8, and 41.2 reproduce.
- Check 4, cCR versus sTIL: the table [[11, 8], [6, 11]] has chi-square (uncorrected) p = 0.17509, which rounds to the printed 0.1751. Printed percentages 57.9, 42.1, 35.3, and 64.7 reproduce.

Sibling variables were run before counting the conservation checks. The sTIL-split margins (19 + 17 = 36) reproduce in checks 3 and 4. The PD-L1 CPS splits (20 + 15 = 35) reproduce both their row sums and their printed percentages for pCR and cCR. Cohort-level sums in check 1 and check 2 reproduce. No sibling split failed.

Rows near a threshold: check 3 sits 0.0051 above 0.05 under the Fisher variant. The chi-square variant of the same table gives p = 0.0340, which is below 0.05. The printed value matches Fisher only, so the printed significance decision depends on the test chosen. The check records the Fisher match.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 2 counts through the margin and percentage reconciliation to the 2 x 2 splits, then to the recomputed p values compared with the printed values. The printed tables fix every cell, so no alternative table is proposed as a counterfactual.

The sensitivity is in the test choice. For check 3, the uncorrected chi-square gives 0.0340 and the Yates-corrected chi-square gives 0.0828. Only the Fisher variant reproduces the printed 0.0551. For check 4, the Fisher variant gives 0.2021 and the Yates variant gives 0.3069. Only the uncorrected chi-square reproduces the printed 0.1751. Under every variant tested, check 4 is not significant at 0.05. Check 3 is significant at 0.05 only under the uncorrected chi-square, which the footnote names but which the printed value does not match.

## Falsification Checks & Alternative Explanations

PD-L1 CPS p values were not counted. For the cCR-by-CPS comparison (printed P = 0.922), the uncorrected chi-square gives 0.9220, which matches. The Table 2 footnote names Fisher, Cochran-Mantel-Haenszel and Wilcoxon tests for the CPS comparisons, and Fisher gives 1.000. The CMH and Wilcoxon tests need stratum or rank data that are not printed. The printed value therefore matches only a test the footnote does not name for CPS. It is recorded here as a discrepancy and not as a finding, because the significance decision (not significant) is unchanged under every variant. For the pCR-by-CPS comparison, the printed value is "1"; Fisher gives 1.000 and is consistent, but a single printed digit cannot test the p value meaningfully, so it was not counted.

Denominators: Table 1 gives cohort A n = 21 and cohort B n = 18, while Table 2 gives 20 and 16. The totals reconcile: 46 enrolled, 43 proceeded to resection, and the text states that three patients did not have surgery because of progression. The cohort split of those three patients is not printed, so it was not assigned.

sTIL cohort means: the printed A/A2 means (27.0 to 33.0, reported increase 6.1%) differ by 6.0. The difference is within the rounding bounds of the printed means (plus or minus 0.05 on each). The paired n for each subgroup is not printed, so no weighted-mean conservation check was run.

Hand-checked but not sealed: the PFS figure 38 of 40 (95.0%), the progression figure 2 of 18 (11.1%), the adverse-event percentages 8 of 46 (17.4%), 3 of 46 (6.5%), and 6 of 46 (13.0%), and the Table 1 cohort sums for race, menopause, and T-stage. All reproduce. None is counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four Table 2 contingency results: two count-and-percentage reconciliations and two 2 x 2 p-value matches. It does not assess the primary sTIL endpoint, because the paired comparison names a t-test or Wilcoxon test without printing a statistic, df, or paired n. It does not assess the blood MDSC p values, the PD-L1 H-score results, the logistic regressions (described without coefficients), or the adverse-event table as a conservation check. Figures were not read. Supplemental files were not used. The registered primary outcome matches the published primary endpoint, but registry analyzed-n comparison was not sealed.
