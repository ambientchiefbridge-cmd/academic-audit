# Audit Report: Prevalence of SARS-CoV-2 in Spain (ENE-COVID): a nationwide, population-based seroepidemiological study

- Work ID: `nutr-pmc7336131`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31483-5`
- PMCID: `PMC7336131`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates Pollán et al. (2020), the first-wave report of the ENE-COVID nationwide population-based SARS-CoV-2 seroprevalence survey in Spain published in The Lancet. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7336131`, PMCID PMC7336131), recorded with its SHA-256 digest in `source_snapshot.json`.

Between April 27 and May 11, 2020, 35,883 households were sampled across all 50 Spanish provinces and two autonomous cities using stratified two-stage sampling, yielding 95,699 eligible individuals. Of these, 61,075 received a point-of-care IgG antibody test and 51,958 also donated venous blood for a chemiluminescent microparticle immunoassay. Seroprevalence estimates and 95% confidence intervals were weighted for sampling design and non-response and computed via logit transformation in Stata 16.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact verbatim passages in `PMC7336131_fullText.xml`. First, the Results text states that among `95 699` eligible individuals, `14 405` could not be contacted, `14 489` declined to participate, and `66 805` participated. Second, Table 1 reports overall counts (`61 075` point-of-care; `51 958` immunoassay) alongside sex counts (`31 726` female and `29 349` male for point-of-care; `27 141` female and `24 817` male for immunoassay). Third, Table 2 partitions participants by COVID-19 symptom status (`40 325` asymptomatic, `12 399` paucisymptomatic, `8351` symptomatic for point-of-care; `34 016`, `10 669`, and `7273` for immunoassay). Fourth, Table 1 reports `25 759` active workers in the point-of-care column followed by nine occupation-sector rows (`11 899`, `1640`, `800`, `643`, `804`, `1109`, `1016`, `403`, and `7444`), with footnote `†` noting one missing sector. Fifth, Table 3 reports an overall relative sensitivity of `79·6% (77·1-81·8)` for the point-of-care test using the immunoassay as an alloyed reference.

## Deterministic Forensic Verification

1. `chk-flowchart-eligible` (`contingency`): **REPRODUCED_CLEAN**. The three mutually exclusive eligibility branches (`14,405 + 14,489 + 66,805`) sum exactly to `95,699`, and the resulting participation proportions (`61,075 / 95,699 = 63.82%` and `61,075 / 81,294 = 75.13%`) match the printed `63.8%` and `75.1%`.
2. `chk-t1-sex-counts` (`contingency`): **REPRODUCED_CLEAN**. Male and female counts sum exactly to `61,075` for the point-of-care test (`31,726 + 29,349`) and `51,958` for the immunoassay (`27,141 + 24,817`).
3. `chk-t2-symptom-counts` (`contingency`): **REPRODUCED_CLEAN**. The three symptom strata sum exactly to `61,075` (`40,325 + 12,399 + 8,351`) and `51,958` (`34,016 + 10,669 + 7,273`).
4. `chk-t1-sector-conservation` (`supplement_conservation`): **REPRODUCED_CLEAN**. Summing the nine occupation sectors yields `25,758`, which plus the `1` disclosed missing sector equals `25,759` active workers.
5. `chk-t3-rel-sens-ci` (`regression_consistency`): **REPRODUCED_CLEAN**. The printed overall relative sensitivity (`79.6%`) sits inside its non-inverted 95% confidence interval (`77.1%` to `81.8%`), with logit-scale midpoint `79.56%`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every demographic and clinical table partition in Tables 1 and 2 was checked against the overall sample denominators (`61,075` and `51,958`). Age groups (`11,422 + 8,469 + 14,532 + 15,094 + 11,558 = 61,075`), household size (`4,863 + 14,042 + 38,964 + 3,206 = 61,075`), census-tract income (`2,865 + 13,278 + 15,356 + 14,074 + 12,183 + 3,319 = 61,075`), and municipality size (`18,530 + 18,547 + 12,940 + 11,058 = 61,075`) all conserve `61,075` exactly, and their immunoassay counterparts conserve `51,958` exactly. Because design-weighted prevalences depend on post-stratification weights that are not printed at the individual level, the logit-transformed confidence intervals across Tables 1-3 were audited for bound ordering and logit-midpoint consistency (`abs(p_mid - p) <= 0.25` percentage points across all intervals); zero inversions or drift anomalies occurred.

## Falsification Checks & Alternative Explanations

Subgroups in Tables 1 and 2 whose counts sum below `61,075` or `51,958` were checked against table footnotes and design criteria: nationality (`60,501` point-of-care, `51,698` immunoassay) reflects missing nationality responses; occupation (`51,522` point-of-care) is restricted by footnote `*` to participants aged 17 years or older; occupation sector (`25,758` point-of-care, `23,762` immunoassay) is restricted by footnote `†` to active workers during lockdown with one undisclosed sector in both test columns (`25,759 - 1` and `23,763 - 1`); and small shortfalls in PCR status (`10` and `4`) and contact questions (`6` and `2`) reflect item non-response. The Lancet middle-dot decimal notation (`5·0%`) and space thousands separators (`61 075`) were parsed directly as `5.0%` and `61,075`.

## Limitations & Scope of Verdict

This audit covers deterministic arithmetic conservation and confidence interval structure across the JATS full-text XML (`PMC7336131_fullText.xml`). Survey microdata and province-specific post-stratification weights reside in the supplementary appendix or restricted survey files and were not re-weighted from participant-level records. All five counted checks and full-table logit-CI scans support the verdict `REPRODUCED_CLEAN`.
