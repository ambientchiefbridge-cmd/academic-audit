# Audit Report: Long-Term Efficacy and Safety of Ozanimod in Moderately to Severely Active Ulcerative Colitis: Results From the Open-Label Extension of the Randomized, Phase 2 TOUCHSTONE Study

- Work ID: `clin-pmc8256627`
- Track: `clinical-trials`
- DOI: `10.1093/ecco-jcc/jjab012`
- PMCID: `PMC8256627`
- Journal: Journal of Crohn's & colitis

## Target Work & Canonical Source Anchors

The target is the open-label extension (OLE) report of the phase 2 TOUCHSTONE trial in moderately to severely active ulcerative colitis, published in 2021. The canonical source is the PMC JATS XML record anchored below. Three trial registrations (NCT01647516, NCT02435992, NCT02531126) are cached as ClinicalTrials.gov JSON; this audit did not run a registry comparison, so no registered outcome is compared with the paper.

- `pmc_pmc8256627` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8256627&retmode=xml` (SHA-256: `254bc45aec25d4297f11f261f9a17840651b40cea58a37e394172634d1180012`)
- `ctgov_nct01647516` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01647516` (SHA-256: `2fd8e8d8c3b1434d738168e76c8b52671bf7e071f3cac6fb7273a3ef878715ef`)
- `ctgov_nct02435992` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02435992` (SHA-256: `1832eba78f1c8a46c4693a0081f656167df34d42b872b33a364c7c49c7cd1636`)
- `ctgov_nct02531126` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02531126` (SHA-256: `e2edc4d4fa38988814dbd2eef33d896d6dc2b50aca3249a079b2985f457dc58f`)

The printed design facts used here are: 197 patients received double-blind treatment, 170 entered the OLE, and the data cutoff was November 15, 2019 as printed in the text. The source record lists two supplementary files; they were not part of the cached text and were not read.

## Audited Claims & Verbatim Quotes

Each quote below was returned by `python tools/desk.py quote` and is stored verbatim in `proof.json`. The flattened JATS text is quoted as the tool returns it.

1. Randomized arms of the 170 OLE entrants (Results 3.1): "originally randomized to placebo, 0.5 mg ozanimod HCl and 1 mg ozanimod HCl, respectively]. Of these, 81 patients" with the printed split 55, 56 and 59.
2. Entry cohorts (Results 3.1): "seven [all non-responders] entered during the maintenance period, and 82 (22 non-responders and 60 responders [of whom 29 were remitters]) entered at the end of the" with the printed 81 and 7 from the adjacent sentence.
3. Annual discontinuations (Table 1, printed): "OLE week 56 123 47/170 47 27.6 OLE week 104 102 21/123 68 17.1 OLE week 152 84 18/102 86 17.6 OLE week 200 71 13/84 99 15.5".
4. Discontinuations for adverse events (Results 3.3): "TEAEs leading to study drug discontinuation during the OLE were reported for 17 patients [10%; eight originally in the ozanimod HCl 0.5 mg group, four in the ozanimod HCl 1 mg group".
5. Denominator statement (Methods 2.3): "Analyses were performed on all randomized patients who received at least one dose of study drug in the OLE."

The text also prints 170 patients with 71 remaining [42%] and 99 discontinued [58%]. The Table 2 and Table 3 counts were read directly from the flattened table text; they are reported in the checks below only where they reconcile.

## Deterministic Forensic Verification

Four substantive checks were sealed, all of type `supplement_conservation` in denominator_conservation mode, with declared exclusions set to zero because none is printed for these partitions. Each check tests whether mutually exclusive printed counts sum to the printed total.

- chk-1: 55 + 56 + 59 = 170. The partition holds with no declared exclusion.
- chk-2: 71 + 47 + 21 + 18 + 13 = 170. The completers at week 200 plus the four discontinuation intervals account for all 170 entrants. The printed cumulative column (47, 68, 86, 99) and the completed column (123, 102, 84, 71) are derived by subtraction and match the printed values.
- chk-3: 81 + 7 + 82 = 170. The printed entry sentence and the derived split of responders and non-responders also agree. Derived: non-responders 78 + 7 + 22 = 107, less the three reclassified induction responders, gives 104, which is the printed non-responder count. Responders 3 + 60 + 3 = 66, which is the printed responder count.
- chk-4: 8 + 4 + 5 = 17. The adverse-event discontinuations by original arm sum to the printed total. Derived: 17 / 170 = 10.0 percent, matching the printed 10 percent.

Percentages were recomputed as derived values, not as checks. Table 1 percentages reproduce from the printed counts over the printed denominators: 47/170 = 27.65 (printed 27.6), 21/123 = 17.07 (printed 17.1), 18/102 = 17.65 (printed 17.6), 13/84 = 15.48 (printed 15.5). The largest absolute difference across the checked one-decimal percentages in Tables 1 and 2 and the derived OLE-week-200 and week-56 NRI percentages is 0.047 points. The Table 2 counts (72 + 98 = 170 for sex, 157 + 3 + 10 = 170 for race, 31 + 139 = 170 for prior anti-TNF exposure) also sum to 170. The printed NRI percentages reproduce as integer counts over 170 (for example 70/170 = 41.2 percent and 62/170 = 36.5 percent at week 200); those numerators are not printed and are reported here only as consistency with N = 170. The mean exposure is 478.7 / 170 = 2.82 person-years, printed as 2.8.

Verdict basis: REPRODUCED_CLEAN requires two substantive verified checks; four were sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the sealed checks is a partition: if any printed subgroup count changed by k, the sum would deviate from the printed total by k. Every partition checked here sums exactly, so no counterfactual adjustment is needed to reproduce the printed totals.

Sensitivity thresholds are derived from the kernel tolerance. A one-decimal printed percentage flags only when the derived and printed values differ by more than 2 times the half-unit, which is 0.10 points. An integer-printed percentage flags only when they differ by more than 1.0 point. Against these thresholds, the printed percentages in Table 1 and the derived NRI percentages do not flag. The printed integer percentages "58 percent" and "42 percent" (derived 58.24 and 41.76) do not flag.

Four printed values differ from figures derived from printed medians. The text states that the median CRP fell by 25 percent from 4.7 mg/L to 2.9 mg/L, a derived change of 38.3 percent. It states a 35 percent fall to 2.3 mg/L at week 8, a derived change of 51.1 percent. It states the median faecal calprotectin fell 68 percent to 288.5 ug/g at week 8, a derived change of 75.1 percent, and fell 63 percent to 502.0 ug/g at study end, a derived change of 56.7 percent. These differences exceed the 0.2-point threshold, so they are reported here as discrepancies. No kernel check type covers a percentage change in medians, so they were not sealed as checks, and they do not change the verdict. A different statistic, such as the median of per-patient percentage changes, could account for them, but the paper does not state which statistic was used, so this is not established.

## Falsification Checks & Alternative Explanations

- Whole-row duplication: no Table 1, Table 2 or Table 3 row is duplicated elsewhere in the table, and the precheck reported no cloned tuples.
- Partition alternatives: the 170-patient totals are the OLE entrants. The 27 patients who did not enter the OLE are not printed by arm, so no alternative denominator is needed to reconcile the arms.
- Median-change statements: the alternative explanations are a different statistic, a rounding of the printed medians, or a figure-based value. None is stated in the text, so each is recorded as unresolved rather than ruled out.
- Registry facts: the cached registry JSON for NCT01647516 contains date fields that the precheck flagged as a post-completion update of 2262 days. These are registry facts, not arithmetic findings, and were not counted.
- Table 3 percentages: each of the twelve printed adverse-event rows reproduces from its count over 170, within 0.05 points. They were not sealed as a separate check because they are single-row proportions.
- Overall: the sealed partitions and the Table 1 percentages are consistent with one another, so no single printed value is implicated.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic reconciliation of the printed counts, percentages and subgroup totals in this report. It makes no statement about trial conduct, efficacy, safety or the validity of the clinical conclusions. Supplementary Tables 1 and the supplementary material were not read. Figures 2 through 6 were not read, and the observed-case percentages for response and remission (for example 93.3 percent and 82.7 percent at OLE week 200) have denominators that are printed only in the figures, so they were not recomputed. No p-values or confidence intervals are printed, so no test-statistic or ratio check was run. The four sealed checks are the only substantive checks; the remaining items are listed as derived or discrepant values and were not counted.
