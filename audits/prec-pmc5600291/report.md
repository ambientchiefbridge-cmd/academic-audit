# Audit report: prec-pmc5600291

## Target Work & Canonical Source Anchors

This audit examines "Human knockouts and phenotypic analysis in a cohort with a high rate of consanguinity," published in Nature on 2017-04-12 (online 2017-04-13, vol. 544, pp. 235-239, DOI `10.1038/nature22034`, PMCID `PMC5600291`, PMID `28406212`, OpenAlex `W2605659507`). The cached full text is the NIHPA author manuscript (`NIHMS857566`). Forty-three authors appear in JATS `contrib-group[1]`, led by Danish Saleheen (`0000-0001-6193-020X`), Pradeep Natarajan (`0000-0001-8402-7435`), Irina M. Armean (`0000-0002-1043-4756`), Wei Zhao (`0000-0002-8301-9297`), and senior author Sekar Kathiresan (`0000-0002-6724-032X`). Affiliations include the University of Pennsylvania (`https://ror.org/00b30xv10`), Center for Non-Communicable Diseases (`https://ror.org/05xnw5k32`), Massachusetts General Hospital (`https://ror.org/002pd6e78`), and Broad Institute (`https://ror.org/05a0ya142`). No handling editor is encoded in JATS XML (`editors: []`), and no receipt or acceptance dates appear.

Funding metadata list Medical Research Council, British Heart Foundation, NHLBI NIH HHS, NIHR, NHGRI NIH HHS, and Wellcome Trust. Footnote `FN5` states: "The authors do not declare competing financial interests." All 57 PMID-linked references returned clean publication types in PubMed E-utilities. Crossref lists bioRxiv preprint `10.1101/031518` and no retractions, errata, or corrigenda. OpenAlex reports `is_retracted: false` and 352 citations. Web search identified no PubPeer threads or correction notices for `10.1038/nature22034`.

Canonical files pinned in `source_snapshot.json` are the Europe PMC JATS XML (`sha256: aa94f70942a69aa9ac4804caa285ed0f893941f570a977428908c5b936f7d7b0`), `NIHMS857566-supplement-Suppl__Table_1.xlsx` (`sha256: 85184ac0008ef56e56839f63986d30b717674ba45bcb9b5c143d4a825ff33be0`), and `NIHMS857566-supplement-Other_Suppl__Tables_.docx` (`sha256: ad47490c50e44d2d113b24bfb370eeea2773fe5294ce18ab7488224cd0d944e3`). Priority profiling returned zero `confirmed_links` and six `clean_links`, including one `same_author` clean link (Danish Saleheen, `ml-pmc7875770`) and five `same_funder` clean links under NHLBI NIH HHS.

## Audited Claims & Verbatim Quotes

Six bound checks test primary gene-catalogue reproducibility, case-control conservation, and four cross-section count inconsistencies.

Methods `P45` states: "only considered gene-trait pairs where there were at least two homozygous pLoF alleles per gene phenotyped for a given trait yielding 18,959 gene-trait pairs for analysis." Extended Data Fig. 3 caption `P53` reads: "The observed versus the expected results from 15,263 associations are displayed here demonstrating an excess of associations beyond a Bonferroni threshold."

Methods `P38` states: "Using genome-wide genotyping data available in 18,541 PROMIS participants, we quantified the length of runs of homozygosity, defined as homozygous segments at least 1.5 megabases long." Extended Data Fig. 9 caption `P59` reads: "Using genome-wide array data in 17,744 PROMIS participants and reference samples from the International HapMap 3, the burden of runs of homozygosity (minimum 1.5 Mb) per individual was derived".

Main text `P4` states: "We compared the coefficient of inbreeding (F coefficient) in PROMIS participants with that of 15,249 individuals from outbred populations of European or African American ancestry." Methods `P39` states: "with 15,248 participants (European ancestry = 12,849, and African ancestry = 2,399)".

Table 1 (`T1`) displays header "Characteristic Value (n = 10,503)" and eight ethnicity counts: Urdu 3,846, Punjabi 3,668, Sindhi 1,128, Pathan 589, Memon 141, Gujarati 109, Balochi 123, and Other 891.

For positive controls, Methods `P20` reads: "the present investigation sequenced 10,503 participants selected as 4,793 cases with myocardial infarction and 5,710 controls free of myocardial infarction." Main text `P3` states: "Across all 10,503 PROMIS participants, both copies of 1,317 distinct genes were predicted to be inactivated due to pLoF mutations."

## Deterministic Forensic Verification

Four bound checks return `CLAIM_CONSISTENCY_MISMATCH` and two return `REPRODUCED_CLEAN`.

1. `chk_assoc_pair_count_mismatch` (`claim_consistency`, `mode="matched"`): 18,959 (Methods `P45`, also repeated in Supplementary Table 3 text with Bonferroni threshold 0.05/18,959 = 2.64e-6) vs. 15,263 (Extended Data Fig. 3 caption `P53`), a gap of 3,696 tests.
2. `chk_roh_sample_n_mismatch` (`claim_consistency`, `mode="matched"`): 18,541 (Methods `P38`) vs. 17,744 (Extended Data Fig. 9 caption `P59`), a gap of 797 participants with no intermediate QC step stated.
3. `chk_outbred_comparator_n` (`claim_consistency`, `mode="flow"`): 15,249 (Main text `P4`) vs. 12,849 + 2,399 = 15,248 (Methods `P39`), off by 1 participant.
4. `chk_table1_ethnicity_flow` (`claim_consistency`, `mode="flow"`): the eight Table 1 ethnicity rows sum to 10,495, leaving 8 participants unaccounted for beneath `n = 10,503` with no missing-data footnote.
5. `chk_cases_controls_flow` (`REPRODUCED_CLEAN`): 4,793 MI cases + 5,710 controls = 10,503 sequenced participants.
6. `chk_supp1_xlsx_counts` (`reexecution_sandbox`, `REPRODUCED_CLEAN`): `repro.py` parses `blob_supp_table_1.xlsx` via pure Python stdlib and confirms 1,317 unique genes, 1,580 variant rows (all MAF < 1%), exact flag totals matching Supplementary Table 7 (70 mapping, 56 genotyping, 10 MNP rescue, 29 splice rescue, 15 minority transcript, 8 weak conservation), 1,403 `Confident pLoF? = Yes` rows (88.8%), and 177 `Confident pLoF? = No` rows (11.2%).

Outside the six bound checks, four additional inconsistencies were verified directly in the text and supplement:
- APOC3 oral fat tolerance test (Fig. 3f): Main text `P15` writes "pLoF homozygotes (APOC3-/-; n = 6) and non-carriers (APOC3+/+; n = 7)", whereas Methods `P50` writes "Six non-carriers and seven homozygotes also participated in an oral fat tolerance test." Those two group labels are inverted. Similarly, `P15` lists "one homozygous pLoF proband, his wife, and 27 of his first-degree relatives" (29 people), whereas Methods `P49` reports "a total of 28 subjects, including one of the four APOC3 p.Arg19Ter homozygous participants along with 27 of his family and community members".
- Supplementary Table 1 XLSX heterozygous-count artifact: `repro.py` records zero rows with `het = 0` (`min(het) = 1`) across 1,580 variants. Yet 248 rows with `het = 1` (246 with `hom = 1`, 2 with `hom = 2`) yield implied sample sizes `(2 * hom + het) / (2 * MAF) > 10,503` (for example, `15:42171621_G/A` has `hom = 1`, `het = 1`, `MAF = 9.52e-5`, implying N = 15,756 if `het = 1` were accurate). All 248 fit `N <= 10,505` when `AC = 2 * hom` (`het = 0`), and zero rows with `het >= 2` exceed `N = 10,503`. Ten rows (`CDK11A`, `KIF14`, `POP4` twice, `ZFHX3`, `CCDC183`, `RP11-467N20.5`, `CLK3`, `SELP`, `FAM131C`) carry `Confident pLoF? = No` with zero flag columns set.
- Main text `P8` writes that for `PLA2G7 c.663+1G>A`, "106 are heterozygous for this same mutation", whereas Supplementary Table 1 lists `het = 142` and `hom = 2` (`MAF = 0.0069504 = 146 / 21,006`).
- Minor text and formatting errors: Abstract `PLAG27` transposes `PLA2G7`, Table 1 writes `BMI (m/kg2)` instead of `kg/m2`, Methods `P21` announces "52 protein biomarkers" before listing 48 items, and Supplementary Table 3 text in `Other_Suppl_Tables.docx` points to "Supplementary Table 4" instead of Supplementary Table 2.

![Cross-section sample-size and count discrepancies in PMC5600291 and the 248-row het=1 check in Supplementary Table 1](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The `het = 1` pattern in Supplementary Table 1 matches a default-1 or empty-string-split count bug (where zero heterozygotes becomes 1) during table generation, because every single excess implied-N row across all 1,580 variants has `het = 1` and resolves cleanly under `het = 0` (`AC = 2 * hom`). Notably, `APOC3`, `PLA2G7`, `TREH`, `A3GALT2`, `SLC9A3R1`, `CYP2F1`, and `NRG4` all have `het >= 9` and match `MAF` cleanly.

The 18,959 vs. 15,263 pair-count gap likely reflects an updated Bonferroni screen between drafting Extended Data Fig. 3 and finalizing Methods `P45` and Supplementary Table 3. Under 15,263 tests, the Bonferroni threshold would be `3.28e-6` (still rounding to `3e-6`), and all 26 hits in Supplementary Table 3 (`P <= 2.78e-6`) pass either threshold.

## Falsification Checks & Alternative Explanations

Four automated or initial leads were cleared after verification:
- `precheck` flagged 16 subpanel clone candidates across figures (`nihms857566f5.jpg` and `nihms857566f10.jpg`). Visual inspection confirmed `nihms857566f5.jpg` displays 16 distinct lipoprotein subfraction boxplots using one uniform ggplot2 layout, and `nihms857566f10.jpg` displays two distinct down-sampling scatterplots (synonymous vs. pLoF) sharing axes and diagonal reference lines.
- Main text `P17` reports "56 variants with genotypes with a low number of supportive reads, 55 with poorly mapped reads (Supplementary Table 7), and an additional 66". Direct overlap counting in Supplementary Table 1 confirms 70 mapping-flagged variants minus 15 overlapping genotyping-flagged variants equals 55 additional mapping-only variants, and 56 rescue/impact variants plus 10 unflagged `Confident pLoF? = No` rows equals 66 (`56 + 55 + 66 = 177`).
- Supplementary Table 5 proteomics p-values appear larger than normal `z` p-values from the printed 95% CIs, matching Student's t inference at `df ≈ 68-70` (84 samples minus plate, age, sex, MI, and PC covariates). All 20 reported relative effects match `sqrt(CI_low * CI_high)` within 0.01.
- Supplementary Table 4 MI odds ratios match unadjusted `2 x 2` calculations (`LDLR`: 20.32 vs. printed 20.3; `PCSK9`: 0.216 vs. printed 0.22), while printed p-values come from covariate-adjusted logistic regression per footnote `*`.

## Limitations & Scope of Verdict

Raw individual-level sequencing, array, and phenotype records are controlled-access under dbGaP `phs000917`, so this audit cannot determine whether `n = 6` or `n = 7` corresponds to the actual `APOC3-/-` oral fat challenge group, confirm the exact 106-vs-142 phenotyping subset for `PLA2G7`, or re-run the 18,959 GLMs and SOMAscan models. Because the NIHMS author manuscript omits publisher-side disclosure forms, contemporaneous ICMJE disclosures for all 43 authors were not audited as pinned comparator records.

The verdict is `FINDING_CONFIRMED` (`tier2_table_arithmetic`, `does_not_affect_headline`). The core 1,317-gene knockout catalogue, Table 1 cohort totals, and primary association threshold remain unaffected by the reporting discrepancies documented here, and this report makes no inference about author intent. Audit prose and structured outputs are released under `CC0-1.0` and accompanying scripts under `Apache-2.0`. Drafting and verification used AI assistance via model `antigravity-hourly`.
