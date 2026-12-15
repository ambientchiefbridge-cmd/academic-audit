# Audit Report: Measuring the availability of human resources for health and its relationship to universal health coverage for 204 countries and territories from 1990 to 2019: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc9168805`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00532-3`
- PMCID: `PMC9168805`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the GBD 2019 Human Resources for Health Collaborators study in *The Lancet* (DOI `10.1016/s0140-6736(22)00532-3`, PMCID `PMC9168805`), estimating employed health-worker densities across 16 cadres for 204 countries and territories from 1990 to 2019 and estimating minimum cadre thresholds for universal health coverage (UHC) effective coverage targets of 80 and 90 out of 100. The canonical source anchor is the full-text JATS XML (`pmc_pmc9168805`, SHA-256 `cd2989f7a8bec518b18d11e48828ebb633eacd06e2d0b43c22436b1555f8a175`), recorded in `source_snapshot.json`.

The JATS XML contains three tables (Tables 1 to 3) and three figures. Table 1 lists 1990 and 2019 densities and annualised rates of change with 95% uncertainty intervals (UIs) across seven GBD super-regions (`29`, `36`, `33`, `21`, `5`, `34`, and `46` countries and territories, summing to `204`). Table 2 reports stochastic frontier meta-regression minimum thresholds at UHC 80 and UHC 90. Table 3 reports country-level workforce shortages by GBD super-region for the four SDG 3.c.1 cadres at UHC 80.

## Audited Claims & Verbatim Quotes

Four cadre blocks in Table 3 (`tbl3`) were audited verbatim against the Table 1 super-region country denominators (`29`, `36`, `33`, `21`, `5`, `34`, `46`; total `204`):

1. Physicians (threshold `20·7 per 10 000`): Global `132` (`64·7%`, `6 410 000`), composed of `9` (`31·0%`), `3` (`8·3%`), `22` (`66·7%`), `15` (`71·4%`), `5` (`100·0%`), `32` (`94·1%`), and `46` (`100·0%`) across the seven super-regions.
2. Nurses and midwives (threshold `70·6 per 10 000`): Global `154` (`75·5%`, `30 600 000`), composed of `17` (`58·6%`), `7` (`19·4%`), `31` (`93·9%`), `18` (`85·7%`), `5` (`100·0%`), `30` (`88·2%`), and `46` (`100·0%`).
3. Dentistry personnel (threshold `8·2 per 10 000`): Global `131` (`64·2%`, `3 280 000`), composed of `12` (`41·4%`), `1` (`2·8%`), `23` (`69·7%`), `17` (`81·0%`), `5` (`100·0%`), `27` (`79·4%`), and `46` (`100·0%`).
4. Pharmaceutical personnel (threshold `9·4 per [10 000]`): Global `135` (`66·2%`, `2 890 000`), composed of `13` (`44·8%`), `4` (`11·1%`), `28` (`84·8%`), `13` (`61·9%`), `5` (`100·0%`), `27` (`79·4%`), and `45` (`97·8%`).

## Deterministic Forensic Verification

1. `chk-t3-physicians-shortage` (`contingency`): Super-region shortage counts sum to `132` of `204` countries (`64.7%`), and all seven super-region proportions reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-nurses-shortage` (`contingency`): Super-region shortage counts sum to `154` of `204` countries (`75.5%`), and all seven super-region proportions reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-dentistry-shortage` (`contingency`): Super-region shortage counts sum to `131` of `204` countries (`64.2%`), and all seven super-region proportions reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-pharma-shortage` (`contingency`): Super-region shortage counts sum to `135` of `204` countries (`66.2%`), and all seven super-region proportions reproduce at one decimal place. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all four cadres in Table 3, the super-region shortage worker counts sum to `6 414 000` (printed global `6 410 000`), `30 610 000` (printed `30 600 000`), `3 283 600` (printed `3 280 000`), and `2 895 100` (printed `2 890 000`), agreeing within three-significant-figure rounding. In the Discussion, the combined physician plus nurse and midwife minimum threshold (`20.7 + 70.6 = 91.3` per `10 000` population) also matches the sum of Table 2's UHC 80 thresholds.

## Falsification Checks & Alternative Explanations

We audited Table 1's 231 rows (global, seven super-regions, 21 regions, and 204 countries) for consistency between 1990 density, 2019 density, and annualised rate of change (ARC). Fourteen rows (chiefly aggregate "Other health workers" and super-region means, plus São Tomé and Príncipe where the 1990 lower UI reaches `0.0`) differ from `ln(mean_2019 / mean_1990) / 29` by more than `1.5` percentage points; because the Methods specify that densities and ARCs are summaries over 1000 spatiotemporal Gaussian process regression draws rather than ratios of posterior means, those 1000-draw UIs and ARCs are not arithmetic errors. Two minor typographical formatting items were observed in prose and headers and not counted as statistical errors: the Results text prints `856 0000 pharmaceutical personnel` for sub-Saharan Africa (an extra trailing zero compared with Table 3's `856 000`), and Table 3's pharmaceutical subheader omits `10 000` (`9·4 per population`).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict verifies the exact integer conservation and percentages across all 32 cells of Table 3. Underlying ILO and GHDx labour-force microdata, WHO NHWA crosswalk parameters, and 1000-draw ST-GPR or stochastic frontier meta-regression outputs reside outside the JATS XML and were not re-estimated.
