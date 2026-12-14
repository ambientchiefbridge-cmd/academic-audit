## Target Work & Canonical Source Anchors

This audit examines *Systems Thinking to Improve the Public's Health* by Scott J. Leischow, Allan Best, William M. Trochim, Pamela I. Clark, Richard S. Gallagher, Stephen E. Marcus, and Eva Matthews, published in the *American Journal of Preventive Medicine* August 2008 supplement (35(2S); DOI `10.1016/j.amepre.2008.05.014`; PMCID `PMC3940421`; OpenAlex `W2161611987`). The archived full text is the NIHMS59439 accepted author manuscript (`pmc_pmc3940421`, SHA-256 `88c989e7570e768fe7310b3c2ed08cad3c419880ed2fff2b9b39ffbacf706217`), containing 5,098 words, 1 qualitative table (`Table 1`), 5 figure captions (`nihms59439f1.jpg` through `nihms59439f5.jpg`), and 31 references (`R1` through `R31`).

Starter catalog metadata for `huma-pmc3940421` listed 6 authors and omitted 6th author Stephen E. Marcus (Tobacco Control Research Branch, National Cancer Institute, Bethesda, Maryland) along with 4 institutions (`Cornell University`, `University of Maryland, College Park`, `Gallagher and Associates`, and `National Cancer Institute`). Cross-verification against JATS `<contrib-group>` nodes and OpenAlex `W2161611987` restored all 7 authors, their 4 available ORCID identifiers (`0000-0002-5804-3543`, `0000-0003-1569-4431`, `0000-0003-0369-2922`, `0000-0003-4740-964X`), and all 8 institutional entries into `work_meta`.

Handling editor fields are empty (`editors: []`). Person Gregg Moor named in `<ack>` provided manuscript editorial support rather than journal peer-review gatekeeping. Receipt and acceptance timestamps do not appear on NIHMS59439 XML (`received_date: null`, `accepted_date: null`, `published_date: 2008-08-01`). All 10 comparator bibliography records pinned in `source_snapshot.json` resolve deterministically via OpenAlex canonical snapshots with zero retractions.

## Audited Claims & Verbatim Quotes

Twelve deterministic anchors establish verbatim grounding across manuscript prose, block quotation markup, and bibliographic entries in `PMC3940421`:

| Check ID | Scope Anchor | XML XPath | Outcome |
| --- | --- | --- | --- |
| `c1_body_overlap_sterman_2006` | Section 1 systems rubric vs Sterman 2006 | `//p[@id='P5']` | `REPRODUCED_CLEAN` |
| `c2_body_overlap_midgley_2006` | Section 5 knowledge transfer vs Midgley 2006 | `//p[@id='P20']` | `REPRODUCED_CLEAN` |
| `c3_body_overlap_osterholm_2005` | Section 2 surveillance systems vs Osterholm 2005 | `//p[@id='P12']` | `REPRODUCED_CLEAN` |
| `c4_blockquote_attribution_green_2006` | Section 1 Green 2006 epigraph attribution | `//disp-quote[@id='Q1']` | `REPRODUCED_CLEAN` |
| `c5_cite_doi_green_2006` | Ref 1 DOI and author check | `//ref[@id='R1']` | `REPRODUCED_CLEAN` |
| `c6_cite_doi_leischow_2006` | Ref 2 DOI and author check | `//ref[@id='R2']` | `REPRODUCED_CLEAN` |
| `c7_cite_doi_best_2003` | Ref 3 DOI and leading authors | `//ref[@id='R3']` | `REPRODUCED_CLEAN` |
| `c8_cite_doi_rosenfield_1992` | Ref 5 DOI and author check | `//ref[@id='R5']` | `REPRODUCED_CLEAN` |
| `c9_cite_doi_stokols_2008` | Ref 6 DOI and 4-author check | `//ref[@id='R6']` | `REPRODUCED_CLEAN` |
| `c10_cite_doi_provan_2008` | Ref 26 DOI and 3-author check | `//ref[@id='R26']` | `REPRODUCED_CLEAN` |
| `c11_doiless_ref_trochim_1989` | DOI-less Ref 28 concept mapping check | `//ref[@id='R28']` | `REPRODUCED_CLEAN` |
| `c12_llm_prompt_residue_fulltext` | Full 5,098-word XML prompt-residue screen | `//abstract` | `REPRODUCED_CLEAN` |

![Audit Verification Flow](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Deterministic attribution screening across 35 analytical `<p>` elements and 8 earlier OpenAlex abstracts (`Green 2006`, `Leischow & Milstein 2006`, `Best et al. 2003`, `Barabasi 2007`, `von Bertalanffy 1950`, `Sterman 2006`, `Midgley 2006`, and `Osterholm 2005`) yielded `ngram5_containment = 0.0` and `max_contiguous_words <= 4` on every unquoted paragraph. Extending the comparison manually to PMC full-text XML entries (`PMC1470512`, `PMC1470500`, `PMC1470513`, `PMC1470519`) and author-cluster PMC texts (`PMC2989268`, `PMC4056176`) likewise returned zero unquoted matches.

The single 40-word match against `Green 2006` (`W2131661253`) opens the Introduction (`//disp-quote[@id='Q1']`), carries inline citation `<xref rid="R1">1</xref>`, and is immediately introduced in the following paragraph as "Green's quote". The four-domain ISIS summary in Section 5 is explicitly introduced via Ref 25 (`NCI Tobacco Control Monograph No. 18`, 2007, OpenAlex `W2144149654`) as work "that these authors developed", sharing four senior co-authors (Best, Clark, Leischow, and Trochim).

All 12 DOI-bearing entries in the 31-item bibliography resolve in OpenAlex (`is_retracted = false`) and Crossref without author-title chimeras, and `c11_doiless_ref_trochim_1989` confirms DOI-less Ref 28 (`Trochim 1989`, *Evaluation and Program Planning* 12:1-16) against `W1984519402` (`10.1016/0149-7189(89)90016-5`, `title_jaccard = 1.0`). Automated screening of all 5,098 words for unedited AI prompt or refusal strings (`c12_llm_prompt_residue_fulltext`) returned zero matches. Precheck image screening found zero figure clones (`fig_clones = 0`), and a lab sweep across co-author Eva Matthews (`A5046064267`, 14 PMC articles, 20 figures, 58 subpanels) returned zero cross-paper duplications.

## Counterfactual Mechanism & Sensitivity Analysis

Under our pre-specified falsification thresholds for `law_review_overlap`, unquoted copying requires `>= 35` body words and either `>= 25` contiguous matched words or high LCS/5-gram overlap against an earlier disjoint-author work without local citation or quotation markup. Every unquoted body paragraph scored `max_contiguous_words <= 4` and `ngram5_containment = 0.0`, leaving a 21-word margin below the 25-word threshold and confirming `REPRODUCED_CLEAN`.

Under `citation_forensics`, a phantom or misattributed DOI requires zero surname overlap and `title_jaccard < 0.10`. Across the six tested DOIs (`R1`, `R2`, `R3`, `R5`, `R6`, `R26`) as well as the remaining six DOI entries (`R7`, `R8`, `R10`, `R14`, `R15`, `R18`), canonical OpenAlex metadata reproduces both author surnames and article titles. Catalog cross-links listed broad NCI funder overlap with `appl-pmc7850547` (colonoscopy modeling with a contingency table defect in Supplementary Table 9) and two `same_author` entries (`PMC2989268`, `PMC4056176`); textual and topical inspection verified zero shared authors, methods, or copied strings across those papers.

## Falsification Checks & Alternative Explanations

Four minor manuscript artifacts were inspected and ruled out as editorial or pre-pagination formatting details rather than integrity failures:

1. Manuscript bibliography entries `R6` and `R26` print `"XXX XXX"` in place of supplement page numbers in the NIHMS59439 accepted author XML prior to final print pagination in *American Journal of Preventive Medicine* 35(2S).
2. Reference `R10` (`von Bertalanffy 1950`, *Science*, `10.1126/science.111.2872.23`) prints volume `"11"` instead of `"111"` and page range `"23 9"` instead of `"23-29"`, and reference `R8` spells `"repositiories"`; both DOIs resolve cleanly to the intended works.
3. Reference `R3` lists the first three authors (`Best A, Moor G, Holmes B`) while omitting later co-authors, including Pamela I. Clark; author-list truncation after three names is common in formatted reference lists and does not alter `W2019072778` identity.
4. Direct visual inspection of the 5 CDN schematic figures (`nihms59439f1.jpg` through `nihms59439f5.jpg`) found clean diagrams except that Figure 2 (a qualitative USDHHS contact network reproduced from an unpublished 2005 report by DA Luke and NB Mueller) renders two distinct nodes (light-blue and orange) both labeled `"IHS"` linked only to `"CDC"`, alongside isolated `"CMS"` and `"FDA"` nodes; because Figure 2 reports no numerical table or statistical test, the duplicate `"IHS"` label is documented as a minor graphic flaw rather than a quantitative contradiction.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers archival textual originality, verified JATS block quotation attribution, DOI and reference resolution, author-list restoration, and full-text prompt-residue screening within the `PMC3940421` JATS XML (`examination_scope.examined_layers`: `jats_xml`, `citation_and_references`, `plagiarism_and_overlap`). Five layers fall outside deterministic kernel execution because the 2008 article is a conceptual policy paper: `statistical_tables` (`Table 1` is qualitative text), `trial_registry` (zero NCT IDs), `version_alignment` (only NIHMS59439 XML is available on PMC OA), `supplementary_files` (none deposited), and `raw_dataset_reexecution` (Vensim aging chain in Figure 3 contains no deposited equations or input datasets). Eight legacy project and federal web URLs (`R16`, `R17`, `R19`, `R20`, `R21`, `R22`, `R27`, `R30`) and non-DOI books or monograph chapters (`R4`, `R9`, `R11`, `R12`, `R13`, `R23`, `R24`, `R25`, `R29`, `R31`) remain unpinned as external URL blobs.

## License & AI-Assistance Disclosure

Audit code, structured metadata in `proof.json` and `source_snapshot.json`, and local diagram `diagrams/mechanism.svg` are dedicated under `CC0-1.0` (`Apache-2.0` for tooling under `tools/`). This bundle was authored and deterministically verified by `antigravity-hourly` without inventing external measurements or unpinned sources.
