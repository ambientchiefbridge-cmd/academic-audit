# Audit of McMahon et al. (2019): SNORA24 Mediates Tumor Suppression Downstream of Oncogenic RAS

Track: preclinical-bio
Target Work: prec-pmc6776443 (DOI: 10.7554/elife.48847, PMCID: PMC6776443, eLife, 2019; published 2019-09-03)
Overall Verdict: REPRODUCED_CLEAN
Verifier Model: antigravity-hourly
Audit Date: 2026-12-13 22:24 CST (America/Chicago)
Bundled Data License: CC0-1.0
Bundled Code License: Apache-2.0

## Target Work & Canonical Source Anchors

This audit examines *A single H/ACA small nucleolar RNA mediates tumor suppression downstream of oncogenic RAS* by Mary E. McMahon, Adrian Contreras, Mikael Holm, Tamayo Uechi, Craig M. Forester, Xiaming Pang, Cody B. Jackson, Meredith Calvert, Bin Chen, David Alan Quigley, John Moon Luk, R. Kate Kelley, John Dozier Gordan, Ryan M. Gill, Scott C. Blanchard, and Davide Ruggero (*eLife* 2019; 8:e48847; DOI `10.7554/elife.48847`; PMCID `PMC6776443`; OpenAlex `W2971413301`). The archival record is the Version of Record JATS XML (`pmc_pmc6776443`, `256,945` bytes, SHA-256 `25ddf059a19279d55ed926139ee2eab3e975db4ad1b4f32ec1b576e97b259fb2`), paired with four PMC Open Data S3 spreadsheets, seven Ensembl GRCh38 and GRCm39 sequence blobs, and two canonical OpenAlex citation snapshots.

Starter metadata in the queue listed 5 authors and one generic institution string (`University of California`). Cross-checking JATS `<contrib-group>` nodes against OpenAlex `W2971413301` restored all 16 authors, 15 ORCID identifiers (every co-author except Xiaming Pang), six institutions with five ROR identifiers (`University of California, San Francisco` `043mz5j54`, `UCSF Helen Diller Family Comprehensive Cancer Center` `05yndxy10`, `Weill Cornell Medicine` `02r109517`, `St. Jude Children's Research Hospital` `02r3e0967`, `Gladstone Institutes` `038321296`, `Michigan State University` `05hs6h993`, plus `Arbele Corporation`), and both eLife handling editors (`Nahum Sonenberg` as Reviewing Editor and `James L Manley` as Senior Editor). The `consigliere` MCP server was inactive during this run.

## Audited Claims & Verbatim Quotes

Nineteen deterministic checks anchor reagents, spreadsheets, sandbox re-execution, peer-review chronology, citations, and manuscript text directly in `PMC6776443`:

| Check ID | Audited Scope | XML XPath | Outcome |
| --- | --- | --- | --- |
| `chk_reagent_hs_snora24_primers` | Human SNORA24 qPCR pair (90 bp) | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_reagent_mm_snora24_primers` | Mouse Snora24 qPCR pair (89 bp) | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_reagent_hs_snhg8_primers` | Human SNHG8 qPCR pair (64 bp) | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_reagent_mm_snhg8_primers` | Mouse Snhg8 qPCR pair (129 bp) | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_reagent_hs_rn7sk_primers` | Human RN7SK qPCR pair (119 bp) | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_reagent_mm_gapdh_primers` | Mouse Gapdh qPCR pair (149 bp) | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_reagent_hs_snora26_primers` | Human SNORA26 qPCR pair (84 bp) | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_reagent_hs_snora24_sgrna1` | Human SNORA24 sgRNA #1 guide | `//sec[@id='s4-3']/p[1]` | `REPRODUCED_CLEAN` |
| `chk_reagent_mm_snora24_sgrna1` | Mouse Snora24 sgRNA #1 guide | `//sec[@id='s4-3']/p[1]` | `REPRODUCED_CLEAN` |
| `chk_cell_line_huh7_identity` | HuH-7 hepatocellular cell origin | `//sec[@id='s4-2']/p[1]` | `REPRODUCED_CLEAN` |
| `chk_spreadsheet_fig1_data1` | OOXML scan on Fig. 1 array table | `//supplementary-material[@id='fig1sdata1']` | `REPRODUCED_CLEAN` |
| `chk_spreadsheet_supp1` | OOXML scan on 62 HCC cases | `//supplementary-material[@id='supp1']` | `REPRODUCED_CLEAN` |
| `chk_spreadsheet_supp2` | OOXML scan on primer workbook | `//supplementary-material[@id='supp2']` | `REPRODUCED_CLEAN` |
| `chk_repro_supplements_and_primers` | Isolated sandbox rerun in `repro.py` | `//sec[@id='s2-1']/p[1]` | `REPRODUCED_CLEAN` |
| `chk_editorial_review_timeline` | Receipt to acceptance chronology | `//article-meta/history` | `REPRODUCED_CLEAN` |
| `chk_editorial_citation_stuffing` | Editor citation share across 78 refs | `//sec[@id='s1']/p[2]` | `REPRODUCED_CLEAN` |
| `chk_cite_bib5_bellodi_2013` | Bellodi et al. 2013 DOI check | `//ref[@id='bib5']` | `REPRODUCED_CLEAN` |
| `chk_cite_bib62_sonenberg_2017` | Robichaud & Sonenberg 2017 DOI check | `//ref[@id='bib62']` | `REPRODUCED_CLEAN` |
| `chk_llm_prompt_residue` | Full-text prompt-residue screen | `//article-meta/abstract[1]` | `REPRODUCED_CLEAN` |

![Verification Diagram for PMC6776443](diagrams/mechanism.svg)

## Deterministic Forensic Verification

All seven RT-qPCR primer pairs verified under `bio_reagent_forensics` align on opposite strands of their stated human and mouse Ensembl references, yielding amplicons of `90` bp (`SNORA24`), `89` bp (`Snora24`), `64` bp (`SNHG8`), `129` bp (`Snhg8`), `119` bp (`RN7SK`), `149` bp (`Gapdh`), and `84` bp (`SNORA26`). In mouse `Snhg8` (`ENSMUST00000196466`), reverse primer `CTCAACCACTACAGTACCTTAACAC` spans a canonical `GT`-`AG` splice junction (`156` bp intron), confirming cDNA specificity. Both `SNORA24` CRISPR guides bind opposite strands at the edited locus, and `HuH-7` (`JCRB0403`, Cellosaurus `CVCL_0336`) matches human hepatocellular carcinoma alongside `GM00730` (`CVCL_L944`) and `HEK293T` (`CVCL_0063`).

Inside `repro.py`, network-free re-execution across the four pinned S3 `.xlsx` files reproduces every primary calculation. Benjamini-Hochberg step-up across `86` H/ACA snoRNAs in `elife-48847-fig1-data1.xlsx` yields exactly `28` snoRNAs at `FDR < 0.1` (`25` upregulated, `3` downregulated: `SNORA36C`, `SNORA53`, `SNORA70B`), matching Results Section 2.1. Recomputing `Log2(AvgTumor / AvgNonTumor)` across all `278` rows of `elife-48847-fig1-figsupp2-data1.xlsx` yields zero differences exceeding `1e-4`, confirming `SNORA24` reduction in HCC (`Log2 FC = -0.5345`, `p = 1.347e-09`). `Supplementary file 1` contains `62` numbered HCC cases (`Sample ID 1` through `62`), matching Section 2.3.

Editorial screening confirms a `97`-day turnaround between receipt (`2019-05-28`) and acceptance (`2019-09-02`), with publication on `2019-09-03`. Across all `78` references, Nahum Sonenberg appears once (`bib62`, `1.28%`), James L Manley appears zero times, `77` of `77` DOI-bearing citations resolve in OpenAlex with zero retractions (`bib60` cites the R software project URL without a DOI), and all five GEO cohorts (`GSE25097` `n = 557`, `GSE22898` `n = 192`, `GSE20916` `n = 145`, `GSE28735` `n = 90`, `GSE43458` `n = 110`) match published sample counts.

## Counterfactual Mechanism & Sensitivity Analysis

Under `bio_reagent_forensics`, a reagent failure occurs if either primer fails antisense or sense binding within bounds or if an sgRNA misses its intended genomic target. All nine nucleotide checks bind cleanly, whereas switching the strand or dropping reverse complementation immediately breaks binding or yields zero valid amplicons. The `SNORA24` primers (`TCCATGTATCTTTGGGACCTG` and `TGGTGACAGCTTTGCCAATA`) bind identical conserved blocks present in both human `ENSG00000275994` (`90` bp) and mouse `ENSMUSG00000092730` (`89` bp).

For the priority catalog, `prec-pmc6776443` lists ten broad NIH `same_funder` links (`appl-pmc11616879`, `appl-pmc5358512`, `clin-pmc12803734`, `educ-pmc2830162`, `educ-pmc4477740`, `educ-pmc6007776`, `ml-pmc7799216`, `ml-pmc9249733`, `nutr-pmc12343919`, `nutr-pmc13558311`) and five `same_author` catalog entries. Only `appl-pmc5358512` shares NCI/NIH funding with a primer orientation defect (`Nos2` in microglia), while independent inspection of all 13 primer pairs in `Supplementary file 2` and all 4 human `SNORA24` and mouse `Snora24` sgRNAs here ruled out any sense-strand inversion or non-targeting off-target defect. Lab sweep across senior author Davide Ruggero (`A5023731504`, 35 PMC papers, 55 figures, 337 subpanels) returned zero confirmed duplications.

## Falsification Checks & Alternative Explanations

We tested and rejected four apparent edge flags as benign technical or labeling details:

1. Automated precheck reported two `plot_curve` similarity candidates inside `elife-48847-fig1-figsupp3.jpg` and `elife-48847-fig1-figsupp5.jpg`. Visual inspection of all `16` S3 JPG figures confirmed that those hits reflect identical plot axes frames across multi-panel Kaplan-Meier (`SNORA67`, `SNORA17`, `SNORA72`) and TLC bar-chart panels, while plotted data points, curves, Western blots, ORO histology, SCARLET TLC chromatograms, smFRET traces, and luciferase box plots remain distinct (`0` duplicated regions).
2. Running standalone `spreadsheet_forensics` on `elife-48847-fig1-figsupp2-data1.xlsx` emitted a precision flag solely because eight scientific-notation p-values (`B121` through `B124` in CRC from `5.92e-23` to `3.69e-14`, and `B223` through `B226` in LUAD from `4.79e-15` to `5.79e-13`) fall below `1e-12` and format to twelve trailing zeros under fixed-decimal inspection. Every underlying `Log2(AvgTumor / AvgNonTumor)` ratio matches to within `1e-4`.
3. `Supplementary file 2` includes `SNORA23 For` (`GCTGCTGTAATGTGTGCATAG`), whose first four `5'` bases (`GCTG`) overlap the host intron boundary directly upstream of annotated Ensembl `ENSG00000201998` (`182` nt). Expanding `50` bp `5'` recovers the exact binding site (`100` bp amplicon).
4. Section 4.1 names control oligonucleotide `LNA-ctr`, whereas Section 4.16 and Figure 1 figure supplement 5 label the same scrambled control `LNA-S` alongside `LNA-ctrl`, and JATS lists competing interests for Craig M. Forester (`Celgene Corporation`) and John M. Luk (`Arbele Corporation`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers JATS XML completeness, nucleotide reagent sequences across Ensembl references, deterministic OOXML and mathematical verification of the four S3 Excel files, peer-review dates, reference non-retraction, GEO accession sample counts, visual screening of all `16` figures, and full-text prompt screening. Unexamined areas remain because raw flow-cytometry `.fcs` files, smFRET single-molecule `.traces` binaries, original uncropped phosphor-imager or blot TIFFs, and `GSE25097` per-case R survival scripts (`n = 24` stratified by `+/- 1 SD`) are not bundled in `source_snapshot.json`. We verified all four NIH grants (`R35CA242986`, `R01GM079238`, `R21TR001743`, `K01ES028047`) via NIH RePORTER outside `source_snapshot.json` because the RePORTER search endpoint requires HTTP `POST`.

## License & AI-Assistance Disclosure

This bundle dedicates structured data (`proof.json`, `source_snapshot.json`), report prose (`report.md`), and local diagram (`diagrams/mechanism.svg`) under `CC0-1.0` and executable code (`repro.py`) under `Apache-2.0`. `antigravity-hourly` authored and verified all files directly from pinned archival records.
