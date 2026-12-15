# Audit Report: Mapping the global prevalence, incidence, and mortality of Plasmodium falciparum, 2000-17: a spatial and temporal modelling study

- Work ID: `nutr-pmc6675740`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31097-9`
- PMCID: `PMC6675740`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the global spatial and temporal burden analysis of *Plasmodium falciparum* malaria published in *The Lancet* (2019; DOI `10.1016/s0140-6736(19)31097-9`, PMCID `PMC6675740`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6675740`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this geospatial burden modelling study.

The paper pairs a Table comparing Global and Sub-Saharan Africa all-age *P falciparum* incidence rates, case counts (millions), mortality rates, and death counts (thousands) in `2000`, `2005`, and `2017` (`tbl1`), alongside surveillance database descriptions in Methods (`cesec50`).

## Audited Claims & Verbatim Quotes

Two deterministic checks evaluate internal consistency between the Abstract's 2017 regional share statement and Table 1, and verify database record conservation in Methods:

1. Abstract 2017 global counts and regional shares (`.//abstract`): `"Despite a growing population in endemic regions, P falciparum cases declined between 2005 and 2017, from 232·3 million (95% uncertainty interval 198·8-277·7) to 193·9 million (156·6-240·2) and deaths declined from 925 800 (596 900-1 341 100) to 618 700 (368 600-952 200). Despite the declines in burden, 90·1% of people within sub-Saharan Africa continue to reside in endemic areas, and this region accounted for 79·4% of cases and 87·6% of deaths in 2017."`
2. Table 1 global and Sub-Saharan Africa counts (`tbl1`): `"Incidence count (millions) 212·7 (181·5-250·8) 232·3 (198·8-277·7) 193·9 (156·0-240·2) 189·2 (157·1-227·2) 213·0 (179·1-258·3) 182·7 (145·0-228·9) Mortality (per 100 000) 14·3 (8·7-21·4) 14·6 (9·4-21·1) 8·4 (5·0-12·9) 110·5 (70·2-162·2) 106·7 (71·0-152·3) 50·6 (36·9-76·6) Mortality count (thousands) 850·3 (518·1-1271·6) 925·8 (596·9-1341·1) 618·7 (368·6-952·2) 739·3 (470·0-1085·1) 821·5 (546·4-1172·8) 545·2 (333·1-825·1) Data are n (95% uncertainty intervals)."`
3. Surveillance database partitioning (`cesec50`): `"The resulting database contained 69 120 aggregated case count estimates, of which 1721 were national-level and 67 399 were subnational."`

## Deterministic Forensic Verification

1. `chk-abstract-ssa-case-share-impossibility` (`contingency`): Table 1 prints `193.9` million Global *P falciparum* cases and `182.7` million Sub-Saharan Africa cases in `2017` (implying `11.2` million non-Sub-Saharan cases). Expressing counts in `0.1` million units (`1827` and `112` summing to `1939`), Sub-Saharan Africa accounts for `94.22%` (`94.2%`) of 2017 global cases, contradicting the Abstract's claim of `79.4%` by `14.8` percentage points (`p < 0.0001` mismatch against margin). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-surveillance-db-conservation` (`supplement_conservation`): In Methods (`cesec50`), the `1721` national-level estimates and `67 399` subnational estimates sum to exactly `69 120` aggregated estimates with zero discrepancy. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Testing alternative denominators shows that `79.4%` cannot be reconciled from the printed Table 1 figures under rounding or definitional shifts. In `2000` (`189.2 / 212.7 = 88.95%`) and `2005` (`213.0 / 232.3 = 91.69%`), Sub-Saharan Africa already exceeded `88%` of global cases, and in `2017` the share rose to `94.22%` (`182.7 / 193.9`). Even dividing `182.7` million *P falciparum* cases by combined global *P falciparum* plus *P vivax* cases (`193.9 + 14.3 = 208.2` million, from the companion *P vivax* paper) yields `87.75%`, still `8.35` percentage points above `79.4%`. Conversely, `182.7 / 230.1 = 79.40%` has no corresponding denominator in the manuscript (`232.3` million was the `2005` global total, and `182.7 / 232.3 = 78.65%`).

Three smaller Abstract-versus-body divergences were observed and left uncounted: (a) the Abstract prints `2017` deaths in Sub-Saharan Africa as `87.6%`, whereas Table 1 counts (`545.2 / 618.7`) equal `88.12%` (`0.5` percentage points difference); (b) the Abstract prints the `2017` global case lower uncertainty bound as `156.6` million, whereas Table 1 prints `156.0` million (`0.6` million difference); and (c) the Abstract states `90.1%` of people in Sub-Saharan Africa lived in endemic areas in 2017, whereas Results (`cesec70`) state `90.9%`.

## Falsification Checks & Alternative Explanations

We examined Table 1 footnotes (`"Data are n (95% uncertainty intervals)."`) and Methods (`cesec30`, `cesec40`) to check whether the Abstract's `79.4%` used a restricted subset (such as `36` cartographic countries vs all `45` SSA countries, or age `0-4` vs all-age). However, the same Abstract sentence pairs `79.4%` directly with `"193.9 million"` all-age global cases and `"87.6% of deaths"` (`545.2 / 618.7 = 88.1%`), confirming that all-age global totals were the intended basis.

## Limitations & Scope of Verdict

This audit evaluates internal consistency in the JATS XML full text only and does not re-execute the external geospatial R models or inspect the external appendix. Because Table 1's own counts (`193.9M` Global, `182.7M` Sub-Saharan Africa), rate declines (`-27.9%` incidence, `-42.5%` mortality), and surveillance records (`69 120`) remain intact, the finding affects an Abstract summary proportion without changing the paper's core epidemiological conclusions.
