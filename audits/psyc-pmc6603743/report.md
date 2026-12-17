# Audit Report: Understanding Global HIV Stigma and Discrimination: Are Contextual Factors Sufficiently Studied? (GAP RESEARCH )

- Work ID: `psyc-pmc6603743`
- Track: `psych-behavior`
- DOI: `10.3390/ijerph16111899`
- PMCID: `PMC6603743`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

Tran BX, Phan HT, Latkin CA, Nguyen HLT, Hoang CL, Ho CSH, and Ho RCM published "Understanding Global HIV Stigma and Discrimination: Are Contextual Factors Sufficiently Studied? (GAP RESEARCH )" in the International Journal of Environmental Research and Public Health in 2019 (DOI `10.3390/ijerph16111899`, PMCID `PMC6603743`, OpenAlex `W2947345494`). The paper presents a Web of Science bibliometric and abstract factor-analysis study covering HIV/AIDS publications mentioning stigma or discrimination, reporting 5,984 selected works across 125 study-setting countries and 50 research domains. All JATS XML `<contrib>` elements carry `contrib-type="author"`, and no handling or academic editor entries appear in JATS frontmatter (`editors: []`). The manuscript reports `2019-04-30` receipt, `2019-05-27` acceptance, and `2019-05-29` electronic publication (`27` turnaround days), zero external funding, and no declared conflicts of interest.

Two canonical open-access source records anchor this audit:

- `pmc_pmc6603743` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6603743&retmode=xml` (SHA-256 `5892cc04a374f7c275b874538fa08cd03fc79a5e45144fdbedbed459700a255b`), containing full text, five tables, and editorial dates.
- `pmc_s3_pdf_pmc6603743` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC6603743.1/PMC6603743.1.pdf` (SHA-256 `8bc285512c8b7c24acb1d1fb37e497a0a4475d823533c89e9367819a2da16640`), verified to obtain vector text embedded inside Figure 1 on page 3. Zero PDF files are committed to this repository.

Priority-profile association metadata showed zero prior confirmed findings linked by author, team, institution, or venue (`confirmed_links: []`), alongside six clean links (`nutr-pmc5388903` by Bach Xuan Tran; institutional siblings `nutr-pmc11716003`, `nutr-pmc13395235`, `nutr-pmc6053148`, `psyc-pmc7172854`; and journal peer `appl-pmc13115763`). A cross-paper figure-reuse sweep (`lab-sweep`) over 35 PMC papers and 141 subpanels co-authored by Roger C.M. Ho detected zero cross-paper subpanel duplications.

## Audited Claims & Verbatim Quotes

Three core quantitative statements in the Abstract, Figure 1, Section 3.1, and Table 3 establish the corpus accounting tested here:

1. Abstract (`pmc_pmc6603743`): "A total of 5984 publications published from 1991 to 2017 were retrieved from the Web of Science database."
2. Figure 1 on PDF page 3 (`pmc_s3_pdf_pmc6603743`): "Records downloaded from Web of Science search ( n = 371656) Excluded (n = 120187) Year 2018 (n = 8492) Year 1907 and not about HIV/AIDS (n = 1) Not articles and reviews (n = 101863) Author anonymous (n = 392) Languages not English (n = 9439) Total papers related to HIV/AIDS (n = 250,270)". Section 3.1 repeats: "Among 250,270 articles in 153 HIV related research areas, 5984 papers including the terms "stigma" or "discrimination" in the title or abstract were selected and analyzed."
3. Section 3.1 (`pmc_pmc6603743`) regarding Table 2: "The number of papers counted by study settings of 125 countries is presented in Table 2. The American population appears to be the most well-studied one with 406 cases, accounting for 14.26% of the total sample."
4. Table 3 (`ijerph-16-01899-t003`) lists `27` consecutive annual rows from `2017` (`633` papers) down to `1991` (`12` papers), alongside total citations, mean citations per year, 6-month and 5-year Web of Science usage counts, and derived mean usage rates.
5. Table 1 (`ijerph-16-01899-t001`) additionally lists "(4) 10 classifications of research topics" from Latent Dirichlet Allocation and "(5) Dendrogram of research disciplines (WoS classification)".

## Deterministic Forensic Verification

Deterministic checks in `proof.json` confirm two internal record-conservation discrepancies (`CLAIM_CONSISTENCY_MISMATCH`) while reproducing all `256` computed table percentages and citation/usage rates in Tables 2, 3, and 5 (`REPRODUCED_CLEAN`):

1. Figure 1 selection flow mismatch (`chk_fig1_selection_flow`): The five exclusion components (`8,492 + 1 + 101,863 + 392 + 9,439`) sum exactly to `120,187` (`chk_fig1_excl_breakdown` passes cleanly). However, subtracting `120,187` from `371,656` downloaded records yields `251,469` retained HIV/AIDS articles rather than the reported `250,270` (`120,187 + 250,270 = 370,457`, leaving `1,199` records, or `0.32%`, un-reconciled).
2. Table 3 annual publication sum mismatch (`chk_table3_yearly_sum`): Summing `Total # Papers` across all `27` yearly rows from `1991` through `2017` (`633 + 661 + 632 + 493 + 520 + 418 + 356 + 340 + 286 + 284 + 243 + 184 + 146 + 98 + 81 + 68 + 59 + 69 + 53 + 40 + 54 + 53 + 46 + 31 + 26 + 24 + 12`) equals `5,910` instead of the `5,984` publications reported in the Abstract and Section 3.1, leaving `74` papers (`1.24%`) unaccounted for.
3. Table arithmetic re-execution (`chk_reexec_tables_2_to_5`): Running `repro.py` in the network-isolated sandbox on `PMC6603743_fullText.xml` verifies all `125` country percentages in Table 2 against the `2,848` summed country-setting counts (`406 / 2,848 = 14.26%`), all `81` yearly citation and usage rate cells across the `27` rows of Table 3 using exact age `2018 - Year`, and all `50` citation rates in Table 5 (`256/256` checks pass within rounding tolerance).
4. Editorial timeline (`chk_review_timeline`) and LLM-residue (`chk_llm_prompt_residue`) checks pass cleanly (`27` review days; `0` prompt-residue hits). Separately, OpenAlex metadata confirms all `20` reference DOIs and target `W2947345494` are non-retracted (`is_retracted: false`), and an uncodified structural observation notes that outputs `(4)` (10 LDA topics) and `(5)` (WoS discipline dendrogram) promised in Table 1 do not appear anywhere in the published Results.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under an accounting conservation counterfactual, restoring either `1,199` additional excluded records in Figure 1 (raising exclusions from `120,187` to `121,386`, or retained records to `251,469`) closes the first gap, while assigning `74` unlisted publications to Table 3 raises `1991-2017` counts from `5,910` to `5,984`. Notably, single-keyword factor rows in Table 4 verify that downstream WordStat factor modeling operated on all `5,984` records rather than `5,910`: `#37 Structural` (`514 / 5,984 = 8.59%`), `#39 Order` (`421 / 5,984 = 7.04%`), `#40 Common` (`420 / 5,984 = 7.02%`), `#42 Resources` (`296 / 5,984 = 4.95%` vs `5.01%` on `5,910`), `#43 Behaviour` (`289 / 5,984 = 4.83%` vs `4.89%`), `#45 Home` (`198 / 5,984 = 3.31%`), `#46 India` and `#47 Screening` (`195 / 5,984 = 3.26%`), and `#48 PLHIV` (`154 / 5,984 = 2.57%`) all match `N = 5,984` (`9/9`). In Table 2, `14.26%` matches `406 / 2,848` (the subset of records with extractable study-setting countries), which is internally consistent when read against Table 2's column sum rather than `5,984`.

Comparison against sibling bibliometric papers by overlapping co-authors provides factual pipeline context: `PMC6571985` (published 10 days earlier on depression and HIV/AIDS using the same `250,270` HIV/AIDS baseline) reproduces the exact same `371,656` download, `120,187` exclusion sum, and `250,270` remainder box in its Figure 1 (`ijerph-16-01772-g001.jpg`), and also exhibits a smaller annual-sum deficit in its Table 1 (`4,855` across `1990-2017` vs `4,872` claimed), while `PMC6617113` (published 20 days later) includes a 10-topic LDA table as Table 5. Because shared co-authors appear across those articles, shared template elements represent co-authored pipeline reuse rather than external plagiarism.

## Falsification Checks & Alternative Explanations

Before confirming the two mismatches, several benign explanations were tested and ruled out:

1. Pre-1991 records omitted from Table 3: Methods 2.1 filters out only year `2018` (`n = 8,492`) and an off-topic `1907` record (`n = 1`), and Figure 1 in sibling `PMC6571985` retains one `1990` paper. Even if `74` papers in `psyc-pmc6603743` predated `1991` (with only titles indexed before Web of Science abstract coverage expanded in 1991), that contradicts the Abstract statement "5984 publications published from 1991 to 2017" and leaves no row, category, or footnote explaining the `74`-paper gap in Table 3 or Section 3.1.
2. Post-selection filtering between Abstract and Table 3: Ruled out because Table 4's single-keyword `% Cases` percentages divide by `5,984` rather than `5,910`.
3. Sub-component duplication or indentation in Figure 1: Summing all five exclusion lines reproduces `120,187` exactly (`chk_fig1_excl_breakdown`). Treating `Author anonymous (n = 392)` as nested inside `Not articles and reviews` would widen the discrepancy to `1,591` records rather than explain `1,199`. No deduplication count or second exclusion filter appears in Sections 2.1-2.2, Section 3.1, or the PDF.
4. Table 4 `Freq.` exceeding `5,984`: In factor `#1 Men (Msm; Sex Sexual)`, `Freq. = 6,175` alongside `% Cases = 50.94%`. Rather than an error, WordStat software reports corpus-wide token hit frequency under `Freq.` and document prevalence (`cases / 5,984`) under `% Cases`, consistent with `#42-#48` matching single-keyword hits exactly.
5. Multi-citation/grant checks: Searching prior works such as Sweileh 2018 (`10.1093/tbm/iby072`, Scopus dataset of 2,509 records) shows no plagiarism overlap; NIH RePORTER records for co-author Carl A. Latkin show HIV behavioral and social-network grants unrelated to a bibliometric Web of Science review without primary data collection, leaving the "no external funding" disclosure uncontradicted.

## Limitations & Scope of Verdict

This audit inspected all numbers, tables, reference records, and extracted PDF text visible in the published Open Access JATS XML and PMC S3 PDF, without access to raw Web of Science exports or Stata/Excel macro files (`supplements: []`). Both confirmed mismatches (`1,199` records out of `371,656` initial WoS records before HIV/AIDS filtering, and `74` papers out of `5,984` across yearly bins in Table 3) involve minor subset accounting (`0.32%` and `1.24%`) and do not alter the paper's descriptive ranking of HIV stigma themes or its conclusion that social, cultural, and economic contextual interventions are under-represented (`severity_tier: "tier2_table_arithmetic"`, `headline_finding_impact: "does_not_affect_headline"`). All deterministic audit findings rest on observable public text, code outputs (`repro.py`), and arithmetic checks without inferring authorial intent. This report was prepared using `antigravity-hourly`; audit records and diagrams are licensed under `CC0-1.0` and verification code (`repro.py`) under `Apache-2.0`.
