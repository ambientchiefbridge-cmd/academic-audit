# Audit Report: Safety, tolerability, and immunogenicity of two Zika virus DNA vaccine candidates in healthy adults: randomised, open-label, phase 1 clinical trials.

- Work ID: `clin-pmc6379903`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)33105-7`
- PMCID: `PMC6379903`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

This audit examines the phase 1 clinical trials report for two Zika virus DNA vaccine candidates, VRC5288 (trial VRC 319) and VRC5283 (trial VRC 320), published in The Lancet in 2018 (DOI `10.1016/s0140-6736(17)33105-7`, PMCID `PMC6379903`). The canonical anchors recorded in `source_snapshot.json` are the PMC JATS XML full text (`pmc_pmc6379903`) and the two ClinicalTrials.gov records linked in the manuscript: `NCT02840487` (`ctgov_nct02840487`, covering VRC 319 with 80 enrolled participants across four 20-person groups) and `NCT02996461` (`ctgov_nct02996461`, covering VRC 320 with 45 enrolled participants across three 15-person groups). Results state that one participant in VRC 319 and two in VRC 320 withdrew after one vaccine dose, and all 80 and 45 enrolled participants were included in the safety analyses reported in Table 2.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to exact spans in the JATS XML. Four checks target Table 2 (`Local and systemic reactogenicity`, `.//table-wrap[@id='tbl2']`), where overall summary columns are tabulated alongside individual vaccination groups:

1. VRC5288 `Any` local symptom (`Mild` row): `"Mild 11 (55%) 9 (45%) 10 (50%) 9 (45%) 3 (49%)"`.
2. VRC5283 `Any` local symptom: `"Any None 9 (45%) 11 (55%) 10 (50%) 11 (55%) 41 (51%) 4 (27%) 11 (73%) 1 (7%) 9 (20%) Mild 11 (55%) 9 (45%) 10 (50%) 9 (45%) 3 (49%) 11 (73%) 3 (20%) 12 (80%) 33 (73%)"`.
3. VRC5283 `Headache`: `"Headache None 16 (80%) 16 (80%) 16 (80%) 14 (70%) 62 (78%) 10 (67%) 15 (100%) 10 (67%) 30 (67%) Mild 4 (20%) 2 (10%) 4 (20%) 5 (25%) 15 (19%) 4 (27%) 0 5 (33%) 13 (29%)"`.
4. VRC5283 `Joint pain`: `"Joint pain None 19 (95%) 20 (100%) 20 (100%) 17 (85%) 76 (95%) 12 (80%) 14 (93%) 12 (80%) 37 (82%)"`.

Two control checks verify baseline Table 1 sex counts (`"Men 6 (30%) 9 (45%) 14 (70%) 8 (40%)"`, `.//table-wrap[@id='tbl1']`) and trial registration (`"NCT02840487 and NCT02996461"`, `.//sec[@id='cesec20']`).

## Deterministic Forensic Verification

All four Table 2 checks failed margin and percentage conservation:

1. `chk-t2-vrc5288-any-local-mild`: Across VRC5288 Groups 1 to 4 (n=20 each), mild `Any` local symptoms are 11, 9, 10, and 9, which sum to 39 (48.75%, rounding to 49%). The `Overall (n=80)` column prints `3 (49%)`. Three out of 80 is 3.75%, not 49%, and the Overall severity counts (41 None + 3 Mild + 0 Moderate = 44) fail to sum to 80.
2. `chk-t2-vrc5283-any-local`: Across VRC5283 Groups 1 to 3 (n=15 each), `Any` local symptom counts are `[4, 11, 0]`, `[11, 3, 1]`, and `[1, 12, 2]`, which sum to 16 None (35.6%), 26 Mild (57.8%), and 3 Moderate (6.7%). The printed `Overall (n=45)` column reports `9 (20%)` None, `33 (73%)` Mild, and `3 (7%)` Moderate.
3. `chk-t2-vrc5283-headache`: Group counts for VRC5283 Headache are `[10, 4, 1]`, `[15, 0, 0]`, and `[10, 5, 0]`, summing to 35 None (78%), 9 Mild (20%), and 1 Moderate (2%). The printed `Overall (n=45)` column reports `30 (67%)` None, `13 (29%)` Mild, and `2 (4%)` Moderate. The Results prose echoes the Overall column by stating `15 [33%]` participants in VRC 320 experienced headache (13 + 2), whereas the group counts sum to 10 (22%).
4. `chk-t2-vrc5283-joint-pain`: Group counts for VRC5283 Joint pain are `[12, 2, 1]`, `[14, 1, 0]`, and `[12, 3, 0]`, summing to 38 None (84%), 6 Mild (13%), and 1 Moderate (2%). The printed `Overall (n=45)` column reports `37 (82%)` None, `7 (16%)` Mild, and `1 (2%)` Moderate.

By contrast, `chk-t1-sex-vrc319` reproduced all VRC 319 baseline sex counts and percentages at 0 decimals, and `chk-registry-nct02840487` confirmed prospective registration (submitted 2016-07-19, 14 days before the 2016-08-02 start date), matching enrollment (80), and matching safety primary endpoint.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each Table 2 discrepancy reflects a direct arithmetic conflict between the printed group columns and the printed Overall column. For VRC5288 `Any` local mild symptoms, the printed `49%` matches `39/80 = 48.75%`, indicating that `3` is most likely a truncated print of `39`. For VRC5283 `Any` local symptoms, `Pain/tenderness` in Group 2 prints `None 4 (27%), Mild 10 (67%), Moderate 1 (7%)`, whereas `Any` local symptoms in Group 2 prints `None 11 (73%), Mild 3 (20%), Moderate 1 (7%)`. A participant reporting mild pain or tenderness must also have at least a mild local symptom, and summing `[4, 11, 0] + [4, 10, 1] + [1, 12, 2]` yields `[9, 33, 3]`, matching the printed Overall column. Thus, Group 2 `None` and `Mild` counts appear transposed in the `Any` local row. For VRC5283 Headache and Joint pain, the differences (5 participants shifted from None to Mild/Moderate for Headache; 1 participant shifted from None to Mild for Joint pain) cannot be resolved from the printed table alone.

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes and Results text for any missing-data exclusion or alternative denominator that could explain why Overall counts diverge from group sums. The Table 2 footnote defines only the vaccine codes (`VRC5288` and `VRC5283`) and specifies no exclusions. The Results explicitly state that withdrawn participants were included in the safety analyses (`80` and `45`). For `3 (49%)`, an exhaustive integer-denominator check confirms that no integer denominator reproduces `49%` for a count of `3` (maximum possible percentage is `3/3 = 100%`, `3/6 = 50%`, `3/7 = 42.9%`). For VRC 320 (`NCT02996461`), registration submission (2016-12-16) followed the listed start date (2016-12-12) by 4 days, well below the 90-day retrospective threshold, with matching enrollment (45) and primary safety outcome.

## Limitations & Scope of Verdict

This audit evaluated Table 1 baseline sex counts, Table 2 reactogenicity contingency margins, and the two ClinicalTrials.gov records. Table 3 immunogenicity assays (neutralising antibody GMTs and T-cell responses) and figure-level data were not re-executed from raw individual-level assay files. Noticeable formatting omissions in the XML (a blank cell for `Multiracial` in VRC 319 Group 1 in Table 1, and `0 (%)` for VRC5288 Group 4 moderate nausea in Table 2) are recorded as minor typesetting artifacts without altering the verdict. All primary safety conclusions and VRC5283 immunogenicity findings supporting phase 2 progression remain unaffected by the Table 2 tabulation discrepancies.
