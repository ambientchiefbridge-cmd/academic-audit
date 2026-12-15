# Audit Report: Challenges in ensuring global access to COVID-19 vaccines: production, affordability, allocation, and deployment

- Work ID: `nutr-pmc7906643`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00306-8`
- PMCID: `PMC7906643`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines Wouters et al. (2021), a Health Policy analysis of COVID-19 vaccine development, production, affordability, global allocation, and deployment published in The Lancet. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7906643`, PMCID PMC7906643), recorded with its SHA-256 digest in `source_snapshot.json`.

The article synthesises public funding commitments and product characteristics for 26 leading vaccine candidates as of Feb 3, 2021 (Table 1 and Figure 2), global vaccine pricing from the 2018 WHO Global Vaccine Market Report (Figure 3), and original survey data on vaccine acceptance across 32 countries (`n=26 758`, Figure 4).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact verbatim passages in `PMC7906643_fullText.xml`. First, Section `cesec20` reports `289` experimental COVID-19 vaccines in development as of Feb 3, 2021, of which `66` were in clinical testing. Second, the same sentence specifies `20` candidates in phase 3 out of the `66` in clinical testing. Third, Section `cesec90` reports that as of 2018, `74` of `194` WHO member states had no adult vaccination programme for any disease. Fourth, Table 1 (`tbl1`) lists `26` leading vaccine candidates (`16` with quantified public and non-profit funding in USD and `10` marked `Unknown`), while Section `cesec20` summarises total public and non-profit commitments as `approximately $10 billion`, with the top five recipients each receiving `$957 million` to `$2·1 billion`.

## Deterministic Forensic Verification

1. `chk-vaccine-pipeline-counts` (`contingency`): **REPRODUCED_CLEAN**. Clinical (`66`) and preclinical (`223`) vaccine candidates conserve the `289` experimental candidates in development.
2. `chk-phase3-clinical-subset` (`contingency`): **REPRODUCED_CLEAN**. Phase 3 candidates (`20`) plus earlier-phase clinical candidates (`46`) conserve the `66` candidates in clinical testing.
3. `chk-who-adult-vax-programmes` (`contingency`): **REPRODUCED_CLEAN**. Member states without an adult vaccination programme (`74`) plus those with a programme (`120`) conserve the `194` WHO member states.
4. `chk-t1-candidate-funding-count` (`supplement_conservation`): **REPRODUCED_CLEAN**. Table 1 accounts for all `26` leading vaccine candidates (`16` with quantified USD totals and `10` marked `Unknown`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 funding arithmetic was recomputed directly from the 16 quantified USD entries: `$2,100M` (Sanofi/GSK) + `$2,100M` (Novavax) + `$1,700M` (AstraZeneca/Oxford) + `$1,500M` (Johnson & Johnson) + `$957M` (Moderna) + `$445M` (BioNTech/Pfizer) + `$430M` (Clover/Dynavax) + `$348M` (CureVac) + `$142M` (Sinopharm Wuhan) + `$137M` (Medicago) + `$107M` (Inovio) + `$15M` (Covaxx) + `$14M` (SK Biosciences) + `$9M` (Biological E) + `$4M` (University of Hong Kong) + `$3M` (CAMS/IMB) = `$10,011 million` (`$10.011 billion`), which matches the text statement of `approximately $10 billion` within `0.11%`. The top five rows span `$957 million` (Moderna) to `$2.1 billion` (Sanofi/GSK and Novavax), matching the text summary verbatim. In addition, all five stated median-IQR vaccine prices in Section `cesec30` (`$0.57 [0.16-1.90]`, `$0.80 [0.16-2.80]`, `$3.50 [0.87-13.0]`, `$5.30 [0.79-18.30]`, `$16.3 [6.5-22.0]`) are ordered with the median strictly inside each IQR.

## Falsification Checks & Alternative Explanations

Because this Health Policy paper reports descriptive counts, policy funding totals, WHO market IQRs, and country-level survey percentages rather than regression models, hypothesis tests, or clinical trial effect ratios, no p-value or ratio-CI tests apply. Production-target counts in Section `cesec20` (`9` developers at `<=700 million` doses plus `10` developers at `>=1 billion` doses = `19` developers) are consistent with a subset of the `26` candidates for which 2021 capacity projections were available.

## Limitations & Scope of Verdict

This audit is restricted to deterministic count conservation and Table 1 funding arithmetic in `PMC7906643_fullText.xml`. Individual press-release and regulatory-filing sources in online appendix 2, figure-embedded dashboard cells in Figure 2, and country-level survey denominators behind Figure 4 (`n=26 758`) are not tabulated in the JATS XML and were not verified from external files. Within this scope, all four counted checks support the verdict `REPRODUCED_CLEAN`.
