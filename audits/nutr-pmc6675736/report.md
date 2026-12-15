# Audit Report: Mapping the global endemicity and clinical burden of Plasmodium vivax, 2000-17: a spatial and temporal modelling study

- Work ID: `nutr-pmc6675736`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31096-7`
- PMCID: `PMC6675736`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the global spatial and temporal burden analysis of *Plasmodium vivax* clinical malaria published in *The Lancet* (2019; DOI `10.1016/s0140-6736(19)31096-7`, PMCID `PMC6675736`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6675736`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because the work is a geospatial and surveillance modelling study rather than a clinical trial.

Table 1 (`tbl1`) reports estimated *P vivax* clinical case counts in millions across all six WHO regions (`AFRO`, `EMRO`, `EURO`, `PAHO`, `SEARO`, `WPRO`) and the global `Total` for `2000`, `2005`, and `2017`, along with absolute and percentage changes (`2000-17` and `2005-17`). Table 2 (`tbl2`) compares *P vivax* and *P falciparum* regional totals outside Africa.

## Audited Claims & Verbatim Quotes

Three deterministic checks evaluate regional-to-global conservation in Table 1 for `2005` and `2000`, plus endemic country elimination percentages in Results (`cesec100`):

1. Table 1 WHO regional and global clinical case burden (`tbl1`): `"Table 1 Estimated case numbers in 2000, 2005, and 2017 for Plasmodium vivax in millions Clinical burden 2000 Clinical burden 2005 Clinical burden 2017 Change from 2000 to 2017 Percentage change from 2000 to 2017 Change from 2005 to 2017 Percentage change from 2005 to 2017 Regional Office for Africa 3·31 (1·86 to 5·40) 2·65 (1·92 to 3·52) 0·67 (0·44 to 1·08) -2·64 (-1·42 to -4·32) -79·62 (-76·20 to -80·06) -1·98 (-1·48 to -2·44) -74·54% (-76·87 to -69·45) Eastern Mediterranean Regional Office 3·30 (3·00 to 3·64) 3·77 (3·41 to 4·24) 4·95 (4·60 to 5·32) 1·65 (1·61 to 1·68) 49·97 (53·85 to 46·01) 1·18 (1·18 to 1·08) 31·17%(34·65 to 25·38) Regional Office for Europe 0·09 (0·07 to 0·12) 0·02 (0·02 to 0·02) 0·00 (0 to 0) -0·09 (-0·07 to -0·12) -100 (-100 to -100) -0·21 (-0·21 to -0·21) -100·00% (-100 to -100) Pan American Health Organization 1·83 (1·33 to 2·70) 1·09 (0·08 to 1·54) 0·79 (0·70 to 0·89) -1·04 (-0·63 to -1·81) -56·82 (-47·64 to -67·00) -0·31 (-0·14 to -0·64) -27·99% (-16·64 to -42·02) Regional Office for South-East Asia 14·78 (13·99 to 15·61) 17·63 (16·91 to 18·32) 7·31 (6·90 to 7·75) -7·46 (-7·08 to -7·86) -50·50 (-50·64 to -50·33) -10·32 (-10·00 to -10·57) -58·52% (-59·17 to -57·68) Regional Office for the Western Pacific 1·18 (0·94 to 1·51) 1·06 (0·84 to 1·40) 0·57 (0·49 to 0·67) -0·60 (-0·45 to -0·83) -51·27 (-48·45 to -55·43) -0·49 (-0·35 to -0·73) -46·02% (-41·86 to -52·02) Total 24·49 (22·51 to 27·00) 26·43 (25·23 to 27·88) 14·30 (13·65 to 14·97) -10·19 (-8·86 to -12·04) -41·61 (-39·35 to -44·58) -12·13 (-11·58 to -12·91) -45·90% (-45·88 to -46·32) Data are the estimated case numbers in 2000, 2005, and 2017 reported by WHO region along with the total and percentage change over that time (95% uncertainty interval)."`
2. Results endemic-country elimination share (`cesec100`): `"The global population living within the limits of P vivax transmission was 3·3 billion in 2017. This increase from 2·9 billion in 2000—despite 16 (15%) of 104 of the endemic countries eliminating transmission by 2017—was attributed to population growth"`
3. Methods global partition description (`cesec30`): `"Separate models were developed for P vivax clinical incidence and infection prevalence (parasite rate) within and outside Africa, reflecting the nature and quality of available data."`

## Deterministic Forensic Verification

1. `chk-t1-2005-region-conservation-gap` (`supplement_conservation`): In units of `10 000` cases (`0.01` million), the six `2005` WHO regional estimates (`265 + 377 + 2 + 109 + 1763 + 106`) sum to `2622` (`26.22` million), whereas the printed `2005` global Total is `2643` (`26.43` million). The unexplained gap of `21` units (`0.21` million, or `210 000` cases) is six times the maximum possible two-decimal rounding discrepancy across seven cells (`7 x 0.005 = 0.035` million). Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
2. `chk-t1-2000-region-conservation` (`supplement_conservation`): Using identical scaling in Table 1 for `2000`, the six regional estimates (`331 + 330 + 9 + 183 + 1478 + 118`) sum to `2449` (`24.49` million), matching the printed `2000` Total (`24.49` million) with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.
3. `chk-endemic-countries-eliminated-pct` (`contingency`): In `cesec100`, `16` countries eliminating transmission out of `104` endemic countries yields `15.38%`, which rounds cleanly to the printed `15%`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under an exact global partition across the six mutually exclusive WHO regions, regional sums for `2000`, `2005`, and `2017` should each equal the printed global total within two-decimal rounding (`<= 0.035` million). While `2000` (`24.49` vs `24.49`) and `2017` (`0.67 + 4.95 + 0.00 + 0.79 + 7.31 + 0.57 = 14.29` vs `14.30`, `0.01` million rounding) satisfy conservation, `2005` deviates by `+0.21` million in the printed Total (`26.43` vs `26.22`).

Additional internal cells in Table 1 exhibit arithmetic anomalies adjacent to `0.21` and `2005`. On the `Regional Office for Europe` row, `2005` burden is `0.02` million and `2017` burden is `0.00` million, yet `Change from 2005 to 2017` prints `-0.21 (-0.21 to -0.21)` million instead of `-0.02` (a `0.19` million discrepancy close to the `0.21` million regional-sum gap, suggesting `0.21` million in Europe for `2005` would reconcile both the regional sum `26.22 - 0.02 + 0.21 = 26.41` within rounding and the Europe `-0.21` change, though unconfirmed from outside tables). Separately, `Pan American Health Organization` prints `2005` as `1.09 (0.08 to 1.54)`, where the lower bound `0.08` leaves the `2005-17` change (`-0.31 [-0.14 to -0.64]`) narrower at the lower bound than `0.70 - 0.08`.

## Falsification Checks & Alternative Explanations

We checked Table 1's caption and footnotes (`"Data are the estimated case numbers in 2000, 2005, and 2017 reported by WHO region along with the total and percentage change over that time (95% uncertainty interval)."`) and the Methods (`cesec30`) for non-WHO territories, excluded endemic areas, or post-hoc global rescaling. None is stated; the six WHO regions exhaust global *P vivax* transmission (`2000` sums to `24.49` identically and `2017` sums within `0.01`).

## Limitations & Scope of Verdict

This audit checks internal consistency within the JATS XML full text only and does not re-run the external Bayesian geospatial R pipeline or inspect the supplementary appendix. Because `2000` (`24.49M`) and `2017` (`14.30M`) totals reconcile and `26.43M` vs `26.22M` (`0.8%`) preserves the `2005` peak and `2005-17` (`-45.9%`) and `2000-17` (`-41.6%`) declines, the finding does not alter the paper's headline conclusions.
