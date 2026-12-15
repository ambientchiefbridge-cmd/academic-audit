# Audit Report: Clinical and biomarker changes of Alzheimer's disease in adults with Down syndrome: a cross-sectional study

- Work ID: `nutr-pmc7322523`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30689-9`
- PMCID: `PMC7322523`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2020 cross-sectional multimodal biomarker study of Alzheimer's disease in adults with Down syndrome by Fortea and colleagues published in The Lancet (DOI `10.1016/s0140-6736(20)30689-9`, PMCID `PMC7322523`, 390 citations in catalog metadata). The canonical anchor is the full-text JATS XML (`pmc_pmc7322523`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures reported in this audit are printed in the XML unless marked as derived. The study enrolled 388 adults with Down syndrome (347 in Barcelona and 41 in Cambridge) and 242 euploid controls (total 630 participants). The XML contains one summary table (`tbl1`) and four figures. No figure images were read; all checks rely on printed prose and XML table cells.

## Audited Claims & Verbatim Quotes

Three demographic and diagnostic contingency claims were audited against the canonical XML:

1. Table 1 sex distribution across four groups (`tbl1`): `"Men 144 (56%) 26 (54%) 44 (53%) 80 (33%) NA Women 113 (44%) 22 (46%) 39 (47%) 162 (67%)"` across Asymptomatic (`n=257`), Prodromal Alzheimer's disease (`n=48`), Alzheimer's disease dementia (`n=83`), and Controls (`n=242`), with printed `p<0·0001`.
2. Results diagnostic stage partition (`cesec70`): `"We observed no clinical evidence of dementia in 257 (66%) of the 388 participants with Down syndrome. Of the remaining, 48 (12%) had prodromal Alzheimer's disease and 83 (21%) had Alzheimer's disease dementia."`
3. Results overall female proportions (`cesec70`): `"174 (45%) of 388 participants with Down syndrome and 162 (67%) of 242 controls were women"`.

## Deterministic Forensic Verification

Three deterministic `contingency` checks were executed using the repository's forensic kernel:

1. `chk-t1-sex-by-group` (`contingency`): Verified the 4x2 table `[[144, 113], [26, 22], [44, 39], [80, 162]]`. Row sums match `257`, `48`, `83`, and `242` (grand total `630`), all eight integer percentages (`56%`, `44%`, `54%`, `46%`, `53%`, `47%`, `33%`, `67%`) match exact nearest-integer rounding, and uncorrected chi-squared `p` (`< 1e-6`) matches printed `<0.0001`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-ds-stage-partition` (`contingency`): Verified `[[257, 48, 83]]` against `388` participants with Down syndrome. The three counts sum exactly to `388`, and exact shares (`66.24%`, `12.37%`, `21.39%`) reproduce printed `66%`, `12%`, and `21%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-ds-women-proportion` (`contingency`): Verified `[[214, 174], [80, 162]]` against `388` Down syndrome participants and `242` controls. Down syndrome women sum across Table 1 diagnostic groups (`113 + 22 + 39 = 174`), and `174/388 = 44.85%` (`45%`) alongside `162/242 = 66.94%` (`67%`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram maps the three clean demographic and stage checks alongside two discrepancies observed in Table 1 that were excluded from parametric kernel failures.

First, in Table 1 row `CSF Aβ1–42/1–40 (n=265)`, the column `Prodromal Alzheimer's disease (n=48)` prints `0·042 (0·046 to 0·050)` under a table footnote reading `Data are n (%) or median (IQR)`. By definition of the median and interquartile range (`Q1` to `Q3`), `Q1 <= median <= Q3` must hold; here the printed median (`0.042`) sits `0.004` units below the printed 25th percentile (`0.046`). By contrast, the Asymptomatic (`0.078 [0.062 to 0.093]`), Alzheimer's disease dementia (`0.046 [0.042 to 0.055]`), and Control (`0.106 [0.101 to 0.111]`) cells obey quantile ordering. Because the repository's `regression_consistency` kernel models parametric regression/SEM coefficients rather than non-parametric sample quartiles, this quantile-ordering impossibility is recorded as an observed reporting anomaly rather than forced through a parametric regression check.

Second, in Table 1 `Level of intellectual disability`, footnote text specifies that percentages are calculated over patients with available data in each group. Available totals are `62 + 114 + 52 = 228` (Asymptomatic), `6 + 19 + 17 = 42` (Prodromal), and `4 + 42 + 29 = 75` (Alzheimer's disease dementia), summing to `345` (`72 + 175 + 98`), matching the Results counts. Exact ratios give `52/228 = 22.81%` (printed `22%`) and `29/75 = 38.67%` (printed `38%`), consistent with floor truncation rather than nearest-integer rounding (`23%` and `39%`), leaving both row percentage sums at `99%`.

## Falsification Checks & Alternative Explanations

For the `Level of intellectual disability` rows, no alternative integer denominator `D` simultaneously rounds `(62, 114, 52)` to `(27%, 50%, 22%)` (since `52/D < 22.5%` requires `D >= 232`, where `114/232 = 49.1% != 50%`) or `(4, 42, 29)` to `(5%, 56%, 38%)`. Consistent with prior clean-audit conventions for integer truncation within one percentage point, those two cells are documented as truncation discrepancies rather than counted as findings. For `CSF Aβ1–42/1–40`, a typographical error or transposition between the median (`0.042`) and lower quartile (`0.046`, or between prodromal `0.042` and dementia `0.046`) is the simplest explanation.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the three audited demographic and diagnostic contingency checks. It does not cover the LOESS trajectory models, biomarker divergence ages, or raw participant-level CSF, plasma, PET, and MRI data, and leaves the Table 1 `CSF Aβ1–42/1–40` median-below-Q1 anomaly (`0.042 [0.046 to 0.050]`) and truncated intellectual-disability percentages (`22%`, `38%`) explicitly flagged as uncounted table discrepancies.
