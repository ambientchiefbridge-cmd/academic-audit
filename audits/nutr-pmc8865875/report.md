# Audit Report: Vaccine apartheid: global cooperation and equity

- Work ID: `nutr-pmc8865875`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00328-2`
- PMCID: `PMC8865875`
- PMID: `35218695`
- Journal: Lancet (London, England) (ISSN `0140-6736` print, `1474-547X` electronic)

## Target Work & Canonical Source Anchors

The target paper is a non-empirical policy Comment (`article-type="discussion"`, subject `Comment`) by Simar Singh Bajaj (ORCID `0000-0002-8498-9674`), Lwando Maki, and Fatima Cody Stanford (ORCID `0000-0003-4616-533X`), published electronically on February 23, 2022 and in print in Volume 399, Issue 10334, pages 1452 to 1453 (April 16-22, 2022). It comprises four main body paragraphs advocating passage of the World Trade Organization (WTO) Trade-Related Aspects of Intellectual Property Rights (TRIPS) waiver to scale COVID-19 mRNA vaccine production in low-income countries (LICs). Automated precheck confirms zero quantitative tables (`tables=0`), zero null hypothesis significance tests (`nhst_scanned=0`), zero clinical trial registry identifiers (`ncts=0`), zero JATS funding-group elements (`funding_groups=0`), zero listed handling editors (`editors=0`), zero synthetic-data indicators, and one non-data figure (`fx1_lrg.jpg`, a licensed Getty editorial photograph of vaccine vials).

Canonical sources verified in `source_snapshot.json` are:

- `pmc_pmc8865875` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8865875&retmode=xml` (SHA-256: `fb41340fb9c8026e1ae98def64b3cc43694973a96b7ee9e8d203d5ce13c36af9`)
- `oa_ref4_hassan` (`openalex_canonical_json`, DOI `10.1136/bmj.n3074`, SHA-256: `959fbc1c540fbaaec5fb763c96161612c5c7cc26ad18b795f14e2bad4dffb990`)
- `oa_ref5_chagla` (`openalex_canonical_json`, DOI `10.1038/s41591-021-01494-4`, SHA-256: `0ba584ae58576a600a0ca37aef84c130c69eacd37b7492ec897f5d9efc974494`)
- `oa_ref6_rulli` (`openalex_canonical_json`, DOI `10.1136/medethics-2013-101643`, SHA-256: `ff86e3457523d2daec6fb771ea57f3679d2db6a089973e48ca08d068da4a007f`)
- `oa_ref9_pai` (`openalex_canonical_json`, DOI `10.1126/science.abn3081`, SHA-256: `9d78e77f377b3f9d1b2d995825a0a11329f7eae27aa758b090cb68c99963b800`)
- `oa_ref10_hassan` (`openalex_canonical_json`, DOI `10.1136/bmj.n2027`, SHA-256: `46b6f75ba325b401f16e1527e851b8f40f2164c1a1a17c5bf3ca1ddb485f3d58`)
- `oa_ref18_alonge` (`openalex_canonical_json`, DOI `10.1186/s12889-020-09198-z`, SHA-256: `14e0aca7851bcba6682892d8abeaad94fae50cc7482c1d7afa029d58bbae591e`)

## Audited Claims & Verbatim Quotes

Eight deterministic checks were anchored directly against `pmc_pmc8865875` using exact JATS XPaths and whitespace-normalized verbatim passages:

1. Competing interests disclosure (`/pmc-articleset/article/body/sec`): "We declare no competing interests."
2. Core WTO TRIPS waiver argument (`/pmc-articleset/article/body/p[4]`): "We suggest that an effective and sustainable approach must include passage of the Trade-Related Aspects of Intellectual Property Rights (TRIPS) waiver by the World Trade Organization (WTO) so that mRNA vaccine production in particular can be intensified in LICs. First proposed in October, 2020, the TRIPS agreement waiver proposal would waive intellectual property protections for COVID-19 prevention, containment, and treatment technologies. 12"
3. Reference 4 (`/pmc-articleset/article/back/ref-list/ref[4]`): "4 Hassan F London L Gonsalves G Unequal global vaccine coverage is at the heart of the current covid-19 crisis BMJ 375 2021 n3074 10.1136/bmj.n3074 34903557"
4. Reference 5 (`/pmc-articleset/article/back/ref-list/ref[5]`): "5 Chagla Z Pai M COVID-19 boosters in rich nations will delay vaccines for all Nat Med 27 2021 1659 1660 34465921 10.1038/s41591-021-01494-4"
5. Reference 6 (`/pmc-articleset/article/back/ref-list/ref[6]`): "6 Rulli T Millum J Rescuing the duty to rescue J Med Ethics 42 2016 260 264 24790055 10.1136/medethics-2013-101643"
6. Reference 9 (`/pmc-articleset/article/back/ref-list/ref[9]`): "9 Pai M Olatunbosun-Alakija A Vax the world Science 374 2021 1031 10.1126/science.abn3081 34822275"
7. Reference 10 (`/pmc-articleset/article/back/ref-list/ref[10]`): "10 Hassan F Yamey G Abbasi K Profiteering from vaccine inequity: a crime against humanity? BMJ 374 2021 n2027 10.1136/bmj.n2027 34400410"
8. Reference 18 (`/pmc-articleset/article/back/ref-list/ref[18]`): "18 Alonge O What can over 30 years of efforts to eradicate polio teach us about global health? BMC Public Health 20 2020 1177 10.1186/s12889-020-09198-z PMC7419726 32787897"

## Deterministic Forensic Verification

All eight kernel checks in `proof.json` executed cleanly and returned `REPRODUCED_CLEAN`. In `chk_coi_intra_xml` (`funding_coi`, mode `intra_xml_industry_funder_omission`), the kernel confirmed the verbatim competing-interests anchor while finding zero JATS `funding-group` elements and zero undeclared corporate funders inside the XML. In `chk_llm_prompt_residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`), full-text screening of `PMC8865875_fullText.xml` recorded zero unquoted conversational AI assistant boilerplate or refusal hits (`total_pattern_hits = 0`).

Across `citation_forensics`, all six OpenAlex-indexed DOIs (`chk_ref4_bmj_n3074`, `chk_ref5_natmed_boosters`, `chk_ref6_jme_rescue`, `chk_ref9_science_vax`, `chk_ref10_bmj_n2027`, and `chk_ref18_polio_eradication`) resolved cleanly to `W4200104140`, `W3198489338`, `W2152338382`, `W3217110457`, `W3193540915`, and `W3048543901`, each achieving title Jaccard similarity `1.0` and `is_retracted` equal to `None`. Live PubMed `esummary` queries across all six cited PMIDs (`34903557`, `34465921`, `24790055`, `34822275`, `34400410`, `32787897`) also confirmed zero retraction notices. Screening of 18 open-access PMC articles published between 2021 and 2023 by co-authors Stanford and Bajaj revealed zero six-word text overlap (`ov6 = 0`) against `PMC8865875`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because a four-paragraph policy Comment contains no primary cohort counts, contingency tables, or regression models, counterfactual verification asks which observable failure modes could invalidate a `REPRODUCED_CLEAN` finding here. First, if any cited DOI resolved to an unrelated article (title Jaccard below `0.10`), disjoint author surnames, or a prior retraction notice, `citation_forensics` would trigger `PHANTOM_OR_MISMATCHED_CITATION` or `UNDISCLOSED_RETRACTED_CITATION_DEPENDENCY`. Second, if body text outside quotation marks contained unedited LLM refusal or drafting strings, `llm_prompt_residue` would flag `LLM_GENERATION_RESIDUE_ARTIFACT`. Third, if intra-XML funding metadata or intervention-linked CMS Open Payments conflicted with `"We declare no competing interests."`, `funding_coi` would flag `UNDISCLOSED_FUNDING_OR_COI`. None of those conditions held. For Reference 9, the hyphenated surname `"Olatunbosun-Alakija"` normalized to terminal token `"alakija"` in `citation_forensics`, while co-author `"pai"` and full title overlap (`1.0`) independently anchored identity matching.

## Falsification Checks & Alternative Explanations

Four potential ambiguities were tested against external canonical records and ruled out as benign explanations rather than defects:

1. Reference 3 OpenAlex/Crossref HTTP 404 (`10.1126/science.abk0638`): Automated lookups failed in OpenAlex, Crossref, and DataCite because Science News journalism entries intermittently lack deposited Crossref records. Secondary web search confirmed Jon Cohen's June 18, 2021 interview ("I'm still feeling that we're failing": exasperated WHO leader speaks out about vaccine inequity, Science Vol. 372, Issue 6549, pp. 1376-1377) is authentic.
2. Reference 6 publication year difference (`2016` vs OpenAlex `2014`): `PMC8865875` cites Volume 42 (2016), pages 260-264 of the Journal of Medical Ethics (`10.1136/medethics-2013-101643`), whereas OpenAlex indexes the 2014 online-first epub year. External verification also confirmed the verbatim institutional duty-to-rescue quotation attributed to Rulli and Millum.
3. Non-DOI policy and news statistics: Live fetches of WHO Reference 2 (Oct 29, 2021) and WHO Reference 15 (Feb 18, 2022) verified exact figures (`133` vs `4` doses per 100 people; first six African mRNA hub recipients `Egypt, Kenya, Nigeria, Senegal, South Africa and Tunisia`). External corroboration also matched Reference 1 (COVAX 2 billion 2021 target), Reference 7 (US `1.2 billion` pledge and over `400 million` shipped by early 2022), Reference 8 (UK `100 million` pledge), Reference 11 (Gomberg 2002), Reference 13 (January 2022 WTO ministerial TRIPS discussion), and Reference 16 (May 5, 2021 BIO statement).
4. CMS Open Payments context for NPI `1598905226` (Fatima Cody Stanford): Live queries across program years 2019 through 2022 identified `$50,082.75` in pre-publication general payments between February 23, 2019 and February 23, 2022 from `Novo Nordisk Inc` (`$27,002.65`, obesity/Wegovy), `Currax Pharmaceuticals LLC` (`$10,500.00`, Contrave), `Zimmer Biomet Holdings, Inc.` (`$4,330.10`, orthopedic surgical portfolio), `Boehringer Ingelheim Pharmaceuticals, Inc.` (`$4,200.00`), `Eli Lilly and Company` (`$2,250.00`), and `Rhythm Pharmaceuticals, Inc.` (`$1,800.00`), alongside additional post-publication 2022 consulting payments (`$30,688.11` Novo Nordisk, `$16,320.24` Eli Lilly, `$2,025.00` Boehringer Ingelheim, `$1,800.00` Currax). None of these firms manufactures COVID-19 vaccines (`$0` from Pfizer, Moderna, Janssen, or AstraZeneca), no listed drug or device appears in `PMC8865875`, and the Comment explicitly argues against pharmaceutical industry opposition to a WTO TRIPS waiver. Under `funding_coi` intervention-linkage requirements and ICMJE topic-relevance rules, no product-linked competing interest contradicts the declaration.

## Limitations & Scope of Verdict

This audit establishes only that all verifiable bibliographic DOIs, PubMed retraction screens, intra-XML COI fields, and LLM prompt-residue checks on `PMC8865875` reproduce cleanly without discrepancy. Because `PMC8865875` is a four-paragraph perspective Comment lacking empirical datasets, clinical trial endpoints, or statistical tables, `REPRODUCED_CLEAN` does not evaluate causal policy claims regarding the WTO TRIPS waiver. One earlier non-DOI external check (`PMC7419726` XML for Reference 18) and the 2019-2022 CMS Open Payments API snapshots were inspected locally outside `source_snapshot.json` and documented here for transparency without altering the eight kernel checks.

## Audit Attribution & License

Audited by `antigravity-hourly` on December 18, 2026 (`America/Chicago`). Audit data, `proof.json`, `manifest.json`, and this report are dedicated under `CC0-1.0`; verification kernel scripts and build tooling remain licensed under `Apache-2.0`.
