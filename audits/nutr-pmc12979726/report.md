# Audit Report: Reductions in recurrence in women with early breast cancer entering clinical trials between 1990 and 2009: a pooled analysis of 155 746 women in 151 trials

- Work ID: `nutr-pmc12979726`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01745-8`
- PMCID: `PMC12979726`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2024 Early Breast Cancer Trialists' Collaborative Group (EBCTCG) pooled analysis of 155,746 women across 151 randomized trials of early-stage breast cancer (`10.1016/s0140-6736(24)01745-8`, `PMC12979726`). The canonical anchor is the archived PubMed Central JATS XML (`pmc_pmc12979726`), recorded with its SHA-256 hash in `source_snapshot.json`. Because this is a secondary pooled analysis of 151 historical trials, no single trial registration record applies.

Table 1 stratifies 114,811 women with oestrogen receptor-positive (ER-positive) disease and 40,935 women with oestrogen receptor-negative (ER-negative) disease across three enrolment periods (1990–99, 2000–04, and 2005–09). Table 2 reports unadjusted and adjusted Cox regression deviance statistics for enrolment period, and Results reports annual and period-level hazard rate ratios (RRs) for distant recurrence.

## Audited Claims & Verbatim Quotes

Seven claims were anchored to exact verbatim passages in `PMC12979726_fullText.xml`:

1. Table 1 ER-positive 1990–99 nodal counts (`tbl1`): `N=29 080`, Zero positive nodes `10 673 (36·7%)`, One to three `12 285 (42·3%)`, and Four to nine `61 222 (21·1%)`.
2. Table 1 ER-negative 1990–99 column N and age distribution (`tbl1`, `cesec70`): header `1990-99 (N=15 295)`, age counts `1113 (7·0%)`, `4044 (25·4%)`, `5210 (32·7%)`, `3903 (24·5%)`, `1655 (10·4%)`, and Results prose `15 295 (37·4%; table 1 ) of those with oestrogen receptor-negative disease were diagnosed before 2000`.
3. Table 1 ER-negative 2000–04 nodal percentage (`tbl1`): `N=16 180` and One to three positive nodes `6570 (0·6%)`.
4. Table 1 ER-positive age distribution (`tbl1`): 15 age-by-period counts summing to `29 080`, `45 495`, and `40 236` (`114 811` overall).
5. Primary Cox RRs (`cesec70`): `0·939 (95% CI 0·936- 0·942)`, `0·963 (0·960-0·967)`, and `0·60 (95% CI 0·58-0·62)`.

## Deterministic Forensic Verification

Three checks confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` in Table 1, while four control checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-er-pos-nodes-1990-99` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In ER-positive 1990–99 (`N=29 080`), the three nodal counts sum to `10 673 + 12 285 + 61 222 = 84 180`, exceeding `29 080` by `55 100`. The ratio `61 222 / 29 080 = 210.53%` contradicts the printed `21·1%`, and `61 222 + 8702 + 3840 = 73 764` contradicts the printed Overall cell `18 664`.
2. `chk-t1-er-neg-1990-99-n-mismatch` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In ER-negative 1990–99, all age counts (`1113 + 4044 + 5210 + 3903 + 1655`) sum to `15 925`, not the printed header `N=15 295` (a 630-patient gap). Every printed percentage in that column reproduces with denominator `15 925` (`1113/15 925 = 6.99% -> 7.0%`) but fails with `15 295` (`1113/15 295 = 7.28% -> 7.3%`). Moreover, `15 295 + 16 180 + 8830 = 40 305` fails to sum to `40 935`, whereas `15 925 + 16 180 + 8830 = 40 935`. The Results prose carries forward `15 295 / 40 935 = 37.4%` instead of `15 925 / 40 935 = 38.9%`.
3. `chk-t1-er-neg-nodes-2000-04-pct` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In ER-negative 2000–04 (`N=16 180`), `6025 + 6570 + 3585 = 16 180`, yet `6570 / 16 180 = 40.61%` is printed as `0·6%`.
4. `chk-t1-er-pos-age-clean`, `chk-rr-cox-er-pos-annual`, `chk-rr-cox-er-neg-annual`, and `chk-rr-cox-er-pos-adjusted` (`REPRODUCED_CLEAN`): All ER-positive age counts sum to `114 811` and all primary Cox RRs match their log-scale CI midpoints (`0.9390`, `0.9635`, `0.5997`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each Table 1 discrepancy resolves to a single-token typographical error in the archived XML: replacing `61 222` with `6122` restores the ER-positive 1990–99 sum (`10 673 + 12 285 + 6122 = 29 080`), percentage (`6122/29 080 = 21.05% -> 21.1%`), and overall row (`6122 + 8702 + 3840 = 18 664`); replacing `15 295` with `15 925` restores every row sum and percentage in ER-negative 1990–99 plus the `40 935` total (`15 925 + 16 180 + 8830 = 40 935`); and restoring the omitted `4` in `0·6%` gives `40·6%` (`6570 / 16 180 = 40.61%`), bringing the block's percentages to `37.2% + 40.6% + 22.2% = 100.0%`. All Table 2 deviance percentage reductions were also recomputed and match `(unadjusted - adjusted) / unadjusted` across all 27 cells (for example, `(940.65 - 182.98)/940.65 = 80.55% -> 80.5%`, and `(433.05 - 44.17)/433.05 = 89.80% -> 89.8%`).

## Falsification Checks & Alternative Explanations

Footnote exclusions were checked: Table 1 carries `* Excluding unknown` for odds ratios only, whereas every patient-count block sums exhaustively to the column denominator. A Crossref metadata check in precheck also detected a subsequent Lancet erratum (`10.1016/S0140-6736(25)01045-1`, published May 24, 2025, PMID `40412860`), confirming that the publisher issued a post-publication correction notice, though the archived PMC JATS XML (`PMC12979726`) still displays the original uncorrected numbers. One additional minor divergence was observed in Table 1 (`Trastuzumab scheduled in HER2-positive disease`) where `Yes + No` sums (`13 187` ER-positive and `9001` ER-negative) slightly exceed the `HER2 positive` row counts (`13 018` and `8945`), which was not counted as a separate finding because trial-level trastuzumab eligibility denominators are not itemized in the XML.

## Limitations & Scope of Verdict

These findings demonstrate localized Table 1 presentation and transcription errors in the archived PMC XML (`PMC12979726`) and do not alter the individual-patient Cox regressions, Table 2 deviance decompositions, or the paper's conclusions regarding declining distant recurrence between 1990 and 2009. Individual-patient EBCTCG trial datasets and appendix tables (pp 11–46) were not audited.
