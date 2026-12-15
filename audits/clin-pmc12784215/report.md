# Audit Report: Zoliflodacin versus ceftriaxone plus azithromycin for treatment of uncomplicated urogenital gonorrhoea: an international, randomised, controlled, open-label, phase 3, non-inferiority clinical trial

- Work ID: `clin-pmc12784215`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(25)01953-1`
- PMCID: `PMC12784215`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is an international, multicentre, open-label, phase 3 non-inferiority trial comparing oral zoliflodacin (`n=621`) with intramuscular ceftriaxone plus oral azithromycin (`n=309`) across 17 outpatient clinics in five countries (`DOI 10.1016/s0140-6736(25)01953-1`). Canonical anchors are the PMC JATS XML (`pmc_pmc12784215`) and ClinicalTrials.gov record `NCT03959527` (`ctgov_nct03959527`), hashed in `source_snapshot.json`. No figure images were inspected.

## Audited Claims & Verbatim Quotes

We audited four anchors covering Results regional prose (`para360`), Table 1 regional distribution (`tbl1`), Table 2 primary urogenital microbiological cure (`tbl2`), and ClinicalTrials.gov alignment (`NCT03959527` in `para120` and `para340`). Verbatim XML text in `para360` states: `"Most participants were from South Africa (455 [46%] participants), followed by Thailand (270 [29%] participants), the USA (158 [17%] participants), and Europe (78 [8%] participants)."`, whereas Table 1 reads: `"Region South Africa 278 (45%) 146 (47%) Thailand 181 (29%) 89 (29%) USA 107 (17%) 51 (17%) Europe 55 (9%) 23 (7%)"`. Missingness and exclusion context in `para340` explains: `"One site screened an additional 32 participants (31 of whom were randomly assigned and treated); however, after identification of a serious breach of Good Clinical Practice, all participant data from this site were excluded from statistical analyses."`.

## Deterministic Forensic Verification

1. `chk-results-region-prose` (`contingency`): In `para360`, the four regional counts sum to `455 + 270 + 158 + 78 = 961` against the `N=930` randomly assigned cohort, exceeding the reported cohort total by `31` participants. Furthermore, `455 / 930` is `48.92%` (`49%` at zero decimals), contradicting the printed `46%`. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-region-table` (`contingency`): In Table 1, South Africa (`278` zoliflodacin + `146` comparator = `424`), Thailand (`181 + 89 = 270`), USA (`107 + 51 = 158`), and Europe (`55 + 23 = 78`) sum to `621` and `309` (`N=930` total), and all eight arm-specific integer percentages (`45, 29, 17, 9, 47, 29, 17, 7`) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-cure` (`contingency`): Primary microbiological intention-to-treat cure rates at test of cure (`460/506 = 90.91% -> 90.9%` vs `229/238 = 96.22% -> 96.2%`; total `N=744`) reproduce cleanly at 1 decimal place. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct03959527` (`registry_diff`): NCT03959527 was submitted on `2019-05-02` ahead of the `2019-11-06` study start (-188 days, prospective), records actual enrollment `1011` matching the `1011` screened participants (`para340`), and matches the primary urogenital microbiological cure outcome. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Comparing `para360` with Table 1 and `para340` isolates the exact arithmetic origin of the discrepancy. Thailand (`270`), the USA (`158`), and Europe (`78`) are identical between `para360` and Table 1. Only South Africa differs: `para360` prints `455` while Table 1 sums to `278 + 146 = 424`. Notice that `424 / 930 = 45.59%`, which rounds to `46%`—the exact percentage printed in `para360` next to `455`. Meanwhile, `455 - 424 = 31`, matching the exact `31` randomly assigned participants from the excluded South African site in `para340` where a Good Clinical Practice breach occurred. Consequently, the prose sentence inadvertently kept the pre-exclusion South Africa count (`455`) alongside the post-exclusion cohort percentage (`46%` of `930`), while Thailand, USA, Europe, Table 1, and all primary efficacy tables used the clean post-exclusion `N=930` dataset.

## Falsification Checks & Alternative Explanations

We tested whether `961` could represent an intention-to-treat sensitivity cohort including all `930 + 31 = 961` randomised participants before excluding the GCP-breach site. If `961` were the intended denominator in `para360`, then `455 / 961 = 47.35%` (`47%`, not `46%`), `270 / 961 = 28.10%` (`28%`, not `29%`), `158 / 961 = 16.44%` (`16%`, not `17%`), and `78 / 961 = 8.12%` (`8%`). Thus three of the four printed percentages (`46%`, `29%`, `17%`) require the `930` post-exclusion denominator (`424/930=46%`, `270/930=29%`, `158/930=17%`, `78/930=8%`), falsifying any `961`-denominator explanation and proving a single un-updated South Africa count (`455` vs `424`).

## Limitations & Scope of Verdict

This audit establishes that the `para360` South Africa count is a confirmed post-exclusion editing artefact while Table 1, Table 2 primary cure proportions, and `NCT03959527` registration reproduce cleanly. The audit did not re-run stratified Miettinen-Nurminen confidence interval models for Table 2-3 treatment differences or Clopper-Pearson exact intervals for extragenital subgroups.
