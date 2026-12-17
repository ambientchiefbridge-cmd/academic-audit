## Target Work & Canonical Source Anchors

This audit examines Saintila J, Morales-García WC, Calizaya-Milla YE, Ruiz Mamani PG, Huancahuire-Vega S, Calizaya-Milla SE, and Ramos-Vera C (2023), "Psychometric evaluation and invariance of the Spanish version of the Block Fat Screener (BFS-E) in university students," published in Frontiers in Psychology (DOI 10.3389/fpsyg.2023.1055468, PMCID PMC10083298, PMID 37051603). The canonical source anchored in source_snapshot.json is the PubMed Central JATS XML retrieved from NCBI E-utilities (source_id pmc_pmc10083298). Crossref metadata and OpenAlex record W4360985370 confirm no editorial notices, retractions, or corrections as of December 17, 2026. Editorial metadata extracted from the JATS front matter record Daniel Rodriguez as handling editor, received date 2022-10-31, accepted date 2023-02-24 (116-day turnaround), and publication date 2023-03-27.

## Audited Claims & Verbatim Quotes

Eight deterministic checks anchor directly to JATS XML sections and tables:

1. Sex factorial invariance endpoint contradiction (chk_01_sex_invariance_omitted, claim_consistency mode endpoints): The title promises invariance testing, and Statistical analysis (.//sec[@id='sec8']) states: "Finally, factorial invariance was analyzed according to sex using a restrictive progressive step ( Vandenberg and Lance, 2016 )... First, a reference or configural model (M1) was established... Second, metric invariance (M2)... Third, structural invariance was analyzed...". Discussion (.//sec[@id='sec14']) states: "It is important to consider that the present study examined invariance in relation to sex. The factor structure at the four levels (configural, metric, strict, and scalar) remained stable for both males and females, therefore, the items measure similarly the latent trait for both groups ( Campo-Arias and Oviedo, 2008 ; Dunn et al., 2014 )." Conclusion (.//sec[@id='sec16']) states: "In conclusion, the BFS-E has shown adequate psychometric properties and gender invariance in the population of Peruvian university students". Conversely, Results and Tables 1 to 6 contain zero multi-group fit indices, and Limitations (.//sec[@id='sec15']) states: "In addition, it was not possible to analyze gender differences using invariance."

2. Table 1 residence partition mismatch (chk_02_table1_residence_flow, claim_consistency mode flow): Results (.//sec[@id='sec9']) reports "A total of 5,608 (46.7% men and 53.3% women) aged 18–36 years ( M = 21.21 years and SD = 3.41) participated." Table 1 (.//table-wrap[@id='tab1']) lists "Place of residence Urban 3,938 (70.2) Rural 1,671 (29.8)".

3. Engineering student percentage mismatch (chk_03_faculty_eng_pct_mismatch, claim_consistency mode matched): Table 1 reports "Engineering and architecture 1722 (30.7)", whereas Results (.//sec[@id='sec9']) reports "30.78% were engineering and architecture faculty students".

4. Clean baselines verified across the same canonical XML: Table 1 Gender partition sums to 5,608 (2,619 + 2,989, chk_clean_table1_gender_flow); Table 1 Faculty of study sums to 5,608 (1,795 + 1,722 + 1,526 + 565, chk_clean_table1_faculty_flow); CFA RMSEA matches exact chi-square and df = 103 at N = 5,608 for both the two-factor model (4,175 -> 0.08397 vs. 0.084, chk_clean_cfa_2factor_rmsea) and unifactorial model (3,163 -> 0.07279 vs. 0.073, chk_clean_cfa_1factor_rmsea); and unifactorial ordinal alpha = 0.94 across 16 items satisfies upper bound <= 1.0 (chk_clean_alpha_unifactorial).

## Deterministic Forensic Verification

Running claim_consistency in endpoints mode flags the omitted sex factorial invariance endpoint (CLAIM_CONSISTENCY_MISMATCH). Neither Results nor any table reports configural, metric, scalar, or strict model comparisons between males (n = 2,619) and females (n = 2,989), and the Limitations section explicitly reverses Discussion and Conclusion.

In flow mode on Table 1, Urban (3,938) plus Rural (1,671) sums to 5,609 against stated n = 5,608 (CLAIM_CONSISTENCY_MISMATCH). In matched mode, 30.7% in Table 1 (1,722 / 5,608 = 30.706%) disagrees with 30.78% in Results beyond combined rounding tolerance (|30.78 - 30.70| = 0.08 > 0.055; disjoint rounding boxes [30.65, 30.75] vs. [30.775, 30.785]).

Additional arithmetic recomputations from Table 2, Table 3, Table 4, and Table 5 outside the 42 fixed kernel modes reveal five further structural discrepancies recorded in examination_inventory:

- Unifactorial CFA AVE: Table 4 and Results report AVE = 0.53 (threshold > 0.50). Computing mean(lambda^2) across all 16 Table 4 unifactorial loadings (0.614 through 0.631) yields 7.941893 / 16 = 0.496368 (rounding interval [0.4952, 0.4975]), which falls below 0.50. While unifactorial McDonald omega (0.9395 vs. 0.94) and Hancock H (0.9484 vs. 0.95) reproduce cleanly from those loadings, the Table 4 two-factor loadings yield omega = 0.8877 (F1) and 0.9121 (F2) and H = 0.8953 (F1) and 0.9272 (F2), contrasting with six identical printed entries of 0.84. Moreover, both the one-factor and two-factor CFA models report df = 103 (expected df = 104 for 16 items without correlated residuals), and Statistical analysis specifies RMSEA < 0.05 while the accepted unifactorial model reports RMSEA = 0.073 (90% CI 0.071 to 0.075).
- EFA variance explained: Abstract reports "63% of the cumulative variance" and Results reports "43% of the cumulative variance for the first factor and 21% for the second factor" (and EFA AVE = 0.50). In Table 3, unifactorial mean(h2) is 6.13 / 16 = 38.31%, and two-factor mean(h2) is 6.80 / 16 = 42.50%, with every two-factor h2 matching F1^2 + F2^2 (orthogonal identity) despite Methods stating oblique promax rotation.
- Questionnaire and item-label mismatches: Statistical analysis in Results swaps item labels ("item 6 (Fried chicken)" and "item 16 (Pizza)") relative to Table 5 (Item 3 is Pollo frito, Item 6 is Tocino o salchicha, Item 10 is Pizza, Item 16 is Helado). Translation methods claim items 8 (margarine/butter/oil) and 9 (eggs) were merged to yield 16 items, yet Table 5 retains them as separate items 8 and 9. Table 1 caption also refers to "telehealth program participants (n = 5,608)", matching a separate Digital Health article caption by overlapping authors (PMC9537489, October 2022, n = 78 university staff).

## Counterfactual Mechanism & Sensitivity Analysis

![Audit Mechanism Diagram](diagrams/mechanism.svg)

Under the assumption of zero missing residence observations (consistent with Gender, Marital status, Faculty, and Dietary regimen all summing to exact n = 5,608), changing Rural residence from 1,671 to 1,670 restores total n = 5,608 while keeping 1,670 / 5,608 = 29.78% rounded to 29.8%. Changing Results engineering share from 30.78% to 30.71% (exact 1,722 / 5,608 = 30.706%) reconciles prose and Table 1. For the sex-invariance contradiction, no counterfactual parameter adjustment can reconcile Discussion's claim of four-level male-female stability with Limitations' statement that gender invariance could not be analyzed and the complete absence of multi-group model outputs. On Table 4, holding standardized unifactorial loadings fixed reduces AVE from 0.53 to 0.4964, which reverses the stated AVE > 0.50 convergent validity claim.

## Falsification Checks & Alternative Explanations

Rounding and denominator sensitivity checks were applied across all metrics:

- RMSEA reproducibility passed under both (N - 1) and N denominators (0.08397 / 0.08396 vs. 0.084; 0.07279 / 0.07278 vs. 0.073).
- Rounding-box interval checks on Table 4 unifactorial loadings place AVE within [0.4952, 0.4975], strictly below 0.50 across every possible underlying value.
- Literature and Crossref screening confirmed zero retractions across 38 extracted DOIs (with one DataCite/Crossref 404 DOI for ref20, which exists under the cited authorship) and verified that sibling paper PMC10915028 (2024, n = 6,642) shares ethics protocol 2021-CEUPeU-0009, while PMC9537489 shares the telehealth caption wording. No LLM prompt residue patterns were detected (0 hits). No claim of author intent is made; the combined pattern is consistent with unedited draft synthesis across manuscript sections.

## Limitations & Scope of Verdict

No raw participant microdata, correlation matrix, R/lavaan analysis scripts, or supplementary files are archived with PMC10083298; Results only states raw data are available on request. Consequently, EFA and CFA models could not be re-estimated from individual-level item responses (0 to 4). The FINDING_CONFIRMED (tier1_headline_structural, affects_headline) verdict rests on deterministic contradictions within published text and tables, primarily the unsubstantiated and self-contradicted gender invariance conclusion and arithmetic/percentage inconsistencies in Table 1, alongside Table 3 and Table 4 metric discrepancies documented above.

## License & AI-Assistance Disclosure

This audit report is released under CC0-1.0, and accompanying verification tooling and schema definitions in this repository are licensed under Apache-2.0. Structured extraction, numerical checks, and drafting were assisted by antigravity-hourly, with every quoted passage, table cell, and recomputed statistic verified deterministically against the archived PMC10083298 JATS XML.
