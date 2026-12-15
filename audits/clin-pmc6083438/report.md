# Audit Report: Esomeprazole and aspirin in Barrett's oesophagus (AspECT): a randomised factorial trial

- Work ID: `clin-pmc6083438`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31388-6`
- PMCID: `PMC6083438`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the AspECT 2x2 factorial randomised trial of esomeprazole (high-dose vs low-dose) and aspirin (with vs without) in Barrett's oesophagus published in The Lancet (DOI 10.1016/s0140-6736(18)31388-6), registered at EudraCT (2004-003836-77). The canonical anchor is the PubMed Central JATS XML full text (`pmc_pmc6083438`), recorded with its SHA-256 hash in `source_snapshot.json`.

A total of 2557 patients were recruited (`705` low-PPI/no aspirin, `704` high-PPI/no aspirin, `571` low-PPI/aspirin, `577` high-PPI/aspirin), with 2535 included in the PPI intention-to-treat analysis (`1265` low-dose, `1270` high-dose) and 2280 in the aspirin intention-to-treat analysis (`1142` no aspirin, `1138` aspirin; 255 patients took part in PPI randomisation only). No figures or supplementary appendix files were examined.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 1 sex counts (`1012/1265` vs `1010/1270`) and age-stratum counts (`283, 388, 447, 147` vs `280, 390, 445, 155`), the three primary composite accelerated failure time ratios (`TR 1.27 [1.01-1.58]; p=0.038`, `TR 1.24 [0.98-1.57]; p=0.068`, and `TR 1.59 [1.14-2.23]; p=0.0068`), and the Table 2 secondary all-cause mortality time ratio (`TR 1.36 [1.01-1.82]; p=0.039`). Verbatim locators are stored in `proof.json`.

## Deterministic Forensic Verification

1. `chk-t1-sex-ppi` (`contingency`): Sex counts sum to `1265` and `1270` (`2535` total), and all four percentages (`80%`, `20%`, `80%`, `20%`) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-age-ppi` (`contingency`): Age-stratum counts sum to `1265` and `1270`, and all eight percentages (`22%`, `31%`, `35%`, `12%`) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-primary-ppi-tr` (`table_ratio_and_subgroup`): PPI primary `TR 1.27` (`1.01-1.58`) gives geometric midpoint `1.263` and implied Wald p `0.0363` (printed `0.038`). Verdict: REPRODUCED_CLEAN.
4. `chk-primary-aspirin-tr` (`table_ratio_and_subgroup`): Aspirin primary `TR 1.24` (`0.98-1.57`) gives geometric midpoint `1.240` and implied Wald p `0.0736` (printed `0.068`). Verdict: REPRODUCED_CLEAN.
5. `chk-primary-combo-tr` (`table_ratio_and_subgroup`): Combined high-dose PPI plus aspirin `TR 1.59` (`1.14-2.23`) gives geometric midpoint `1.594` and implied Wald p `0.0067` (printed `0.0068`). Verdict: REPRODUCED_CLEAN.
6. `chk-t2-mortality-ppi-tr` (`table_ratio_and_subgroup`): Table 2 all-cause mortality `TR 1.36` (`1.01-1.82`) gives geometric midpoint `1.356` and implied Wald p `0.041` (printed `0.039`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All twelve time ratios across Table 2 (six PPI comparisons and six aspirin comparisons, including sex subgroups) plus the NSAID-censored aspirin sensitivity analysis (`TR 1.29 [1.01-1.66]; p=0.043`) and combined high-dose PPI plus aspirin vs high-dose PPI alone (`TR 1.38 [0.98-1.94]; p=0.0680`) have log-scale geometric midpoints matching their printed point estimates within `0.01`. Table 3 serious adverse event totals (`335, 335, 272, 318`) and serious adverse reaction totals (`13, 15, 8, 19`) sum identically across all 21 MedDRA categories.

## Falsification Checks & Alternative Explanations

Discrepancy seen and not counted: in the Results safety paragraph, the text prints `303 serious adverse events among the 704 patients receiving high-dose PPI versus 274 events among the 571 patients receiving high-dose PPI and aspirin combination`. Earlier Results paragraphs list `571` as the randomised count for low-dose PPI plus aspirin and `577` (`572` analysed) for high-dose PPI plus aspirin. Because this appears to be a prose label/count transposition in a descriptive safety sentence rather than a model or table arithmetic failure, it is recorded here and not counted as a finding.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the six verified checks from Table 1, Table 2, and the primary Results section. Individual patient-level event-time censoring, Cox hazard ratios in the appendix, and external EudraCT registry records were not audited.
