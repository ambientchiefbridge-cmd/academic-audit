# Audit Report: Preoperative intravenous iron to treat anaemia before major abdominal surgery (PREVENTT): a randomised, double-blind, controlled trial

- Work ID: `clin-pmc7581899`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31539-7`
- PMCID: `PMC7581899`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the PREVENTT double-blind, placebo-controlled, randomised trial published in *The Lancet* (2020), which enrolled 487 anaemic adult patients across 46 UK centres before major open elective abdominal surgery (243 allocated to placebo, 244 to intravenous ferric carboxymaltose). The canonical source anchor is the PMC JATS XML full text (`pmc_pmc7581899`), recorded with its SHA-256 hash in `source_snapshot.json`. The trial reports registration in ISRCTN (`ISRCTN67322816`), and no ClinicalTrials.gov record is linked.

The JATS file contains four tables covering baseline characteristics (Table 1), 30-day coprimary endpoints (Table 2), prespecified subgroup analyses (Table 3), and secondary and safety endpoints (Table 4). No values were taken from figure images.

## Audited Claims & Verbatim Quotes

Five claims across Tables 1, 2, and 4 were extracted and verified against the JATS XML using `desk.py quote`:

1. Table 4 (`tbl4`) 6-month hospital readmission for complications: `"Discharge to 6 months Any readmission 73/223 (32%) 58/227 (26%) 0·78 (0·58 to 1·04) ‡"`.
2. Table 1 (`tbl1`) baseline sex distribution: `"Placebo (n=243) Intravenous iron (n=244) Demographics Age (years) 65 (50-72) 66 (57-72) Men 101 (42%) 119 (49%) Women 142 (58%) 125 (51%)"`.
3. Table 2 (`tbl2`) coprimary composite of blood transfusion or death within 30 days: `"Blood transfusion or death Combined 67/237 (28%) 69/237 (29%) 1·03 (0·78-1·37, p=0·84)"`.
4. Table 2 (`tbl2`) coprimary composite risk ratio (`1·03, 95% CI 0·78-1·37, p=0·84`) from the same row.
5. Table 2 (`tbl2`) coprimary blood transfusion episode rate ratio: `"Mean 0·47 (0·9) 0·44 (0·9) 0·98 (0·68-1·43, p=0·93)"`.

## Deterministic Forensic Verification

1. `chk-t4-readmission-6mo-pct` (`contingency`): In Table 4 under `Discharge to 6 months`, `Any readmission` prints `73/223 (32%)` for placebo and `58/227 (26%)` for intravenous iron. Dividing `73` by `223` yields `32.7354%`, which rounds to `33%` at zero decimal places rather than the printed `32%` (a `0.74`-percentage-point discrepancy). The comparator cell `58/227` yields `25.551%`, which rounds to `26%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-sex-by-arm` (`contingency`): Sex counts sum to `101 + 142 = 243` (placebo) and `119 + 125 = 244` (intravenous iron), total `487`, and all four percentages (`41.56% -> 42%`, `58.44% -> 58%`, `48.77% -> 49%`, `51.23% -> 51%`) match Table 1. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-coprimary-composite` (`contingency`): Primary analysis counts `67/237` (`28.27% -> 28%`) and `69/237` (`29.11% -> 29%`) match Table 2, and the derived unadjusted chi-square p value (`0.839`) matches the printed `0.84`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-coprimary-composite` (`table_ratio_and_subgroup`): The derived geometric midpoint of `0.78` and `1.37` is `1.0337` (matching `1.03`), and the derived Wald p value is `0.835` (printed `0.84`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-rr-coprimary-episodes` (`table_ratio_and_subgroup`): The derived geometric midpoint of `0.68` and `1.43` is `0.9861` (bound-rounding interval overlaps `0.98`), and the derived Wald p value is `0.916` (printed `0.93`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Testing both the printed risk ratio and the surrounding percentages in Tables 1 through 4 isolates `73/223 (32%)` as an isolated percentage rounding or transcription error rather than a denominator change or truncation convention. First, computing the unadjusted risk ratio from the printed fractions gives `(58/227) / (73/223) = 0.25551 / 0.32735 = 0.7805`, which matches the printed risk ratio of `0.78` in Table 4 and confirms that `73` and `223` are the actual event and cohort counts. Second, a scan of all 65 `n/N (%)` cells across Tables 2, 3, and 4 shows that 64 of 65 percentages round to the nearest integer, including `73/224 = 32.589%` printed as `33%` earlier in Table 4 and `58/227 = 25.551%` printed as `26%` in the adjacent column. Only `73/223 (32%)` deviates from standard half-up integer rounding.

## Falsification Checks & Alternative Explanations

We inspected all Table 4 footnotes (`*`, `†`, `‡`, `§`) and found no note indicating an adjusted denominator or modified percentage rule for the 6-month readmission row. Floor truncation was ruled out because `73/224` (`32.59%`), `58/227` (`25.55%`), and `24/227` (`10.57%` printed as `11%`) in Table 4 all round upward. Notably, `73/223` (`32.74%`) is larger than `73/224` (`32.59%`), yet `73/224` prints `33%` while `73/223` prints `32%`.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict is confined to the single percentage discrepancy (`32%` vs `33%`) in the Table 4 placebo 6-month readmission cell (`73/223`). Both coprimary endpoints in Table 2, all baseline and subgroup distributions in Tables 1 and 3, the 8-week readmission secondary finding, and the 6-month readmission risk ratio (`0.78`) remain unaffected.
