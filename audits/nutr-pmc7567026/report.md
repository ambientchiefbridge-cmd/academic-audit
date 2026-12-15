# Audit Report: Global burden of 369 diseases and injuries in 204 countries and territories, 1990–2019: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc7567026`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30925-9`
- PMCID: `PMC7567026`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Global Burden of Disease Study 2019 (GBD 2019) diseases and injuries systematic analysis published in The Lancet (DOI 10.1016/s0140-6736(20)30925-9, PMCID PMC7567026). The study estimates incidence, prevalence, mortality, YLLs, YLDs, and DALYs for 369 diseases and injuries across 204 countries and territories from 1990 to 2019 using CODEm, ST-GPR, and DisMod-MR 2.1. The canonical anchors in `source_snapshot.json` are the NCBI PMC JATS XML full text (`pmc_pmc7567026`) and two OpenAlex canonical citation records (`oa_10_1016_s0140_6736_16_30388_9` and `oa_10_1016_s0140_6736_19_32989_7`).

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to Table 1 and the bibliography of the JATS XML. In Table 1 (`Global DALYs in 2019 and annualised rate of change...`), the `0–9 years` row prints `531 (458 to 621)` million DALYs and age-standardised rate `19 125·7 (16 495·1 to 22 382·5)`, and the `All ages` row prints `2540 (2290 to 2810)` million DALYs and age-standardised rate `32 801·7 (29 535·1 to 36 319·5)`. In the bibliography, reference 8 cites the GATHER reporting guideline (`10.1016/S0140-6736(16)30388-9`) and reference 10 cites the GBD sepsis redistribution analysis (`10.1016/S0140-6736(19)32989-7`).

## Deterministic Forensic Verification

1. `chk-t1-all-ages-daly-count-ui` (`regression_consistency`): **REPRODUCED_CLEAN**. The all-ages 2019 global DALY point estimate (`2540.0` million) lies strictly inside its 95% Bayesian uncertainty interval (`2290.0` to `2810.0`).
2. `chk-t1-all-ages-daly-rate-ui` (`regression_consistency`): **REPRODUCED_CLEAN**. The all-ages age-standardised DALY rate (`32,801.7` per 100,000) lies strictly inside its 95% UI (`29,535.1` to `36,319.5`).
3. `chk-t1-age0to9-daly-rate-ui` (`regression_consistency`): **REPRODUCED_CLEAN**. The `0–9 years` age-standardised DALY rate (`19,125.7` per 100,000) lies strictly inside its 95% UI (`16,495.1` to `22,382.5`).
4. `chk-ref-gather-doi` (`citation_forensics`): **REPRODUCED_CLEAN**. Reference 8 (`10.1016/S0140-6736(16)30388-9`) resolves in OpenAlex to Stevens, Alkema, Black et al. (2016) with matching title.
5. `chk-ref-sepsis-doi` (`citation_forensics`): **REPRODUCED_CLEAN**. Reference 10 (`10.1016/S0140-6736(19)32989-7`) resolves in OpenAlex to Rudd, Johnson, Agesa et al. (2020) with matching title.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all 36 point-and-UI cells in Table 1 (`6` age strata across `6` metrics), every point estimate lies strictly inside its corresponding 95% UI (`lo <= point <= hi`). Furthermore, summing the five mutually exclusive 2019 DALY age-stratum estimates (`531 + 229 + 616 + 832 + 329`) gives `2537` million, which rounds to the printed `2540` million at three significant digits (`2537` vs `2540`, within `0.12%`). Because the paper explicitly states that 95% UIs represent the 25th and 975th ordered values of 1000 posterior draws, asymmetric UI bounds are expected by design and were not tested for frequentist log-symmetry.

## Falsification Checks & Alternative Explanations

We verified that Lancet middle-dot decimal separators (`19 125·7`) and space-delimited thousands (`86 249` sources) were parsed cleanly without truncation. Cause-hierarchy totals (`3` Level 1, `22` Level 2, `174` Level 3, `301` Level 4 causes including `131` un-disaggregated Level 3 causes, and `364` non-fatal plus `286` fatal causes within `369` total causes) are internally consistent once overlapping fatal/non-fatal status is accounted for.

## Limitations & Scope of Verdict

This audit evaluates the JATS XML main text, Table 1, and two sampled DOI references; it does not re-execute the external GBD 2019 CODEm, ST-GPR, or DisMod-MR 2.1 modelling pipelines or inspect the 86,249 GHDx input sources and two supplementary appendices. Within the audited scope, all checked values and citations reproduce cleanly.
