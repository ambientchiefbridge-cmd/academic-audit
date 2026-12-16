# Audit report: PMC10198034 (nutr-pmc10198034)

Zhou XD, Targher G, Byrne CD, Somers V, Kim SU, et al. An international multidisciplinary consensus statement on MAFLD and the risk of CVD. Hepatology International (2023) 17:774-792 (published 2023-05-19). DOI: 10.1007/s12072-023-10543-8. PMCID: PMC10198034. OpenAlex: https://openalex.org/W4377090407.

This audit confirms a localized citation-transcription and confidence-interval arithmetic error in Consensus statement 1.6 while confirming that the headline Delphi survey findings reproduce cleanly. Section 5 reports an observational finding from Baratta et al. [42] as hazard ratio (HR) 4.02 (95% CI 1.06-5.74), an impossible interval on the log scale whose geometric midpoint is 2.467 (asymmetry z = 1.1334). Comparing directly against the cited PubMed record (PMID 31887443) shows that Baratta et al. reported HR 4.02 (95% CI 1.21-13.38; p = 0.023) for FIB-4 > 2.67, while reporting HR 2.41 (95% CI 1.06-5.47) for overall NAFLD in the preceding sentence. Because all twenty-seven consensus statements, statement grades, Round 1 and Round 2 survey totals, and comparator risk estimates check cleanly, the headline consensus conclusions remain unaffected.

## Target work & canonical source anchors

All claims anchor to immutable canonical records pinned in source_snapshot.json:
1. Canonical JATS XML for PMC10198034 (source pmc_pmc10198034, SHA-256 033388bc8a4576238f56060c97df46f5269855a34c11767e6f348b96cb1dc28c).
2. OpenAlex record W4377090407 for DOI 10.1007/s12072-023-10543-8 (source oa_target_10_1007_s12072_023_10543_8, SHA-256 9f790a99933765ec71e6932015b05f4a5b999d2a386c77c11b1422d939e97d8e).
3. Archival Open Access PDF PMC10198034.1.pdf (source pdf_pmc10198034, SHA-256 0703015d30997d2f10db61aa2bc2ed0d423f8065a88949a1e140e2a12003d5a9).
4. Canonical PubMed XML for cited study Baratta et al. [42], PMID 31887443 (source pubmed_baratta_31887443, SHA-256 c247b32b615d1ec51d6192dd25f9782471febdcfa4acdc39c4bd3dac776bf0ed).
5. PMC S3 raster figures (Fig. 1 and Fig. 2) and supplement 12072_2023_10543_MOESM1_ESM.docx (SHA-256 3b319294055cee2aeeaa9ed93e5620bab2ae97714ce778d70912eac4257d620d), plus ClinicalTrials.gov records NCT03723252 and NCT04036357 and three sampled OpenAlex references (CR1 Younossi et al. 2016, CR2 Chalasani et al. 2018, CR10 Zhou et al. 2022).

Starter metadata listed only 5 of the 48 JATS authors. All 48 <contrib-type="author"> entries were verified and added to proof.json, with zero handling editors (<editors> = 0). Clean institutional link ml-pmc6775111 (Mayo Clinic College of Medicine, REPRODUCED_CLEAN) and related work clin-pmc5152707 (FINDING_CONFIRMED for confidence-interval row shifting) share no co-authors with PMC10198034, and none of the four same-author queue entries have completed audits.

## Audited claims & verbatim quotes

In Section 5 under Consensus statement 1.6, the paper states: "In a prospective study of nearly 900 patients with the metabolic syndrome who were followed for a median of 3.4 years, Baratta et al. [42] reported a nearly fourfold increase in fatal and non-fatal CVD events in those with NAFLD and FIB-4 >= 2.67 (HR 4.02; 95% CI 1.06-5.74)."

In Section 2 (Findings), the paper states: "The mean percentage of responses selecting 'agree' increased from 67.1% in the R1 survey to 72.4% in the R2 survey (p = 0.002) and 'agree or somewhat agree' responses increased from 92.8% to 95.7% (p < 0.001) (Fig. 2). A grade of 'U' was given for 6/27 statements, 'A' for 18/27 statements, and 'B' on 3/27 statements (Table 2)."

In contrast, the canonical PubMed abstract for Baratta et al. (Clin Gastroenterol Hepatol 2020, PMID 31887443) states: "In multivariable Cox proportional regression analysis, NAFLD increased risk for CVEs (hazard ratio [HR], 2.41; 95% CI, 1.06-5.47; P = .036), after adjustment for metabolic syndrome. Among patients with NAFLD, male sex, previous CVEs, metabolic syndrome and FIB-4 scores greater than 2.67 (HR, 4.02; 95% CI, 1.21-13.38; P = .023) were independently associated with risk of incident CVEs."

![Forensic audit summary for PMC10198034](diagrams/mechanism.svg)

## Deterministic forensic verification

Check chk_baratta_fib4_hr_ci_asymmetry runs table_ratio_and_subgroup in log_ratio_ci_midpoint mode on HR 4.02 (95% CI 1.06-5.74) and confirms RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY: sqrt(1.06 x 5.74) equals 2.467 instead of 4.02 (asymmetry z = 1.1334). Direct inspection of the SHA-256-pinned PubMed XML record PMID 31887443 shows Baratta et al. reported HR 4.02 (95% CI 1.21-13.38; p = 0.023) while printing HR 2.41 (95% CI 1.06-5.47) in the preceding sentence (documented as an explained upstream comparison because ASCII hyphenation in 1.21-13.38 triggers the cell-binding lookbehind pattern).

All remaining deterministic checks reproduce cleanly. Summary script repro.py confirms Table 1 panel composition integers for n = 52 experts (14, 28, 5, 5 by specialty, 4, 45, 3 by age, 9 women and 43 men, 22, 7, 1, 18, 1, 3 by region), verifies every integer-rounded percentage across all 29 Round 1 items and 27 Round 2 items in MOESM1_ESM.docx against exact k/52 ratios (zero out-of-lattice cells), reproduces Round 1 to Round 2 unrounded means (Agree 67.11% to 72.44%, pooled rating p = 0.00178, Agree or somewhat agree 92.77% to 95.66%, p = 0.00091), and verifies all 27 statement grades (6 U, 18 A, 3 B). Comparator effect estimates from Mantovani et al. [23] (HR 1.40 [1.20-1.64]), an 8,511-person cohort [41] (HR 1.63 [1.29-2.06]), and GLP-1RA trials [133] (OR 4.06 [2.52-6.55]) pass log-midpoint checks. Archival PDF checks pass across all 19 pages, Fig. 1 and Fig. 2 show zero duplicated panels, the 30-day consensus timeline and LLM prompt screens pass, and batch querying OpenAlex across all 155 extracted DOIs found zero retracted references.

## Counterfactual mechanism & sensitivity analysis

Side-by-side comparison with PMID 31887443 reveals how the impossible interval formed. In Baratta et al. (2020), the overall NAFLD Cox regression result (HR 2.41, 95% CI 1.06-5.47) sits directly before the FIB-4 > 2.67 result (HR 4.02, 95% CI 1.21-13.38, geometric midpoint 4.024). Transcribing HR 4.02 followed by the lower limit 1.06 from the prior sentence and a digit transposition of 5.47 into 5.74 creates the printed string (HR 4.02, 95% CI 1.06-5.74). Notice also that Baratta et al. enrolled 898 consecutive outpatients (643 with NAFLD, 255 without NAFLD) and adjusted for metabolic syndrome, whereas PMC10198034 describes the cohort as patients with the metabolic syndrome. Replacing the mis-transcribed interval with [1.21, 13.38] leaves Baratta et al.'s positive conclusion (p = 0.023) intact, and four additional studies [40, 41, 43, 44] support Statement 1.6.

## Falsification checks & alternative explanations

Could the 1.06-5.74 interval arise from an asymmetric bootstrap interval or Cox model nonlinearity? No: Baratta et al. [42] used standard multivariable Cox regression and published a symmetric log interval [1.21, 13.38] around HR 4.02 (asymmetry z = 0.0014). Two minor presentation errors also appear in PMC10198034 without affecting consensus results. Table 2 prints "Consensus statements on MAFLD and risk of CKD" instead of "CVD", matching template reuse from companion CKD Delphi paper PMC10282675 (published 2023-02-23 by overlapping authors and identical methodologists). Fig. 1 labels Round 2 as November 2022 while Methods text states completion by 30 October 2022, and the Abstract heading prints "Conculsions". Table 1 sums of 101% in specialty and age rows come cleanly from integer rounding of k/52 percentages.

## Limitations & scope of verdict

Individual Delphi vote matrices from the two Google Forms surveys are available on request from the corresponding author and were not deposited, so respondent-level paired trajectories could not be executed. Cited external trials NCT03723252 (completed 2024-03-28 post-publication) and NCT04036357 (PLINIO observational cohort [40]) belong to outside studies and are not primary trial outcomes of this consensus paper. In this runtime, the consigliere MCP server was inactive, so governance checks operated under repository rules and workspace gates without live sovereign-kernel calls.

## License & AI-assistance disclosure

This audit report, repro.py, and mechanism diagram are released under CC0-1.0, and accompanying code artifacts follow Apache-2.0 where applicable in this repository. Initial extraction, statistical verification, and manuscript drafting were performed with AI assistance using model identifier antigravity-hourly, with every quote, SHA-256 hash, and test output verified directly against canonical sources.
