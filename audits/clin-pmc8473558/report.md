# Audit Report: Second asymptomatic carotid surgery trial (ACST-2): a randomised comparison of carotid artery stenting versus carotid endarterectomy

- Work ID: `clin-pmc8473558`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01910-3`
- PMCID: `PMC8473558`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the ACST-2 randomised clinical trial published in *The Lancet* (2021), which compared carotid artery stenting (CAS) against carotid endarterectomy (CEA) in 3625 asymptomatic patients with severe carotid stenosis across 130 centres in 33 countries. The canonical anchor for all checks is the PMC JATS XML full text (`pmc_pmc8473558`), verified by SHA-256 hash in `source_snapshot.json`. The trial reports registration in ISRCTN (`ISRCTN21144362`), and no ClinicalTrials.gov JSON record is associated with the paper.

In the printed text, 1811 patients were allocated to CAS and 1814 to CEA. Table 1 presents baseline demographics and clinical history. Table 2 presents 30-day procedural outcomes under both allocated columns (`n=1811` and `n=1814`) and actual first-procedure columns (`Had CAS first` 1653 and `Had CEA first` 1788). Table 3 presents non-procedural strokes during follow-up. No values were read from figure images.

## Audited Claims & Verbatim Quotes

Five claims were extracted and verified against the JATS XML using `desk.py quote`:

1. Table 2 (`tbl2`) procedural non-disabling stroke (`0-2 (non-disabling)`): `"0-2 (non-disabling) 48 (2·7%) 29 (1·6%) 0·03 45 (2·7%) 32 (1·8%) Subtotal: any stroke 61 (3·6%) 41 (2·4%) 0·06"`, alongside `"Had a carotid procedure † 1705 1736 .. 1653 1788"`.
2. Table 1 (`tbl1`) baseline sex distribution: `"Sex Male 1272 (70%) 1273 (70%) Female 539 (30%) 541 (30%)"`.
3. Table 2 (`tbl2`) composite procedural death or disabling stroke: `"Death or disabling stroke 15 (0·9%) 18 (1·0%) 0·77 17 (1·0%) 16 (0·9%)"`.
4. Table 3 (`tbl3`) total non-procedural strokes: `"Total: any non-procedural stroke 91 (5·2%) 79 (4·5%)"` over `"No procedural stroke or death * 1748 1767"`.
5. Abstract 5-year non-procedural stroke rate ratio: `"5·3% with CAS versus 4·5% with CEA for any stroke (rate ratio [RR] 1·16, 95% CI 0·86-1·57; p=0·33)"`.

## Deterministic Forensic Verification

1. `chk-t2-nondisabling-stroke-pct-denom` (`contingency`): Table 2 attaches footnote dagger (`Denominator for percentages.`) to `Had a carotid procedure` (`1705` CAS and `1736` CEA). Under these denominators, the derived percentages for `0-2 (non-disabling)` are `48/1705 = 2.815%` (rounds to `2.8%`) and `29/1736 = 1.671%` (rounds to `1.7%`), which disagree with the printed `2.7%` and `1.6%`. The Yates continuity-corrected p value on `1705` vs `1736` is `0.031` (`0.03`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-sex-by-arm` (`contingency`): Male and female counts sum to `1272 + 539 = 1811` (CAS) and `1273 + 541 = 1814` (CEA), total `3625`. All four derived percentages (`70.24%`, `29.76%`, `70.18%`, `29.82%`) round to the printed `70%` and `30%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-death-or-disabling-stroke` (`contingency`): Under `1705` and `1736`, `15/1705 = 0.880%` (`0.9%`) and `18/1736 = 1.037%` (`1.0%`), and the derived continuity-corrected chi-square p value is `0.766` (printed `0.77`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-non-procedural-strokes` (`contingency`): Among patients without procedural stroke or death (`1748` CAS, `1767` CEA), `91/1748 = 5.206%` (`5.2%`) and `79/1767 = 4.471%` (`4.5%`), matching Table 3. Verdict: `REPRODUCED_CLEAN`.
5. `chk-rr-5yr-nonprocedural-stroke` (`table_ratio_and_subgroup`): The derived geometric midpoint of `0.86` and `1.57` is `1.162`, matching `1.16`, with derived Wald p value `0.334` (printed `0.33`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Testing alternative denominators resolves the mechanism of the Table 2 percentage mismatch. Dividing `48` and `29` by the intention-to-treat column header totals (`1811` and `1814`) yields `2.650%` (`2.7%`) and `1.599%` (`1.6%`), matching the printed values exactly. However, the immediately subsequent row (`Subtotal: any stroke`, `61` vs `41`) prints `3.6%` and `2.4%`, which equal `61/1705 = 3.578%` and `41/1736 = 2.362%` rather than `61/1811 = 3.37%` and `41/1814 = 2.26%`. Every composite row below `Subtotal: any stroke` (`5/1705 = 0.3%`, `12/1736 = 0.7%`, `67/1705 = 3.9%`, `55/1736 = 3.2%`, `63/1705 = 3.7%`, `47/1736 = 2.7%`, `15/1705 = 0.9%`, `18/1736 = 1.0%`) also uses `1705` and `1736`. Thus, a single row switched to the intention-to-treat denominator without disclosure inside columns explicitly footnoted to use the per-procedure denominator.

## Falsification Checks & Alternative Explanations

We checked all Table 2 footnotes (`*`, `†`, `‡`) for any note exempting `0-2 (non-disabling)` from footnote `†` (`Denominator for percentages.`); none exists. We also noted an accompanying p-value denominator pattern in Table 2: the printed `p = 0.06` for `Subtotal: any stroke` (`61` vs `41`) matches continuity-corrected chi-square under `1811` vs `1814` (`p = 0.0553`), whereas under `1705` vs `1736` it would be `p = 0.0453` (`< 0.05`), while `Death, MI, or any stroke` (`67` vs `55`, `p = 0.26`) matches `1705` vs `1736` (`p = 0.2647` vs `0.3066` under ITT). Finally, the pooled all-trials non-procedural stroke RR in the Abstract (`1.11, 95% CI 0.91-1.32; p=0.21`) has a derived geometric midpoint of `1.096`, which remains within the kernel's tolerance threshold (`0.03 * 1.11 = 0.033`).

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies strictly to the mixed-denominator percentages in the `0-2 (non-disabling)` row of Table 2. All underlying event counts (`48` vs `29`, `61` vs `41`, `15` vs `18`, `91` vs `79`), the per-protocol procedural columns (`Had CAS first` and `Had CEA first`), Table 1 baseline characteristics, and all primary long-term efficacy estimates remain unaffected.
