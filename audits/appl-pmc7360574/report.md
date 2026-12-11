# Audit Report: appl-pmc7360574

## Target Work & Canonical Source Anchors

This report audits Francis et al., "HIV-1 replication complexes accumulate in nuclear speckles and integrate into speckle-associated genomic domains," published in Nature Communications 11, 3505 on 14 July 2020 (DOI 10.1038/s41467-020-17256-8, PMCID PMC7360574, PMID 32665593, OpenAlex W3042510281). Canonical sources verified by SHA-256 checksum comprise the NCBI PMC JATS XML full text (`bae30635280788cc35038c4ef671a245c358f596a02942728eab1bdc49a78bc5`), the Europe PMC JATS XML of the 26 November 2020 Publisher Correction PMC7692523 (`0a4735f3104e8cbed3cc81c354b18a945a5dabb1ffb72b629258e66b4b7d92ee`, DOI 10.1038/s41467-020-20152-w), the OpenAlex canonical metadata snapshot (`5831dd27f191c0aa526e7b9ef9d95bf097b6c3c344af9dfe0657065ef7a42232`), and the CSV extraction (`59f7afb710f14f900159dece760950e684bebc43fbac10f04322a5f9aec9778c`) of worksheet Fig. 8j-l from the CC-BY-4.0 Source Data workbook `41467_2020_17256_MOESM12_ESM.xlsx` (`c1a694892309f2fe4ddb44df16a06121c74e5a8454b9c2ded79d53f45efdc9d7`). Review turnaround spanned 185 days from receipt on 17 December 2019 to acceptance on 19 June 2020. All eleven `<contrib>` entries in the JATS XML carry `contrib-type="author"`, so no handling editor is listed (`editors: []`). Cross-audit linkage flags prior Nature Communications findings `clin-pmc10984970` (contingency margin error) and `prec-pmc9156717` (unadjusted Fisher's LSD subset dependence); checks here confirm a distinct arithmetic and sample-size discrepancy in Source Data alongside several secondary spreadsheet anomalies.

## Audited Claims & Verbatim Quotes

In the published Figure 8 legend (`//fig[@id='Fig8']/caption`), the authors state that panels j through l quantify nuclear IN, nuclear EdU, and transcribed vRNA spots per nucleus:

> Quantification of the number of nuclear IN ( j ), nuclear EdU ( k ), and vRNA puncta ( l ) is shown. Scale bar in ( i ) is 5 μm. Error bars in ( j – l ) are mean values ± SEM for >90 nuclei from three donors.

In the official Source Data workbook (`41467_2020_17256_MOESM12_ESM.xlsx`, worksheet `Fig. 8j-l`), Column K is titled `# nuclei from 3 expts` and records counts of `75` (DMSO), `63` (PF74), `85` (Nevi), and `79` (RAL), paired with 15-to-17-digit unrounded means for PF74 (`0.33333333333332998`, `0.16666666666666666`, `10.08`), Nevi (`3.8461538461538463`, `0.092307692307692`, `9`), and RAL (`4.0256410256410255`, `5.615384615384615`, `15.743589743589743`). Every listed group count in Column K falls below the published claim of more than 90 nuclei per group.

Control claims audited for clean reproduction include the Figure 8g-h recurrent integration gene (RIG) comparison (`43 of 46` CPSF6-positive RIGs harboring a SPAD, mean distance `3.1 kb`, versus `0 of 30` CPSF6-negative RIGs, mean distance `19.9 Mb`), Figure 1d and 1f Mann-Whitney rank-sum comparisons (`p < 0.001`), and the Competing Interests statement declaring no competing interests alongside five NIH NIAID grants. The earlier Publisher Correction (`PMC7692523`) already resolved mislabeled 2.5 uM versus 25 uM PF74 labels in Figure 7a-e and was excluded from finding classification.

![Forensic verification diagram of Fig. 8j-l nucleus counts and clean controls](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Six deterministic GRIM checks (`verify_grim` at 8 decimal places with `items_per_score = 1` and `scale_min = 0`) confirm `ARITHMETIC_IMPOSSIBILITY` in worksheet `Fig. 8j-l` at the workbook's own stated nucleus counts. For PF74 (`n = 63`), the full-precision EdU mean `0.16666666666666666` equals `1/6`, requiring `10.50` total puncta (`10/63 = 0.15873016`, `11/63 = 0.17460317`, `min_abs_delta = 0.007937`). For Nevi (`n = 85 = 5 * 17`), both INsfGFP (`3.8461538461538463`) and EdU (`0.092307692307692`) fail GRIM (`326.9231` and `7.8462` implied puncta; deltas `0.000905` and `0.00181`). For RAL (`n = 79`), all three channels (`4.0256410256410255`, `5.615384615384615`, `15.743589743589743`) fail GRIM (`318.0256`, `443.6154`, and `1243.7436` implied puncta; deltas `0.000325`, `0.004869`, and `0.003246`).

| Group | Col K N | Caption N | Marker | Source Mean | Stated N * Mean | Exact Integer Fraction |
| --- | --- | --- | --- | --- | --- | --- |
| PF74 | 63 | >90 | EdU | 0.16666667 | 10.50 | 10 / 60 (1 / 6) |
| Nevi | 85 | >90 | INsfGFP | 3.84615385 | 326.92 | 250 / 65 |
| Nevi | 85 | >90 | EdU | 0.09230769 | 7.85 | 6 / 65 |
| RAL | 79 | >90 | INsfGFP | 4.02564103 | 318.03 | 314 / 78 |
| RAL | 79 | >90 | EdU | 5.61538462 | 443.62 | 438 / 78 |
| RAL | 79 | >90 | vRNA | 15.74358974 | 1243.74 | 1228 / 78 |

Sandboxed re-execution (`repro.py`) reproduces all Figure 8g-h RIG metrics (`43/46` CPSF6-positive RIGs at `0 bp`, mean `3109.83 bp` = `3.1 kb`, SE mean `2724561.07 bp` = `2.7 Mb`; `0/30` CPSF6-negative RIGs at `0 bp`, mean `19938139.50 bp` = `19.9 Mb`, SE mean `8006585.27 bp` = `8.0 Mb`; Mann-Whitney `p = 5.64e-16`), Figure 1d and 1f Mann-Whitney tests (`U = 2437.0`, `p = 1.12e-22` for CA; `U = 1331.5`, `p = 9.48e-09` for EdU), and Figure 7b and 7d p-values (`0.0228` and `1.59e-26`). The COI audit (`verify_undisclosed_coi`) confirms `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

Rational reconstruction reveals the exact underlying sample sizes used when generating the `Fig. 8j-l` summary table. All three RAL means match integer sums divided by `N = 78` (`314/78`, `438/78`, `1228/78`) to machine zero (`< 1e-15`), one nucleus fewer than Column K `79`. All three Nevi means match `N = 65` (`250/65`, `6/65`, `585/65 = 9`), 20 nuclei fewer than Column K `85`. Both PF74 means (`1/3`, `1/6`) point to a multiple of `6` such as `N = 60` (`20/60`, `10/60`) rather than `63`. Most strikingly, while DMSO means (`3.28`, `5.69`) were entered at two-decimal rounding, its unrounded SEMs (`0.26652775910018778` and `0.37145501833352751`) recover exact integer counts (`sum = 105, sum_x2 = 415` giving `105/32 = 3.28125`, and `sum = 182, sum_x2 = 1172` giving `182/32 = 5.6875`) at `N = 32` to `5.55e-17` precision, 43 nuclei fewer than Column K `75`.

Additional Source Data discrepancies recur across three other sheets of `MOESM12_ESM.xlsx`:
1. In `Fig. 6b-d`, four `STDev` values in `Fig. 6c` Expt-2 (`33.065` and `32.54` at 30 min; `23.65` and `29.54` at 2 h) repeat identically in Expt-3 despite completely different experiment means (`123.3` vs `75.32`, `163.5` vs `69.15`, `134.56` vs `74.43`, `156.32` vs `76.22`) and distinct cell counts (`59` vs `25`, `37` vs `22`), while Nevi `# cells` (`59` and `61`) also repeats across Expt-2 and Expt-3.
2. In `Fig. 8a-h`, all 46,914 numeric integration distances under `Donor A` (`VSV-G WT` 1,229; `VSV-G A77V` 1,096; `Bal WT` 20,340; `Bal A77V` 24,249) are element-for-element identical to `Donor B` (`cols L-O`), even though the published Figure 8b legend describes MDMs without separate Donor A and Donor B panels.
3. Sample counts in Source Data also differ from captions in `Fig. 3b` (`159` HEK293T puncta vs `>200` claimed; `123` CD4+ T-cell puncta vs `124` claimed), `Fig. 3c-e` (`46` total TZM-bl nuclei pooled vs `N > 50` claimed), `Fig. 4c` (`73` spots at `6 h + PF74` vs `80` claimed), and `Fig. 6b-c` (`22` to `28` cells in Expt-3 vs `30 to 40 cells` claimed). Meanwhile, `Fig. 5h` MDMs (`* p = 0.0365`) and `Fig. 7e` 25 uM PF74 vs Nevi (`p = 0.0138`) reflect paired donor t-tests (`0.03652` and `0.01378`), whereas unpaired Student's t-tests yield `p = 0.05758` (`> 0.05`) and `p = 0.00344`, respectively, and the Results text for Figure 8g-h misprints `CPSF6(-)` where the `2.7 Mb` SE mean belongs to `CPSF6(+)`.

## Falsification Checks & Alternative Explanations

We tested two alternative hypotheses for Figure 8j-l. First, under unweighted 3-donor mean averaging `(m1 + m2 + m3)/3`, donor counts summing to 63, 85, or 79 could algebraically produce fractions dividing by 13 or 6. However, DMSO SEMs match single-sample nucleus pooling at `N = 32` to `5.55e-17` precision for two independent markers simultaneously, which cannot occur under 3-donor mean averaging, and RAL (all three markers dividing by 78) and Nevi (both full-precision markers dividing by 65) point to single pooled denominators slightly below Column K counts. Second, excluding specific outlier nuclei (`85 -> 65`, `79 -> 78`, `75 -> 32`) after tallying Column K could generate those fractions, yet no exclusion of nuclei in `Fig. 8j-l` is disclosed anywhere in the Methods, Figure 8 legend, or Reporting Summary (`MOESM3_ESM.pdf`), and neither raw counts nor Source Data match the published `>90 nuclei` threshold.

## Limitations & Scope of Verdict

These findings do not invalidate the paper's core imaging observation of nuclear speckle localization or the verified CPSF6-dependent genomic RIG targeting in Figure 8g-h (`p = 5.64e-16`), which reproduced exactly from the integration distance dataset. Springer Nature raster image endpoints (`media.springernature.com`) and the full Europe PMC article PDF (`403 Forbidden`) were access-restricted without anti-bot bypass, so visual inspection of Figure 8b and Figure 8j-l bar heights was not performed. All confirmed findings rest solely on verified JATS XML text, open Springer static Source Data (`MOESM12_ESM.xlsx`), and open supplementary PDFs (`MOESM1_ESM.pdf`, `MOESM2_ESM.pdf`, `MOESM3_ESM.pdf`).

## License & AI-Assistance Disclosure

Audit structured records, text reports, and `diagrams/mechanism.svg` are released under CC0-1.0. Re-execution scripts (`repro.py`) and accompanying verification utilities are released under Apache-2.0. Underlying paper quotes and extracted Source Data remain governed by the original Nature Communications CC-BY-4.0 license (DOI 10.1038/s41467-020-17256-8). This audit was conducted on 11 December 2026 (America/Chicago) with automated forensic tooling and AI-assisted synthesis under human-specified verification gates.
