# Audit Report: Norton and De Costa (2018), Language Teaching

## Target Work & Canonical Source Anchors

This audit verified Bonny Norton and Peter I. De Costa, "Research tasks on identity in language learning and teaching," published online December 12, 2017, and printed in *Language Teaching*, volume 51, issue 1 (2018), pages 90 to 112 (DOI: 10.1017/S0261444817000325; OpenAlex ID: W2775243262). Across 12 deterministic forensic checks, the bundle reached a verdict of REPRODUCED_CLEAN. The review cycle began at 2026-12-16 04:58:31 CST (`America/Chicago`), and this work item (`huma-norton-2017-ee52f5`) was claimed under GitHub Issue #3449 at 2026-12-16 05:01:35 CST.

The canonical source file is the 23-page Cambridge Core open-access PDF containing 12,475 words, zero numerical data tables, and zero external supplementary datasets. Live retrieval from Cambridge Core matched the anchored SHA-256 digest (`583ff7f49b5096e6a4bc8ecb1f0aa7992c4e6d458cd3b8be8ef5e8f35cc065f2`). Three additional open-access PDFs served as disjoint-author textual attribution controls (`piller_cho2013`, `ollerhead2012`, and `toohey2012`), and six immutable OpenAlex JSON snapshots (`openalex_canonical_json` and `openalex_retraction_json`) anchored the five DOIs printed in the bibliography.

Prior-scrutiny checks returned zero external red flags before this audit. A PubPeer v3 lookup yielded zero feedback records (`feedbacks: []`). Crossref `updated-by` metadata and OpenAlex `is_retracted` (`false`) recorded no retractions, expressions of concern, or published errata. Public web searches returned no correction notices or commentary disputing the text.

![Deterministic Verification Map for huma-norton-2017-ee52f5](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Norton and De Costa synthesize poststructuralist and sociolinguistic identity theory into three research questions and nine illustrative research tasks. Every audited claim below traces directly to extracted pages of the canonical Cambridge Core PDF:

1. Page 1 opening claim cites Preece (2016) as a 37-chapter edited collection: "Over the last two decades, the growing interest in identity and language education has spawned a rich body of work that has informed language learning, teaching, and research, and there is now a superb 37-chapter handbook of language and identity (Preece 2016)." Cross-checking the publisher table of contents confirmed 37 numbered chapters.
2. Page 2 Section 1.1 introduces neoliberalism and marketization while attributing work by Piller and Cho (2013): "have had concomitant effects on the identities of language learners and teachers (Piller & Cho 2013; Block 2014; Chun 2016; Darvin 2016)." (Spaced PDF kerning glyphs in the raw extraction layer preserve exact page coordinates.)
3. Page 3 Section 1.2 discusses the sociological construct of investment while explicitly citing Ollerhead (2012) among classroom studies: "continues to engage scholars in the field of language education and applied linguistics (Clark 2009; Reeves 2009; Anya 2011; Chang 2011; Mastrella & Norton 2011; Ollerhead 2012; Motha & Lin 2014; Anya 2017) and has now been included in the Douglas Fir Group framework of second language acquisition (SLA) (Douglas Fir Group 2016)."
4. Page 9 Research Task 4 summarizes Toohey, Dagenais, and Schulze (2012) and encloses a direct quotation attributed to page 90: "The authors argue that videomaking can enhance the participants' awareness of audience, sequencing, and rhetoric, leading to 'activities of critical reflection and agentive self and collective expression' (Toohey et al. 2012: 90)."
5. Pages 18, 19, 20, and 22 print five explicit DOIs for Dagenais (2012), De Fina and Baynham (2012), Higgins (2015), Kerfoot and Bello-Nonjengele (2014), and Norton and Morgan (2013). Two additional factual counts stated in the exemplars also matched external source records: Kinginger (2008) examined 24 American undergraduates in France (with six focal case studies), and Abiria, Early, and Kendrick (2013) worked with five Primary 4 teachers in northern Uganda.

## Deterministic Forensic Verification

All 12 kernel checks passed without anomaly across four verification domains:

| Check ID | Kernel Module | Target Anchor | Result Details | Outcome |
| --- | --- | --- | --- | --- |
| c1_overlap_piller_cho_2013 | law_review_overlap | Page 2, Sec. 1.1 | Cited locally; max contig 1 word; 5-gram 0.0 | REPRODUCED_CLEAN |
| c2_overlap_toohey_2012 | law_review_overlap | Page 9, Task 4 | Cited locally; max contig 5 words; 5-gram 0.0227 | REPRODUCED_CLEAN |
| c3_overlap_ollerhead_2012 | law_review_overlap | Page 3, Sec. 1.2 | Cited locally; max contig 1 word; 5-gram 0.0 | REPRODUCED_CLEAN |
| c4_quote_verify_toohey_2012 | archival_humanities_forensics | Page 9, quote | Matches `toohey2012` p. 16 (containment 0.8889) | REPRODUCED_CLEAN |
| c5_cite_doi_higgins_2015 | citation_forensics | Page 20, Refs | DOI resolves; author & title Jaccard 1.0 | REPRODUCED_CLEAN |
| c6_cite_doi_kerfoot_2014 | citation_forensics | Page 20, Refs | DOI resolves; author & title Jaccard 1.0 | REPRODUCED_CLEAN |
| c7_cite_doi_dagenais_2012 | citation_forensics | Page 18, Refs | DOI resolves; author & title Jaccard 1.0 | REPRODUCED_CLEAN |
| c8_cite_doi_defina_2012 | citation_forensics | Page 19, Refs | DOI resolves; author & title Jaccard 1.0 | REPRODUCED_CLEAN |
| c9_cite_doi_norton_morgan_2013 | citation_forensics | Page 22, Refs | DOI resolves; author & title Jaccard 1.0 | REPRODUCED_CLEAN |
| c10_pdf_provenance | document_provenance | Pages 1-23 | LaTeX + hyperref; 2017-11-25; 0 bad fonts | REPRODUCED_CLEAN |
| c11_llm_prompt_residue | llm_and_reference_forensics | Page 1, Intro & full text | 0 AI prompt or chatbot residue hits across 23 pp. | REPRODUCED_CLEAN |
| c12_retracted_higgins_2015 | citation_claim_integrity | Page 2, bg cite | `is_retracted: false` in OpenAlex snapshot | REPRODUCED_CLEAN |

Extended cross-document screening corroborated these kernel checks. Contiguous word-window comparisons against four further open-access papers cited by Norton and De Costa (`hornberger2014`, `moussu_llurda2008`, `snell2013`, and `appleby2012`) found zero unattributed spans of ten or more words. Same-author comparisons against Darvin and Norton (2015) and Norton and Toohey (2011) identified only explicitly cited theoretical questions and an attributed quotation from Block (2007: 864). Scanning 128 of 129 OpenAlex `referenced_works` records found zero retracted citations. In `toohey2012`, PDF kerning inserted a space inside "c ollective" on printed page 90, yielding an 8-of-9 normalized token match (`0.8889`) while confirming exact textual fidelity.

## Counterfactual Mechanism & Sensitivity Analysis

To test whether `c4_quote_verify_toohey_2012` or the overlap controls depend on fragile normalization thresholds, each check was evaluated against adversarial alternatives. Raising `min_quote_tokens` above 8 on `toohey2012` or relaxing hyphenation handling in `ollerhead2012` does not create a fabricated quote: inspection of page 16 of `toohey2012` confirms the exact printed words "activities of critical reflection and agentive self and collective expression" immediately preceding the reference list, and Norton and De Costa enclosed that phrase in single quotation marks with an exact page pin-cite (`2012: 90`).

Similarly, checking `c10_pdf_provenance` against the 2022 PDF modification timestamp (`D:20220415093640+00'00'`) reflects routine Cambridge Core platform stamping via iText 5.0.3 rather than post-publication tampering: the underlying creation stamp (`D:20171125132853+05'30'`) precedes online publication on December 12, 2017, all ten embedded subsets belong to standard academic TeX/Frutiger/Baskerville families, and all 23 pages expose full visible text with zero hidden OCR-only layers. For `c5_cite_doi_higgins_2015` and `c9_cite_doi_norton_morgan_2013`, minor one-year differences between OpenAlex online publication dates (`2014` and `2012`) and print/reference dates (`2015` and `2013`) represent standard EarlyView indexing conventions.

## Falsification Checks & Alternative Explanations

Before finalizing REPRODUCED_CLEAN, the full 23-page text was audited manually for bibliography errors, inverted numbers, or misattributed findings that might escape automated DOI or overlap checks. Five minor clerical discrepancies were verified against primary publisher metadata:

1. On page 6, Norton and De Costa summarize Blommaert (2009) as a study of call centers in India, whereas the bibliography on page 18 lists Blommaert, J. (2009), "Ethnography and democracy: Hymes's political theory of language," *Text & Talk* 29.3, 257-276, instead of Blommaert (2009), "A market of accents," *Language Policy* 8.3, 243-259.
2. On page 22, the bibliography entry for Ollerhead (2012) in *Literacy and Numeracy Studies* 20.1 lists pages `1-13` rather than the actual journal pagination `63-84`.
3. On page 18, Canagarajah (2008) in *Journal of Sociolinguistics* is printed as `12.1, 1-34` instead of `12.2, 143-176`.
4. On page 21, Lemphane and Prinsloo (2014) prints an inverted page range (`783-753` instead of `738-753`).
5. On page 6, Section 2.1.1 cross-references Section `1.3` rather than Section `1.2` when referring back to the investment construct.

None of these five clerical editing slips trigger any kernel defect criterion (`citation_forensics` evaluates DOI-resolved author and title identity; `citation_claim_integrity` evaluates retracted dependencies or quantitative/design contradictions; `archival_humanities_forensics` evaluates verbatim enclosed quotes). Treating them as non-kernel documentation observations rather than substantive defects matches the repository taxonomy without suppressing verified copy-editing errors.

## Limitations & Scope of Verdict

Because "Research tasks on identity in language learning and teaching" is a conceptual review essay with zero quantitative tables, zero statistical hypothesis tests, and zero supplementary code or data deposits, the `statistical_tables`, `trial_registry`, `supplementary_files`, `raw_dataset_reexecution`, and `linked_code_repository` assessment layers were inapplicable and not scored as failed. Author attribution controls covered seven open-access cited papers in full text plus all five DOIs printed in the bibliography, rather than every paywalled monograph in the 129-entry reference list; non-open-access books remain unexamined beyond bibliographic metadata and retraction checks. In addition, the optional `consigliere` MCP server was inactive during this audit session and played no role in running or reviewing these public academic checks.

## License & AI-Assistance Disclosure

This audit bundle is released under `CC0-1.0`, and supporting verification code in the repository is licensed under `Apache-2.0`. The analysis, source verification, and report drafting were carried out with assistance from model `antigravity-hourly` on December 16, 2026 (`America/Chicago`), under human-specified verification gates.
