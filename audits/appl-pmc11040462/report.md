# Audit Report: appl-pmc11040462

## Target Work & Canonical Source Anchors

This audit evaluates Kang et al. (2024), "Prenatal opioid exposure and subsequent risk of neuropsychiatric disorders in children: nationwide birth cohort study in South Korea," published in The BMJ (DOI `10.1136/bmj-2023-077664`, PMCID `PMC11040462`, PMID `38658035`, OpenAlex `https://openalex.org/W4395070850`, published under a `CC BY-NC 4.0` license). Primary full-text verification anchors directly to the live NCBI Entrez PMC JATS XML (`PMC11040462_fullText.xml`, `219,541` bytes, SHA-256 `baf16d510ae3e55077c1d3a7143bcbfb1e1f42bab45d7cb6a2aef38f2d11c6f1`, retrieved `2026-12-11T05:00:36Z` / `2026-12-10 23:00:36 CST`). JATS `<history>` and `<pub-date>` tags record manuscript acceptance on `2024-03-05` and epub publication on `2024-04-24` (receipt date omitted). Inspecting all `<contrib>` tags confirms 18 `contrib-type="author"` entries led by co-first authors `Jiseung Kang` and `Hyeon Jin Kim`, corresponding senior investigator `Dong Keon Yon` (`0000-0003-1628-9948`), and senior author `Marco Solmi`, with zero handling editors listed in JATS front matter.

OpenAlex (`is_retracted: false`, `50` citing works scanned), Crossref (`update-to: null`, `updated-by: null`), and PubMed (`CommentsCorrections: []`) contain zero retraction, correction, or erratum records. Priority profiling records `priority_score: 25.48` (`cited_by_count: 46`) with `confirmed_links: []`, `clean_links: []`, and `cluster:author(2)` (`ml-pmc7615769` and `psyc-pmc13446797`, neither yet audited in the catalog). Because the source article uses a non-commercial license (`CC BY-NC 4.0`) and its supplementary appendix (`kanj077664.ww.pdf`) is inaccessible behind anti-bot gating on PMC and HTTP `403` on the publisher host, this bundle anchors strictly to the canonical JATS XML without redistributing tabular CSV extracts under `data/`.

## Audited Claims & Verbatim Quotes

Five deterministic checks anchor verbatim to `PMC11040462_fullText.xml`:

1. `Table 1` preterm birth counts (`(//table-wrap)[1]`): `"Preterm birth 10 817 (5.0) 103 949 (3.6) 203 182 (94.1) 1 028 054 (95.6)"`.
2. `Table 1` low birth weight counts (`(//table-wrap)[1]`): `"Low birth weight 7860 (3.6) 83 354 (2.9) 12 776 (5.9) 47 400 (4.4)"`.
3. `Table 3` infant medical condition stratification (`(//table-wrap)[3]`): `"Medical condition of infant: None 203 182 (94.1) 6690 (3.3) 1 202 303 5.6 1.06 (1.03 to 1.08)* 1.06 (1.03 to 1.09)* 1.06 (1.03 to 1.09)* At risk newborn 12 776 (5.9) 708 (5.5) 69 650 10.2 1.11 (1.02 to 1.21)* 1.12 (1.03 to 1.22)* 1.11 (1.02 to 1.20)*"`.
4. `Table 2` overall hazard ratio (`(//table-wrap)[2]`): `"Yes 215 958 (16.7) 7398 (3.4) 1 271 953 5.8 1.07 (1.04 to 1.10) * 1.08 (1.05 to 1.11) * 1.07 (1.05 to 1.10) *"`.
5. Competing interests and funding (`//notes[not(@notes-type)]`): `"Competing interests: All authors have completed the ICMJE uniform disclosure form at www.icmje.org/disclosure-of-interest/ and declare: funding for this research was provided by the National Research Foundation of Korea, the Korea Health Industry Development Institute, and the Ministry of Food and Drug Safety of the Republic of Korea; no financial relationships with any organisations that might have an interest in the submitted work in the previous three years; no other relationships or activities that could appear to have influenced the submitted work. MS has received honoraria/been a consultant for Angelini, AbbVie, Lundbeck, Otsuka, unrelated to this work."`

## Deterministic Forensic Verification

Kernel verification establishes `overall_verdict = FINDING_CONFIRMED` with primary code `CONTINGENCY_MARGIN_IMPOSSIBILITY`:

```
check_id                                        kernel                 verdict                           summary
chk-table1-preterm-subset-exceeds-superset      contingency            CONTINGENCY_MARGIN_IMPOSSIBILITY  1,231,236 vs 114,766 parent ceiling (10.7282x)
chk-table1-exposed-lbw-subset-exceeds-superset  contingency            CONTINGENCY_MARGIN_IMPOSSIBILITY  12,776 vs 7,860 parent ceiling (1.6254x)
chk-table3-medical-condition-provenance         contingency            REPRODUCED_CLEAN                  203,182 (94.1%) + 12,776 (5.9%) = 215,958
chk-table2-primary-hr-ci-clean                  regression_consistency REPRODUCED_CLEAN                  HR 1.07 (1.05 to 1.10) CI containment holds
chk-coi-and-funding-clean                       funding_coi            REPRODUCED_CLEAN                  public grants & author COIs declared in XML
```

`Table 1` states that `Full unmatched cohort` includes `216,012` opioid-exposed infants (`10,817` preterm births, `5.0%`; `7,860` low birth weight, `3.6%`) and `2,912,559` unexposed infants (`103,949` preterm births, `3.6%`; `83,354` low birth weight, `2.9%`), yielding `114,766` preterm births total. `Propensity score matched cohort A` is explicitly defined in `P011` and `Table 1` footnote as a matched subset derived from that full cohort (`215,958` exposed, `1,075,454` unexposed). Yet `Table 1` prints `203,182 (94.1%)` exposed and `1,028,054 (95.6%)` unexposed preterm births (`1,231,236` combined, `10.7282x` the `114,766` parent ceiling, and `18.78x` among exposed infants), alongside `12,776 (5.9%)` exposed low-birth-weight infants (`1.6254x` the `7,860` exposed parent count). Outside those baseline cells, an exhaustive audit of `Tables 2` and `3` confirms every event percentage and incidence rate matches `1000 * events / person_years`, all hazard ratios across `Tables 2` through `5` lie within their reported 95% confidence intervals, and all four remaining unmatched standardized mean differences (`NSAIDs 0.647 vs 0.65`, `Acetaminophen 0.821 vs 0.82`, `Caesarean section 0.162 vs 0.16`, `Summer birth 0.063 vs 0.07`) reconcile cleanly.

![Table 1 Superset Violation and Table 3 Provenance for appl-pmc11040462](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting `Table 3` (`chk-table3-medical-condition-provenance`) recovers the exact origin of the transposed counts in `Table 1`. For the `215,958` exposed infants in `Propensity score matched cohort A`, `Table 3` reports `Medical condition of infant` as `None: 203,182 (94.1%)` and `At risk newborn: 12,776 (5.9%)`, summing identically to `215,958`. In the unexposed matched arm (`1,075,454`), `1,028,054 (95.6%) + 47,400 (4.4%) = 1,075,454`, and the two-proportion standardized mean difference between `203,182 / 215,958` (`94.084%`) and `1,028,054 / 1,075,454` (`95.593%`) is `0.0682`, matching the `0.07` `At-risk newborn` standardized mean difference printed beside `Table 1`. Thus the complementary indicator (`None`, meaning neither preterm nor low birth weight, vs `At risk newborn`, the composite of preterm or low birth weight) was pasted across the `Preterm birth` and `Low birth weight` rows of `Propensity score matched cohort A`. Because `Table 3` preserves the correct `None` (`203,182`) and `At risk newborn` (`12,776`) stratification and reports consistent stratified hazard ratios (`1.06` vs `1.11`), this baseline-table transposition in `Table 1` reflects a table-assembly error rather than inversion of preterm coding inside the regression models.

A secondary arithmetic discrepancy appears in `Table 5` (`(//table-wrap)[5]`): in `Sibling cohort B`, unexposed `2,049` events over `303,650` person-years gives `6.7479` (`6.7` per `1,000` person-years, vs `6.9` printed) and exposed `1,391` events over `255,035` person-years gives `5.4542` (`5.5`, vs `5.7` printed), whereas `Sibling cohort A` (`6.6` and `4.9`) and `Sibling cohort C` (`7.0` and `4.8`) match exact `1000 * events / person_years`.

## Falsification Checks & Alternative Explanations

Four alternative hypotheses were tested against the full text and excluded:

1. Alternative preterm definition in Matched Cohort A: Neither gestational age nor birth-weight threshold shifts can produce `203,182` preterm births inside `215,958` births from a cohort with `5.0%` preterm rate (`10,817`), and the exact match to `Table 3` `None` (`203,182`) confirms the binary composite transposition.
2. `Table 4` Common vs Severe denominators: `Table 4` uses `1,074,100` and `215,640` for `Common neuropsychiatric disorder` versus `1,040,160` and `208,878` for `Severe neuropsychiatric disorder` (below `1,075,454` and `215,958`). Subtracting the opposite outcome counts reconciles every denominator exactly (`1,075,454 - 1,354 = 1,074,100`; `215,958 - 318 = 215,640`; `1,075,454 - 35,294 = 1,040,160`; `215,958 - 7,080 = 208,878`), and events sum identically to `Table 2` (`35,294 + 1,354 = 36,648`; `7,080 + 318 = 7,398`).
3. `P007` exclusion counts: Individual child exclusion counts sum to `123,085`, leaving `3,128,509` versus stated `3,128,571` (`+62`), consistent with `62` children meeting more than one exclusion criterion when counts are tallied non-exclusively; mother exclusions (`2,369,322 - 69,646 = 2,299,676` vs `2,299,664`) differ by `12` mothers.
4. `P051` Discussion numbers (`HR 1.06 (1.04 to 1.09)`, `16%` severe vs `3%` common) and `P019` label (`"full matched cohort"`): Because `P051` opens with the `3,128,571` cohort (`216,012` exposed), those estimates may reflect `Tables S15` and `S18` (full unmatched cohort) rather than Matched Cohort A (`Tables 2` and `4`: `1.07`/`1.08`, `1.30`, `1.07`); verifying them requires the inaccessible `Web appendix`.

## Limitations & Scope of Verdict

National Health Insurance Service individual-level records in South Korea are restricted to study investigators, and the BMJ `Web appendix` (`kanj077664.ww.pdf`) could not be retrieved cleanly because PMC served an anti-bot challenge page (`1,817` bytes) and the publisher returned HTTP `403`. All findings in this bundle therefore rest strictly on deterministic checks within the canonical JATS XML. Within that verified boundary, `Table 1` `Propensity score matched cohort A` preterm birth and exposed low-birth-weight entries violate superset bounds (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), while `Table 5` `Sibling cohort B` incidence rates (`6.7` vs `6.9` and `5.5` vs `5.7`) exhibit minor secondary arithmetic drift and the main Cox regression models in `Tables 2` through `4` retain consistent stratification in `Table 3`.

## License & AI-Assistance Disclosure

Audit prose (`report.md`), canonical source snapshots (`source_snapshot.json`), proof records (`proof.json`), and vector diagrams (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Repository verification kernels and deterministic test scripts run under `Apache-2.0`. Because Kang et al. (2024, BMJ, DOI `10.1136/bmj-2023-077664`) is published under `CC BY-NC 4.0`, no third-party data tables or supplementary PDF files are redistributed in `data/` or `sources/`. Computational verification and report drafting were assisted by `antigravity-hourly`, with every XPath anchor and arithmetic bound verified deterministically against canonical JATS XML.
