# Audit Report: prec-pmc13369167

Verdict: `FINDING_CONFIRMED` (`UNDISCLOSED_FUNDING_OR_COI`; secondary clean check `REPRODUCED_CLEAN` on `NCT05278975`).

## Target Work & Canonical Source Anchors

Target article: Victoria Gibson et al., "Preclinical characterization and phase 1 clinical testing of targeting mitochondrial peroxiredoxin 3 in cancer," Nature Communications (2026), ISSN 2041-1723, DOI `10.1038/s41467-026-75153-y`, PMCID `PMC13369167`, PMID `42448681`. Editorial timeline extracted from the canonical JATS XML: received 2025-06-01, accepted 2026-06-24, published online 2026-07-14 (388 days received to accepted). No handling editor appears in the JATS `<contrib-group>` metadata, so `work_meta.editors` is empty. The MITOPE clinical trial cited in the article is registered as `NCT05278975` and sponsored by RS Oncology LLC.

Five canonical records are pinned by SHA-256 in `source_snapshot.json`:

- Target JATS XML (`pmc_pmc13369167`): `PMC13369167`, SHA-256 `3193e6cbc3a9fb76c0dac1a6815e79a69f20e0c85c5a089b93aaaba1a0b32eb1`.
- Comparator JATS XML (`pmc_pmc11790930`): `PMC11790930`, British Journal of Cancer, DOI `10.1038/s41416-024-02901-6`, epub 2024-12-05 (print 2025-02-24), SHA-256 `ef3ee65b06eab4fb85cc3f72fe3358899f2a83474faa1723ec517d83bd441163`.
- Comparator JATS XML (`pmc_pmc10844302`): `PMC10844302`, British Journal of Cancer, DOI `10.1038/s41416-023-02542-1`, epub 2023-12-21 (print 2024-02-24), SHA-256 `88e9e4eb42a34033372b4fb408196b858874ff25ded56851499dae50cb04a02f`.
- Comparator JATS XML (`pmc_pmc12648153`): `PMC12648153`, Cancer Research Communications, DOI `10.1158/2767-9764.CRC-25-0359`, epub 2025-11-26, SHA-256 `4ba53dd573a728d19df78ed81a28ff1980825864d33acc6a5d9467a834baa5c9`.
- ClinicalTrials.gov APIv2 JSON (`ctgov_nct05278975`): `NCT05278975`, SHA-256 `99a8dd8be036e9eef7b5e8926d14baaab814884d1358ff8da862d2d668180edc`.

In the local catalog priority profile (`priority_profile.json`), `prec-pmc13369167` carries `same_journal` links to ten prior confirmed findings in Nature Communications (`appl-pmc7360574`, `appl-pmc8333364`, `clin-pmc10984970`, `clin-pmc6898227`, `ml-pmc12644763`, `ml-pmc9249733`, `prec-pmc12749186`, `prec-pmc6555800`, `prec-pmc8901805`, and `prec-pmc9156717`). Those prior findings covered statistical arithmetic, contingency margins, subset dependence, data leakage, NHST drift, claim consistency, and registered-endpoint divergence rather than `UNDISCLOSED_FUNDING_OR_COI`. This audit found no confirmed statistical, contingency, or primary-endpoint discrepancy in the accessible JATS XML and instead documents a different discrepancy class grounded in cross-paper ORCID matching.

## Audited Claims & Verbatim Quotes

In `PMC13369167` (`/pmc-articleset/article/back/notes[5]`), the complete competing-interests statement reads:

> "Competing interests T.M., B.C., G.N.N., and D.A.F. are paid consultants and B.C. and N.H.H. are equity holders in RS Oncology, LLC. K.G.B. has received consultancy fees and institutional funding for research from RS Oncology. B.C. is an inventor on a patent (WO2020142782A1) submitted by RS Oncology, University of Vermont, and Wake Forest University Health Sciences that covers use of an intact thiostrepton formulation for the treatment of cancer. The remaining authors declare no competing interests."

The final sentence, "The remaining authors declare no competing interests.", covers joint supervising and corresponding author James Spicer (`0000-0003-3732-8491`), co-author Simon Lord (`0000-0001-7946-5609`), and co-author Fiona Thistlethwaite (`0000-0002-4832-7008`). None of these three authors is named anywhere in the competing-interests section, and the Funding note cites only Experimental Cancer Medicine Centre awards for `(JS)` without mentioning RS Oncology payments or trial reimbursements to any of the three.

By contrast, three canonical comparator XML records list the exact same ORCIDs with explicit RS Oncology disclosures:

- `PMC11790930` (James Spicer, `0000-0003-3732-8491`, epub 2024-12-05, six months before `PMC13369167` submission): "Prof Spicer has consulting compensation to author’s employer from AZ, BMS, GSK & RS Oncology; Advisory Board fees." Immediately afterward, the same statement adds: "He has received reimbursements for treatment of trial patients from Achilles, BergenBio, BMS, Gilead, IO Biotech, Iovance, MSD, Roche, RS Oncology, Starpharma & Trizell."
- `PMC10844302` (Simon Lord, `0000-0001-7946-5609`, epub 2023-12-21, 17 months before submission): "My institution has received funding for clinical trials for which I am chief investigator or principal investigator from Cancer Research UK, Boehringer Ingelheim, Piqur Therapeutics, AstraZeneca, Carrick Therapeutics, Sanofi, Merck KGaA, Synthon, Roche, Exscientia, BioInvent, RS Oncology."
- `PMC12648153` (Fiona Thistlethwaite, `0000-0002-4832-7008`, epub 2025-11-26, during `PMC13369167` peer review): "F. Thistlethwaite reports other support from Genmab and grants from Cancer Research UK and National Institutes for Health Research during the conduct of the study, as well as other support from Achilles, Adaptimmune, Agalimmune, Amgen, Biontech, Bristol Myers Squibb, Chugai Pharmaceutical, Corbus, Crescendo Biologics, GSK, Immunocore, Incyte, Iovance, Janssen, Kymab/Sanofi, Leucid, Moderna, Novalgen, Nucana, Oxford Vacmedix, Roche, RS Oncology, Seagen, Takeda, UCB, Zymeworks, Byondis BV, personal fees and other support from CytomX, Grey Wolf Therapeutics, and T-Knife, and personal fees from Immatics outside the submitted work."

For trial-registry comparison, `PMC13369167` states: "No DLTs were observed among the seven patients treated at the 90 mg dose level." and "Related trial information can be found at clinicaltrials.gov where the trial is registered as NCT05278975. The complete trial protocol can be found in the supplemental information. The phase 1 portion of the trial has ended."

## Deterministic Forensic Verification

Three `funding_coi` kernel checks executed in `cross_paper_orcid_coi_contradiction` mode return `UNDISCLOSED_FUNDING_OR_COI` (`feasible: false`):

- `chk_coi_spicer_pmc11790930`: anchors the blanket no-COI quote in `PMC13369167` (`no_coi_quote_anchored: true`), confirms ORCID `0000-0003-3732-8491` appears in both XML documents, and verifies the verbatim RS Oncology disclosure quote in `PMC11790930` (`comparator_orcid_coi_verified: true`).
- `chk_coi_lord_pmc10844302`: anchors the blanket no-COI quote in `PMC13369167`, confirms ORCID `0000-0001-7946-5609` in both XML documents, and verifies the verbatim RS Oncology institutional trial-funding quote in `PMC10844302`.
- `chk_coi_thistlethwaite_pmc12648153`: anchors the blanket no-COI quote in `PMC13369167`, confirms ORCID `0000-0002-4832-7008` in both XML documents, and verifies the verbatim RS Oncology support quote in `PMC12648153`.

One `registry_diff` kernel check (`chk_registry_nct05278975`) returns `REPRODUCED_CLEAN` (`feasible: true`). Primary outcomes registered on `NCT05278975` (Dose-limiting Toxicity, Frequency and Severity of Adverse Events, Dose Finding) and the 21-day Cycle 1 DLT timeframe match the published Phase 1 report (token overlap `0.5`). Although total Phase 1/2 enrollment on ClinicalTrials.gov is 50 versus 15 treated in Phase 1 (ratio `0.3`), the manuscript discloses that it reports only the completed Phase 1 portion of the Phase 1/2 study.

![Cross-paper ORCID competing-interest disclosure timeline](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The diagram in `diagrams/mechanism.svg` maps the chronological alignment between the three comparator disclosures and the `PMC13369167` submission and peer-review window (2025-06-01 to 2026-06-24). Under a consistent disclosure policy matching the internal benchmark set by `K.G.B.` (who disclosed consultancy fees and institutional research funding from RS Oncology inside `PMC13369167`), the competing-interests section would have listed at least the institutional RS Oncology relationships for `J.S.`, `S.L.`, and `F.T.` rather than sweeping all three into the statement that the remaining authors declare no competing interests.

Additional corroborating records located during screening (not added as separate kernel checks) show consistency across venues. In `PMC11647204` (Clinical Cancer Research, epub 2024-10-18), `J. Spicer` (`0000-0003-3732-8491`) disclosed grants from RS Oncology during the conduct of the study. In `PMC12577686` (Science Advances, published 2025-10-31 while `PMC13369167` was under review), senior corresponding author Brian Cunniff (`0000-0002-6035-2134`) is described as Chief Science Officer with equity interest in RS Oncology and inventor on patent applications `WO2023158679A3`, `WO2024173644A2`, and `WO2025038747A1`, whereas `PMC13369167` lists `B.C.` as a paid consultant, equity holder, and inventor on `WO2020142782A1`.

## Falsification Checks & Alternative Explanations

Four falsification checks were applied before assigning `UNDISCLOSED_FUNDING_OR_COI`:

1. Internal benchmark check on institutional funding: one possible alternative explanation is that institutional clinical-trial funding or employer-directed consulting compensation was viewed as exempt from competing-interest reporting. That hypothesis is contradicted by `PMC13369167` itself, where `K.G.B.` explicitly disclosed "consultancy fees and institutional funding for research from RS Oncology."
2. Full-text search of `PMC13369167`: searching the entire XML for `Spicer`, `Lord`, `Thistlethwaite`, `J.S.`, `S.L.`, `F.T.`, `(JS)`, `(SL)`, and `(FT)` confirmed that none of these three authors has an RS Oncology relationship disclosed in the Funding, Acknowledgements, or Competing interests sections. Note that `PMC13369167` does disclose RS Oncology LLC as the study sponsor and funder of the MITOPE trial in the Funding section and lists `RS Oncology LLC, Cambridge MA` in `<funding-group>`.
3. Temporal window check: `PMC10844302` (2023-12-21), `PMC11790930` (2024-12-05), and `PMC12648153` (2025-11-26) all fall within roughly 18 months before submission or inside the peer-review window of `PMC13369167` (received 2025-06-01, accepted 2026-06-24). It remains possible that an individual relationship concluded prior to submission, or that a publisher copyediting omission removed individual lines; neither alternative changes the observable discrepancy between the blanket sentence and the contemporaneous canonical XML records.
4. Statistical and secondary prose sanity checks: exhaustive 2x2 Fisher's exact scanning for `N = 22` confirmed exact integer tables matching the reported `BAP1` (`p = 0.0124`; for example `[[11, 0], [5, 6]]`, `p = 0.012384`) and `SETD2` (`p = 0.03`; for example `[[9, 2], [3, 8]]`, `p = 0.029973`) values. All reported Phase 1 TEAE percentages match `k/15` or `k/7`. Minor descriptive observations recorded outside the confirmed verdict include `RECIST v1.1` (registry) versus `mRECIST1.1` (paper) for secondary ORR, `41 days` versus `after 5 weeks` in the xenograft Methods paragraph, `Students t-test` in the Fig. 3F caption versus `Wilcoxon signed-rank test` in Statistical analysis, the `WRS` sign formula relative to `R with Robust Z-score < 0`, a `RSO-Glo` spelling error, and `2ΔCt` missing formatting in qRT-PCR Methods.

## Limitations & Scope of Verdict

This audit establishes an observable documentary contradiction between the blanket sentence "The remaining authors declare no competing interests." in `PMC13369167` and contemporaneous RS Oncology disclosures tied to the same ORCIDs in three canonical Europe PMC XML records. It makes no claim regarding author state of mind, whether any individual payment was personally retained versus institutionally administered, or whether the scientific results of the preclinical or Phase 1 experiments were affected. At audit time, the four supplementary files linked from `PMC13369167` (`MOESM1` through `MOESM4_ESM.xlsx`) returned HTTP 503 (`Backend is unhealthy`) from Springer static content, timed out from Europe PMC, and returned HTML redirects from PMC binary URLs, so raw spreadsheets, the trial protocol PDF, the Reporting Summary, and the Transparent Peer Review file could not be inspected.

## License & AI-Assistance Disclosure

Audit records, structured proof payloads, prose reports, and SVG diagrams in this bundle are dedicated to the public domain under `CC0-1.0`. Any verification, rendering, or reproduction scripts in the repository are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance using the `antigravity-hourly` automated workflow and verified deterministically against canonical public records via the repository kernel checks.
