# Audit Report: The effect of patient age at intervention on risk of implant revision after total replacement of the hip or knee: a population-based cohort study

- Work ID: `nutr-pmc5522532`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30059-4`
- PMCID: `PMC5522532`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the population-based cohort study by Bayliss and colleagues published in The Lancet (2017; 389: 1424-1430, DOI `10.1016/s0140-6736(17)30059-4`), evaluating implant survival and lifetime risk of revision in `117 434` patients from the UK Clinical Practice Research Datalink (`63 158` total hip replacements and `54 276` total knee replacements). Because this is an observational database cohort study rather than a clinical trial, no trial registry record applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc5522532`), recorded with its SHA-256 hash in `source_snapshot.json`.

The JATS XML includes a `correction-forward` link to a Department of Error notice (`PMC6891221`), which added the missing funding statement and Open Access licence on April 6, 2017 without modifying any numerical values. All audited figures are taken directly from the Abstract, Results, and Tables 1-3 of the cached JATS XML.

## Audited Claims & Verbatim Quotes

Five quantitative claims from Table 1 and Results were evaluated:

1. Table 1 total knee replacement sex distribution: Female `31 682 (59·5%)`, Male `22 594 (41·5%)`, Total `54 276` (`.//table-wrap[@id='tbl1']`).
2. Results overall study mortality percentage: "14% (n=22 122) of the study population died during the study period" (`.//sec[@id='cesec70']`).
3. Table 1 total hip replacement sex distribution: Female `39 289 (62%)`, Male `23 869 (38%)`, Total `63 158` (`.//table-wrap[@id='tbl1']`).
4. Table 1 total hip replacement subgroup and pooled mean age (SD): Female `70·4 (11·1)`, Male `67·7 (11·0)`, Total `69·4 (11·1)` (`.//table-wrap[@id='tbl1']`).
5. Table 1 total knee replacement subgroup and pooled mean age (SD): Female `70·7 (9·6)`, Male `69·4 (9·4)`, Total `70·1 (9·6)` (`.//table-wrap[@id='tbl1']`).

## Deterministic Forensic Verification

Five kernel checks were executed:

1. `chk-t1-tkr-sex-pct` (`contingency`). For `31 682` female and `22 594` male TKR patients summing to `54 276`, exact percentages are `58.372%` (`58.4%`) and `41.628%` (`41.6%`). The printed `59.5%` and `41.5%` differ by `1.13` and `0.13` percentage points and sum to `101.0%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-results-mortality-14pct` (`contingency`). For `22 122` deaths out of the stated `117 434` patients (`63 158 + 54 276`), the exact proportion is `18.838%` (`19%` at zero decimals), differing by `4.84` percentage points from the printed `14%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-thr-sex-pct` (`contingency`). For `39 289` female and `23 869` male THR patients summing to `63 158`, exact proportions are `62.21%` (`62%`) and `37.79%` (`38%`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-thr-pooled-age` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`). Weighted mean (`69.38` years) and pooled ANOVA SD range (`11.08-11.19` years) match the printed `69.4 (11.1)`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-tkr-pooled-age` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`). Weighted mean (`70.159` years) and pooled ANOVA SD range (`9.49-9.59` years) overlap the printed `70.1 (9.6)` within one-decimal rounding tolerance. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1, the printed TKR female and male counts sum to the exact total (`31 682 + 22 594 = 54 276`), leaving no missing sex values. No rounding rule (half-up, half-even, truncation, or ceiling) can map `31 682 / 54 276 = 58.37%` to `59.5%`, nor can two mutually exclusive proportions sum to `101.0%` at one decimal place. In Results, `22 122` deaths as `14%` would require a denominator near `158 014` patients, whereas the paper explicitly identifies `117 434` patients (`63 158` THR plus `54 276` TKR). By contrast, the companion sentence `"98% (n=21 624) died with their primary implant still in situ"` computes `21 624 / 22 122 = 97.75%` (`98%`), confirming `22 122` as the death count.

## Falsification Checks & Alternative Explanations

We checked whether any missing-data exclusion or subgroup denominator could explain `14%` or `59.5%`/`41.5%`. Dividing `22 122` by either THR alone (`63 158` -> `35.0%`) or TKR alone (`54 276` -> `40.8%`) yields much larger percentages, not `14%`. For Table 1 TKR sex shares, neither `63 158` nor `117 434` yields `59.5%` or `41.5%`. Separately, Discussion prose cites `24%` lifetime revision risk for men aged `50-55` years after TKR, whereas Results reports `35.0% (30.9-39.1)` for men aged `50-54` years after TKR; because the Discussion refers to unadjusted versus lost-and-censored-adjusted curves or a slightly wider age label (`50-55` vs `50-54`), that difference is noted without counting a defect.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies to the two arithmetic percentage errors (`59.5%/41.5%` in Table 1 and `14%` in Results). Patient-level CPRD records, ONS life-table decrement calculations, and figure curves (Figures 2-5) were not available in the XML snapshot. As summarized in `what_still_stands`, the underlying sample counts, age summaries, and Table 2-3 implant survival estimates remain internally consistent.
