# Audit Report: Global, regional, and national age-sex-specific mortality for 282 causes of death in 195 countries and territories, 1980-2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6227606`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32203-7`
- PMCID: `PMC6227606`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2017 cause-specific mortality systematic analysis published in *The Lancet* (2018; DOI `10.1016/s0140-6736(18)32203-7`, PMCID `PMC6227606`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6227606`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this observational cause-of-death study.

Table 1 (`tbl1`, 285 rows) reports `2017` global deaths (thousands), age-standardised death rates, years of life lost (YLLs), and age-standardised YLL rates with `2007-2017` percentage changes across Levels 1 through 4 of the `282`-cause GBD hierarchy. Table 2 (`tbl2`, 66 rows) disaggregates selected causes across five age groups (`<5`, `5-14`, `15-49`, `50-69`, and `>=70` years).

## Audited Claims & Verbatim Quotes

Four additive conservation checks audit Table 1 and Table 2 death counts (`2017`) against the Methods hierarchy description (`cesec20`): `"The locations included in GBD 2017 have been arranged into a set of hierarchical categories composed of seven super-regions and a further nested set of 21 regions containing 195 countries and territories"`.

1. Table 1 Level 1 global deaths (`tbl1`): `All causes` (`55 945·7`) versus `Communicable, maternal, neonatal, and nutritional diseases` (`10 389·9`), `Non-communicable diseases` (`41 071·1`), and `Injuries` (`4484·7`).
2. Table 1 CMNN Level 2 deaths (`tbl1`): CMNN (`10 389·9`) versus its seven Level 2 rows (`1073·6`, `3752·3`, `1766·0`, `720·1`, `830·5`, `1977·4`, and `270·0`).
3. Table 1 Injuries Level 2 deaths (`tbl1`): Injuries (`4484·7`) versus `Transport injuries` (`1335·0`), `Unintentional injuries` (`1804·9`), and `Self-harm and interpersonal violence` (`1344·8`).
4. Table 2 All-causes age-group deaths (`tbl2`): `All-age deaths` (`55 945·7`) versus `<5` (`5391·6`), `5–14` (`731·7`), `15–49` (`7614·0`), `50–69` (`14 998·6`), and `≥70` (`27 209·8`).

## Deterministic Forensic Verification

Values printed in thousands to one decimal place were scaled by 10 (hundreds of deaths) for exact integer conservation verification.

1. `chk-t1-l1-deaths-2017` (`supplement_conservation`): `10 389.9 + 41 071.1 + 4484.7` equals `55 945.7` thousand deaths exactly (discrepancy `0.0`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-cmnn-l2-deaths-2017` (`supplement_conservation`): All seven Level 2 CMNN causes sum to `10 389.9` thousand deaths exactly (discrepancy `0.0`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-inj-l2-deaths-2017` (`supplement_conservation`): All three Level 2 Injury causes (`1335.0 + 1804.9 + 1344.8`) sum to `4484.7` thousand deaths exactly (discrepancy `0.0`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-all-causes-age-deaths-2017` (`supplement_conservation`): All five Table 2 age groups (`5391.6 + 731.7 + 7614.0 + 14 998.6 + 27 209.8`) sum to `55 945.7` thousand deaths exactly (discrepancy `0.0`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the broader Table 1 and Table 2 matrices, additional checks show consistent conservation. All `11` Level 2 NCD rows sum exactly to `41 071.1` thousand deaths (`9556.2 + 17 790.9 + 3914.2 + 2377.7 + 3094.2 + 0.3 + 351.5 + 2611.2 + 100.3 + 121.3 + 1153.3 = 41 071.1`). Level 1 YLLs sum to `578 416.6 + 872 601.8 + 195 231.1 = 1 646 249.5` against the printed `1 646 249.6` thousand (`0.1` one-decimal rounding difference). Across all 66 rows of Table 2, every cause's five age-group counts sum to its `All-age deaths` column within `±0.2` thousand.

Results prose proportions also match Table 1 (`55 945.7`k deaths and `1 646 249.6`k YLLs): `18.6%` CMNN, `73.4%` NCD, and `8.0%` Injuries for deaths, and `35.1%` CMNN, `53.0%` NCD, and `11.9%` Injuries for YLLs. Moreover, the `55 945.7` thousand global deaths match the companion GBD 2017 all-cause mortality total (`30 387 + 25 558 = 55 945` thousand in `PMC6227504`).

## Falsification Checks & Alternative Explanations

We checked whether any Level 3 sub-cause percentages cited in the Results prose diverge from Table 1. For diabetes mellitus (`1369.8`k deaths), type 1 (`345.5`k) and type 2 (`1024.3`k) sum exactly to `1369.8`k, and `345.5 / 1369.8 = 25.22%` matches the printed `25.2%`. For maternal and neonatal disorders (`1977.4`k), maternal (`193.6`k) and neonatal (`1783.8`k) sum exactly to `1977.4`k (`90.21%` neonatal vs `90.2%`). For road injuries (`1243.1`k), all five subcategories sum exactly (`486.2 + 68.9 + 225.7 + 451.1 + 11.2 = 1243.1`), representing `27.65%` (`27.7%`) of all `4484.7`k injury deaths. No discrepancy was found.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four Table 1 and Table 2 conservation checks and cross-checked Results proportions in the JATS XML. Country-specific cause-of-death tables and model diagnostics in external `appendix 1` and `appendix 2` were not part of the canonical source snapshot and were not audited.
