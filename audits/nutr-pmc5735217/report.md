# Audit Report: Local, national, and regional viral haemorrhagic fever pandemic potential in Africa: a multistage analysis

- Work ID: `nutr-pmc5735217`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32092-5`
- PMCID: `PMC5735217`
- Journal: The Lancet (2017)

## Target Work & Canonical Source Anchors

The target paper is a 2017 multistage spatial risk analysis in The Lancet (DOI 10.1016/s0140-6736(17)32092-5) evaluating subnational pandemic potential across African second-level administrative units (admin 2) for Crimean-Congo haemorrhagic fever, Ebola virus disease, Lassa fever, and Marburg virus disease. The canonical text anchor is the Europe PMC JATS full-text XML (`pmc_pmc5735217`), paired with three immutable OpenAlex work snapshots (`oa_bib20_messina`, `oa_bib22_pigott`, and `oa_bib24_mylne`) recorded with SHA-256 hashes in `source_snapshot.json`.

The Methods combine existing 5 x 5 km environmental suitability rasters (stage 1), an adapted Index for Risk Management (INFORM) composite receptivity indicator (stage 2), and local travel-time and IATA flight-volume connectivity measures (stage 3) using 1000 uncertainty draws. Table 1 lists 22 input covariates and data sources with spatial resolutions rather than numeric patient counts, odds ratios, or confidence intervals.

## Audited Claims & Verbatim Quotes

Three foundational stage 1 environmental suitability citations from Table 1 and the GATHER reporting statement in the Methods were anchored verbatim in `proof.json`. Reference 20 (`bib20`) reads "20 Messina JP Pigott DM Golding N The global distribution of Crimean–Congo hemorrhagic fever Trans R Soc Trop Med Hyg 109 2015 503 513 26142451 10.1093/trstmh/trv050 PMC4501401". Reference 22 (`bib22`) reads "22 Pigott DM Millear AI Earl L Updates to the zoonotic niche map of Ebola virus disease in Africa Elife 5 2016 e16412 27414263 10.7554/eLife.16412 PMC4945152". Reference 24 (`bib24`) reads "24 Mylne AQN Pigott DM Longbottom J Mapping the zoonotic niche of Lassa fever in Africa Trans R Soc Trop Med Hyg 109 2015 483 492 26085474 10.1093/trstmh/trv047 PMC4501400". The Methods statement in section `cesec30` reads "This study follows the Guidelines for Accurate and Transparent Health Estimates Reporting (GATHER). 47 Further details on the estimation and data sources used in this analysis are included in the supplementary materials , and all code used for these analyses are available on request from the corresponding author."

## Deterministic Forensic Verification

Four deterministic checks were run with the repository forensic kernels, and all four returned `REPRODUCED_CLEAN`.

1. `chk-ref-bib20-messina` (`citation_forensics`). OpenAlex metadata for DOI `10.1093/trstmh/trv050` returns the title "The global distribution of Crimean-Congo hemorrhagic fever" and authors Jane P. Messina, David M. Pigott, and Nick Golding (2015), matching reference 20.
2. `chk-ref-bib22-pigott` (`citation_forensics`). OpenAlex metadata for DOI `10.7554/eLife.16412` returns "Updates to the zoonotic niche map of Ebola virus disease in Africa" with authors David M. Pigott, Anoushka Millear, and Lucas Earl (2016), matching reference 22.
3. `chk-ref-bib24-mylne` (`citation_forensics`). OpenAlex metadata for DOI `10.1093/trstmh/trv047` returns "Mapping the zoonotic niche of Lassa fever in Africa" with authors Adrian Mylne, David M. Pigott, and Joshua Longbottom (2015), matching reference 24.
4. `chk-llm-residue-screen` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Full-text XML screening found zero unquoted LLM generation or refusal artifacts across the 5055-word manuscript.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

As shown in the diagram, deterministic verification for this modeling study rests on external bibliographic resolution of primary stage 1 input models and full-text artifact screening rather than table-level arithmetic. The printed Results report relative shifts in the share of at-risk admin 2 units entering the top quintile across stages (for example, +54% in Somalia and -85% in South Africa for Crimean-Congo haemorrhagic fever between stages 1 and 2, and +29% in Nigeria for Ebola virus disease at stage 3a) and threshold statements (at least 90% of districts in Central African Republic, Chad, Somalia, and South Sudan in the top 90th percentile of outbreak receptivity). Because the underlying admin 2 denominator counts and 1000-draw distributions are not printed in the manuscript tables, those percentage shifts cannot be algebraically inverted from the XML text alone.

## Falsification Checks & Alternative Explanations

Before concluding `REPRODUCED_CLEAN`, alternative failure modes were evaluated. Automated precheck scanned all 72 references (49 with DOIs), 1 table, and 4 figures, finding zero spinbot tells, zero editorial timeline inversions, zero seeded PRNG sequences, and zero Crossref retraction updates on the target DOI (`10.1016/s0140-6736(17)32092-5`). The automated Crossref reference-retraction sweep returned HTTP 429 rate-limiting during precheck, so reference-level retraction status across all 49 DOIs was not exhaustively verified via Crossref. Stage 3b flight data from IATA are explicitly marked in Table 1 as "Data not publicly available", and the manuscript notes that analysis code is available on request rather than deposited in a public repository.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is confined to the three verified OpenAlex stage 1 input citations and the full-text prompt-residue screen. It does not validate the 5 x 5 km species distribution models, the Box-Cox transformations, the principal components redundancy reduction, the variance-based reweighting in stage 2, or the 1000-draw admin 2 rankings shown in Figures 2 to 4, because neither the supplementary appendix nor the underlying raster and IATA datasets are part of the canonical source snapshot.
