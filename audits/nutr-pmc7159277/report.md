# Audit Report: Preparedness and vulnerability of African countries against importations of COVID-19: a modelling study

- Work ID: `nutr-pmc7159277`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30411-6`
- PMCID: `PMC7159277`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines Gilbert and colleagues' February 2020 modelling study in The Lancet assessing African countries' COVID-19 importation risk alongside WHO State Party Self-Assessment Annual Reporting (SPAR) preparedness and Infectious Disease Vulnerability Index (IDVI) scores. The canonical source anchors are the PubMed Central JATS XML full text (`pmc_pmc7159277`) and the OpenAlex canonical JSON snapshot for reference 7 (`oa_10_1016_s0140_6736_20_30260_9`), both recorded with SHA-256 digests in `source_snapshot.json`. The JATS file contains four figures and zero XML tables, and no data values were read from figure images. Because the study is an observational and epidemiological air-travel modelling analysis rather than a clinical trial, clinical trial registration rules do not apply.

## Audited Claims & Verbatim Quotes

Four structural and bibliographic claims were selected from the Methods, Results, and reference list:

1. Indicator partition (`cesec20`): the 2018 SPAR database contains 24 indicator scores grouped across 13 capacities ("legislation (three), IHR Coordination (two), zoonoses (one), food safety (one), laboratory (three), surveillance (two), human resource (one), national health emergency framework (three), health service provision (three), communication (one), points of entry (two), chemical events (one), and radiation emergency (one)").
2. Cluster partition (`cesec40`): the agglomerative clustering in Figure 4 partitions non-negligible-risk African countries into Cluster 1 (18 named countries), Cluster 2 (seven named countries), and Cluster 3 (Botswana and Lesotho).
3. Reference 7 (`bib7`): Wu, Leung, and Leung (2020), DOI `10.1016/S0140-6736(20)30260-9`.
4. Full-text screening (`cesec20`): body text checked for conversational LLM generation residue.

## Deterministic Forensic Verification

All four deterministic kernel checks returned `REPRODUCED_CLEAN`.

1. `chk-spar-indicators` (`supplement_conservation`, mode `denominator_conservation`). Summing the 13 parenthetical indicator counts (`3 + 2 + 1 + 1 + 3 + 2 + 1 + 3 + 3 + 1 + 2 + 1 + 1`) yields exactly 24, matching the stated 24 indicators in the 2018 SPAR database. Verdict: `REPRODUCED_CLEAN`.
2. `chk-cluster-countries` (`supplement_conservation`, mode `denominator_conservation`). Counting the named countries in Figure 4 gives 18 in Cluster 1, 7 in Cluster 2, and 2 in Cluster 3, totaling 27 countries. That total matches the 27 ISO3 country codes printed in the Figure 3 legend (`AGO` through `ZWE`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-cit-wu2020` (`citation_forensics`). Querying OpenAlex canonical metadata for DOI `10.1016/S0140-6736(20)30260-9` confirms exact author surnames (`Wu`, `Leung`, `Leung`) and title agreement with reference 7. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Automated screening of the full JATS body text found zero conversational prompt or refusal artifacts. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how each audited input maps to a conservation identity or canonical metadata lookup. Both structural partitions have zero rounding tolerance: removing or adding even one indicator or country would create a nonzero discrepancy (`+/- 1`). In `chk-spar-indicators`, subtracting the four excluded capacities (`zoonoses`, `food safety`, `chemical events`, `radiation emergency`, one indicator each) leaves 20 indicators for the derived SPAR index. In `chk-cluster-countries`, the remaining grey countries in Figure 4 represent territories estimated to have negligible importation risk at the Feb 11, 2020 cutoff and are consistently absent from Figure 3.

## Falsification Checks & Alternative Explanations

Alternative denominator checks were run against the Figure 2 legend, which lists 55 ISO3 territory codes across Africa (including Western Sahara). Subtracting the 27 clustered non-negligible-risk countries leaves 28 territories mapped with negligible risk, reconciling both figures without overlap. For the OECD comparison reported in Results (SPAR mean 84·2, SD 12·36; IDVI mean 88·3, SD 6·33), integer GRIM and GRIMMER tests were deliberately omitted because SPAR and IDVI scores are multi-indicator continuous averages rather than integer counts.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers only the four verified checks in the published JATS XML and the sampled OpenAlex reference. The underlying origin-destination air travel dataset, supplementary appendix pages 2–3, individual country importation probabilities plotted in Figures 2–3, and the remaining 10 cited DOIs were not audited. Unprinted regression inputs prevent independent recomputation of the agglomerative clustering distances or entropy metrics.
