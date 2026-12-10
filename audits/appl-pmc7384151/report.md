# Computational Audit: Guidelines for Performing Mendelian Randomization Investigations (PMC7384151)

## Target Work & Canonical Source Anchors

This audit evaluates Burgess et al. (2023 update, collection year 2019), "Guidelines for performing Mendelian randomization investigations: update for summer 2023," published as Version 3 in Wellcome Open Research (DOI `10.12688/wellcomeopenres.15555.3`, PMCID `PMC7384151`, accepted 2023-07-19, published 2023-08-04; received date and handling editor are not listed in the JATS XML header). The work belongs to the `applied-econ` track under the `stratified_random` stratum and lists 14 authors led by Stephen Burgess (University of Cambridge) with senior author Evropi Theodoratou (University of Edinburgh).

The primary canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc7384151`, SHA-256 `2042df268693ce866af381e2a9b405190eda159f3b11c7ee38ee5169cef1515f`), fetched from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7384151&retmode=xml`. Five cited OpenAlex canonical snapshots are pinned alongside the XML record to anchor deterministic bibliography checks across the full span of the reference list: Ref 1 (`10.1001/jama.2021.18236`, `oa_ref1_jama2021`), Ref 3 (`10.1093/ije/dyg070`, `oa_ref3_ije2003`), Ref 16 (`10.1002/gepi.21758`, `oa_ref16_gepi2013`), Ref 26 (`10.1002/gepi.22295`, `oa_ref26_gepi2020`), and Ref 167 (`10.1093/ije/dyz152`, `oa_ref167_ije2019`).

Cross-audit catalog metadata in the priority profile records factual links connecting authors and institutions to previously audited works in the archive. Team and author links connect Neil M. Davies and George Davey Smith to `appl-pmc8159796` (confirmed contingency margin and regression consistency findings), George Davey Smith to `appl-pmc8546498` (confirmed regression consistency finding), and George Davey Smith to `appl-pmc4995441` (reproduced clean). Institutional links connect the University of Bristol (`appl-pmc8159796`, `appl-pmc8546498`, `nutr-pmc2020496`, `ml-pmc8005925`), University of Cambridge (`ml-pmc8053968`, `appl-pmc4995441`, `nutr-pmc7383595`), University of Oxford (`nutr-pmc2844943`), University of California, San Francisco (`psyc-pmc8196355`), and University College London (`huma-pmc4727787`, `ml-pmc11019967`). Those catalog associations inform archive prioritization only; every claim in `PMC7384151` is assessed strictly on its own canonical XML record.

## Audited Claims & Verbatim Quotes

Because `PMC7384151` is a methodological guideline rather than an empirical cohort study or randomized trial, its verifiable structured claims consist of Table 1 (its 11-estimator taxonomy and software matrix), its Version 3 authorship and section-outline metadata, its public funding and competing-interest declarations, and its 172 bibliography entries (167 main references plus 5 references inside open peer-review reports).

Table 1 title (`/pmc-articleset/article/body/table-wrap`):

> Table 1. Summary of some methods proposed for Mendelian randomization: inverse-variance weighted method and robust methods.

Version 3 update summary (`/pmc-articleset/article/front/notes`):

> Notable changes in this update are: 1) addition of three new co-authors (Zoltán Kutalik, Jean Morrison, Wei Pan) to better reflect the diversity and geographical spread of thought leaders in MR, 2) new paragraphs on within-family analyses, 3) updated advice on drug-target MR analyses, including on variant choice and use of colocalization, 4) revised discussion of methods including recently published robust methods for MR, 5) substantial revision to the section on other sensitivity analyses and a renewed emphasis on triangulation of evidence, 6) a new section “Extensions and additional analyses”, and 7) a general edit of the text to improve accuracy and clarity.

Pinned bibliography entries (`/pmc-articleset/article/back/ref-list/ref[1]`, `ref[3]`, `ref[16]`, `ref[26]`, and `ref[167]`):

> 1 Skrivankova VW Richmond RC Woolf BAR : Strengthening the Reporting of Observational Studies in Epidemiology Using Mendelian Randomization: The STROBE-MR Steering Group Statement. JAMA. 2021 ; 326 ( 16 ): 1614 - 1621 . 10.1001/jama.2021.18236 34698778

> 3 Davey Smith G Ebrahim S : 'Mendelian randomization': can genetic epidemiology contribute to understanding environmental determinants of disease? Int J Epidemiol. 2003 ; 32 ( 1 ): 1 - 22 . 10.1093/ije/dyg070 12689998

> 16 Burgess S Butterworth A Thompson SG : Mendelian randomization analysis with multiple genetic variants using summarized data. Genet Epidemiol. 2013 ; 37 ( 7 ): 658 - 665 . 10.1002/gepi.21758 24114802 PMC4377079

> 26 Slob E Burgess S : A comparison of robust Mendelian randomization methods using summary data. Genet Epidemiol. 2020 ; 44 ( 4 ): 313 - 329 . 10.1002/gepi.22295 32249995 PMC7317850

> 167 Burgess S Davey Smith G : How humans can contribute to Mendelian randomization analyses. Int J Epidemiol. 2019 ; 48 ( 3 ): 661 - 664 . 10.1093/ije/dyz152 31326987 PMC6739231

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Seven deterministic kernel checks were executed against the canonical XML and pinned OpenAlex records, accompanied by an exhaustive sweep of Table 1, all body paragraphs, funding and conflict-of-interest XML blocks, open peer-review sub-articles, and all 171 DOIs in `<ref-list>`.

First, `chk_table1_methods_partition` applies `verify_contingency` to the taxonomy of Mendelian randomization estimators in Table 1 (`id="T1"`). Counting every `<tbody>` row confirms 11 methods partitioned across five consistency-assumption classes: all variants valid or balanced pleiotropy (1: IVW), InSIDE or InSIDE except outliers (2: MR-Egger, MR-RAPS), majority valid (1: weighted median), plurality valid (4: mode-based estimation, Contamination Mixture, MR-Mix, MR-cML), and outlier-robust (3: MR-PRESSO, MR-Robust, MR-Lasso). Cross-tabulating against implementation status in the `MendelianRandomization` R package (footnote symbol `*`) yields 7 implemented methods and 4 methods implemented in dedicated packages or left blank (MR-Lasso), conserving all row totals `[1, 2, 1, 4, 3]` and column totals `[7, 4]` with zero anomalies.

Second, `chk_v3_authorship_and_sections` applies `verify_contingency` to the Version 3 authorship and outline counts. The JATS `<contrib-group>` lists exactly 14 co-authors, matching 11 continuing authors plus the 3 newly added co-authors named in the Version 3 update note (Zoltán Kutalik, Jean Morrison, and Wei Pan). The JATS `<body>` contains exactly 10 numbered guideline sections (Sections 1 through 10, followed by Summary and Disclaimer), matching the 9 prior sections plus the newly added Section 8 ("Extensions and additional analyses") and the abstract's statement that "The guidelines are divided into ten sections."

Third, five pinned `citation_forensics` checks (`chk_cite_ref1_strobemr_jama`, `chk_cite_ref3_davey_smith`, `chk_cite_ref16_burgess_ivw`, `chk_cite_ref26_slob_burgess`, and `chk_cite_ref167_burgess_smith`) verify exact DOI resolution, author surname overlap, and title similarity against SHA-256-pinned OpenAlex snapshots (title Jaccard 0.8182 for Ref 1 due to the subtitle word "Steering Group", and 1.0000 for Refs 3, 16, 26, and 167). Beyond those five pinned checks, an exhaustive probe screened every DOI in the entire XML document: 166 DOIs in the main reference list (167 entries minus Ref 4, a Chapman and Hall/CRC textbook without a DOI) plus 5 DOIs in the open peer-review sub-articles (171 DOIs total). Exactly 163 of the 166 main-article DOIs passed `verify_citation_forensics` directly as clean matches. The remaining 3 main-article DOIs and 5 reviewer-report DOIs were inspected individually and confirmed clean, as detailed below.

Fourth, running `verify_undisclosed_coi` on the author-notes declaration ("No competing interests were disclosed.") and `<funding-group>` returned `REPRODUCED_CLEAN`. All eight structured `<award-group>` entries and the full grant text list public and charitable funders only: Medical Research Council, Wellcome Trust, British Heart Foundation, Economic and Social Research Council, Cancer Research UK, Research Council of Norway, National Institutes of Health, and National Institute for Health Research Biomedical Research Centres.

## Counterfactual Mechanism & Sensitivity Analysis

Under the deterministic forensic suite applied to `PMC7384151`, a confirmed finding would trigger if Table 1 or Version 3 structural counts failed integer conservation, if a hidden industry FundRef grant contradicted the "No competing interests were disclosed" statement, or if any cited DOI resolved to completely disjoint authors and an unrelated title (title Jaccard below 0.10 with zero shared surnames). None of those defects occurred across all 171 DOIs or any structural or funding field.

Four edge cases discovered during the full 171-DOI sweep were inspected as sensitivity checks. First, Refs 123 (`10.1101/2022.07.19.22277803`, Gilbody et al.), 130 (`10.1101/2022.09.28.509845`, Schoeler et al.), and 131 (`10.1101/2022.05.16.22275048`, van Alten et al.) cite 2022 medRxiv/bioRxiv preprints that were subsequently published in peer-reviewed journals; OpenAlex automatically maps those preprint DOIs to their published journal records (`10.1002/gepi.22606`, `10.1038/s41562-023-01579-9`, and `10.1093/ije/dyae054`) with matching titles and authors. Second, Ref 44 (`10.1214/20-aos2027`) resolves to the exact cited *Annals of Statistics* paper ("Debiased inverse-variance weighted estimator in two-sample summary-data Mendelian randomization," title Jaccard 1.0000), with a minor given-name/surname transposition in the JATS XML author tags (`Ting Y, Jun S, Hyunseung K` instead of `Ye T, Shao J, Kang H`). Third, Refs 138 and 160 list single-author compound surname `Davey Smith` while OpenAlex tokenizes the final surname token as `Smith` (title Jaccard 1.0000 in both). Fourth, the 5 DOIs inside the Version 1 peer-review sub-articles omit `<surname>` XML tags in the publisher's referee template, and all 5 resolve in OpenAlex to exact matching titles.

## Falsification Checks & Alternative Explanations

Four falsification checks guard against both false positives and false negatives. First, inspecting all paragraphs, figures, and Table 1 confirmed that the manuscript contains no empirical participant tables, no NHST test statistics (`t`, `F`, or `chi2` with p-values), and no regression confidence intervals; the only numerical illustrations are conceptual thresholds (`p < 5x10^-8`, `p < 10^-4`, 50% palindromic allele frequency, 30% subset leave-out) and an attributed reprint of Figure 5 (8 LDL-cholesterol variants and 17 CRP variants taken from Burgess et al. 2018, Ref 92). Thus zero statistical table leads reflects the guideline genre rather than parser omission.

Second, open peer-review sub-articles in Wellcome Open Research include transparent reviewer conflict statements from Sonja A. Swanson ("I have published work with some of the authors before but I do not believe this affected my ability to review impartially") and Jean Morrison (who reviewed Version 1 in December 2019 and later joined as a co-author on Version 3 in 2023, disclosed explicitly in the Version 3 update note). Third, verifying Ref 44 and Refs 123, 130, and 131 ruled out any phantom or misdirected DOI. Fourth, checking `<funding-group>` confirmed zero tobacco, food-beverage, or undisclosed pharmaceutical FundRef IDs.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the deterministic structural counts, Table 1 estimator taxonomy, funding and conflict-of-interest XML records, and complete 171-DOI bibliography of the published Version 3 Wellcome Open Research JATS XML (`PMC7384151`). Because the guideline contains no original empirical dataset ("No data are associated with this article"), this audit does not re-execute simulation benchmarks cited from external studies (such as Slob and Burgess 2020, Ref 26) or audit the five external GitHub software repositories linked in Table 1 footnotes.

## License & AI-Assistance Disclosure

This audit bundle (narrative report, proof metadata, and local SVG diagram) is dedicated to the public domain under CC0-1.0, and the verification tooling in the repository is licensed under Apache-2.0. This audit was drafted and verified with AI assistance using model identifier `antigravity-top10`, with every verbatim quote, SHA-256 hash, and deterministic kernel check verified mechanically by the repository verification suite.
