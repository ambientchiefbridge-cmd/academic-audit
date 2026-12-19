# Forensic Audit of PMC10718084 (Winquist et al., 2023)

## Target Work & Canonical Source Anchors

This audit evaluates "Case-Cohort Study of the Association between PFAS and Selected Cancers among Participants in the American Cancer Society's Cancer Prevention Study II LifeLink Cohort" by Andrea Winquist, James M. Hodge, W. Ryan Diver, Juan L. Rodriguez, Alyssa N. Troeschel, Johnni Daniel, and Lauren R. Teras, published in Environmental Health Perspectives (2023, volume 131, issue 12, elocation 127007, DOI 10.1289/ehp13174, PMCID PMC10718084, PMID 38088576, OpenAlex W4389687717).

The publisher review history records receipt on 2023-04-17, revision receipt on 2023-10-31, acceptance on 2023-11-06, and electronic publication on 2023-12-13 (203 days from receipt to publication). All seven contributors are listed as authors with no handling editor listed in the JATS XML. Funding disclosures cite the U.S. CDC and ATSDR, with CPS-II cohort support from the American Cancer Society, and authors declare nothing to disclose. Neither OpenAlex nor PubMed records a retraction, correction, or erratum notice for this article.

The canonical anchored record in `source_snapshot.json` is the Europe PMC / NCBI E-utilities JATS XML (`pmc_pmc10718084`, SHA-256 `578ac1277e92ec14e13488c502f0f25bf6ddc3fb37de9c95fb51ca0a8a44a7a3`). Supplemental PDF files (`ehp13174.s001.acco.pdf`, 34 pages, and `ehp13174.smcontents.508.pdf`, 3 pages) and three article figures (`ehp13174_f1.png` through `ehp13174_f3.png`) were downloaded separately for local inspection and not committed to the repository.

Catalog association metadata lists no confirmed findings among linked works (`confirmed_links` empty). Clean links include `Lauren R Teras` (`nutr-pmc12349718`), `National Center for Environmental Health` (`nutr-pmc11318511`), and four Environmental Health Perspectives articles (`appl-pmc9480977`, `nutr-pmc10246497`, `nutr-pmc13347653`, and `nutr-pmc6792381`).

## Audited Claims & Verbatim Quotes

Three reported subcohort subset relationships in Table 2 violate basic subset bounds when paired with the total-cohort columns and histology definitions in the Methods and Table S1:

- Table 2 row 8 (`Pancreas- all`) lists `172` total cases (`81` women, `91` men) and `7` subcohort cases (`2` women, `5` men). Row 9 (`Non-islet cell carcinoma/neuroendocrine tumors`) lists `167` total cases (`78` women, `89` men) and `1` subcohort case (`1` woman, `0` men). Methods state: "For pancreatic malignancies we considered a subset that excluded islet cell tumors and neuroendocrine tumors, which originate from different cell types than the more common adenocarcinoma of the pancreas."
- Table 2 row 4 (`Transitional cell carcinoma of the bladder (TCC-B)`) lists `5` subcohort women and `4` subcohort men. Row 5 (`Transitional cell carcinoma of the bladder or kidney (TCC-BK)`) lists `6` subcohort women and `4` subcohort men. Row 1 (`Kidney-all`) lists `3` subcohort women and `1` subcohort man. Row 2 (`Renal cell carcinoma/adenocarcinoma (RCC)`) lists `3` subcohort women and `0` subcohort men. Table 2 footnote a confirms: "All cases that met the study inclusion criteria had PFAS measurements."

Clean anchor checks verify:

- Table 2 header states `total number of cases across all included cancer sites=3,762` across primary-site counts `158`, `401`, `786`, `1,610`, `172`, and `635`.
- Table 1 row 1 reports `999 (100)` overall, `499 (100)` women, and `500 (100)` men.
- Results and Abstract report female RCC per PFOA doubling as `HR per PFOA doubling: 1.54 (95% CI: 1.05, 2.26), p=0.027` and male CLL/SLL per PFHxS doubling as `HR per PFHxS doubling: 1.34 (95% CI: 1.02, 1.75), p=0.033`.

## Deterministic Forensic Verification

Three kernel checks using `supplement_conservation` (`denominator_conservation`) return `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY` for Table 2 subcohort counts, and four kernel checks return `REPRODUCED_CLEAN`.

1. Pancreas, both sexes (`chk_t2_pancreas_all_subset_impossibility`): Total excluded cases equal `172 - 167 = 5`. Because every subcohort case belongs to the full cohort, subcohort `Non-islet` (`1`) plus at most `5` excluded cases can total at most `6`, leaving an unexplained excess of `1` relative to the `7` reported subcohort `Pancreas- all` cases. Equivalently, implied non-subcohort `Non-islet` (`166`) exceeds `Pancreas- all` (`165`).
2. Pancreas, men (`chk_t2_pancreas_men_subset_impossibility`): Total excluded male cases equal `91 - 89 = 2`. Subcohort male `Non-islet` (`0`) plus at most `2` excluded cases sums to `2`, falling `3` short of the `5` reported male subcohort `Pancreas- all` cases (implied non-subcohort `89 > 86`). Women alone satisfy the bound (`2 - 1 = 1 <= 81 - 78 = 3`).
3. Women subcohort TCC-BK vs kidney (`chk_t2_tccbk_women_subset_impossibility`): Table S1 defines `TCC-B` and `TCC-BK` with identical ICD-O codes (`8120, 8122, 8130`), while `RCC` uses disjoint codes (`8010, 8260, 8310, 8312, 8317, 8318, 8323`). Footnote a restricts each participant to a single first incident cancer. Therefore, subcohort kidney TCC must lie within non-RCC kidney. Among women, `TCC-BK` minus `TCC-B` implies `6 - 5 = 1` kidney TCC case, whereas `Kidney-all` minus `RCC` leaves `3 - 3 = 0` non-RCC kidney cases (shortfall `1`). The full cohort satisfies this bound (`47 <= 49`, with `22 <= 23` women and `25 <= 26` men).

Four core checks reproduce cleanly:

- Table 2 primary sites sum exactly: `158 + 401 + 786 + 1,610 + 172 + 635 = 3,762` (subcohort sum `105`).
- Table 1 subcohort totals sum exactly (`499 + 500 = 999`) across all seven demographic blocks, with age 65 or older at `792/999` (`79.28%`), college or higher at `448/999` (`44.84%`), never-smokers at `457/999` (`45.75%`), nondrinkers at `378/999` (`37.84%`), and non-Hispanic White at `981/999` (`98.20%`).
- Female RCC / PFOA `HR 1.54 (1.05, 2.26), p = 0.027` has geometric midpoint `1.540` (asymmetry z = `0.0015`) and implied Wald `p = 0.02725`.
- Male CLL/SLL / PFHxS `HR 1.34 (1.02, 1.75), p = 0.033` has geometric midpoint `1.336` (asymmetry z = `0.0215`) and implied Wald `p = 0.03356`.

Standalone verification in `repro.py` and supplemental checks outside the XML snapshot confirmed zero errors across all 11 body-text HR/CI/p tuples, all 656 HR/CI/p tuples in Tables S9 and S10, all three 5x5 Spearman matrices in Table S7 (positive semi-definite, minimum eigenvalues `0.2655`, `0.2367`, and `0.2959`), all detection percentages in Table S5, and all 13 cancer-type case-to-parameter ratios in Table S11. Visual inspection of Figures 1-3 matched Tables S9-S10 and captions.

![Table 2 subcohort subset impossibility and counterfactual mechanism](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Two simple reporting-level errors restore arithmetic consistency without altering cohort case totals or regression estimates:

For pancreas row 9, the printed subcohort counts `(1 total, 1 woman, 0 men)` satisfy the exact total-cohort exclusion ceiling if they represent the excluded subcohort cases rather than the included subcohort cases. Under that swap, included non-islet subcohort counts become `(6 total, 1 woman, 5 men)`, and excluded subcohort counts `(1 total, 1 woman, 0 men)` sit strictly below the cohort exclusions `(5 total, 3 women, 2 men)`.

For row 5 (`TCC-BK`) subcohort counts, the printed women-men split `(6 women, 4 men)` contradicts kidney counts `(3 - 3 = 0 women, 1 - 0 = 1 man)`. Shifting one subcohort `TCC-BK` case from women to men yields `(5 women, 5 men)`, giving `0` female and `1` male kidney TCC case, matching non-RCC kidney counts identically.

Neither counterfactual alters the regression models shown in Tables S9-S10 or Table S11, because Table S11 case counts for kidney (`156`), RCC (`107`), TCC-B (`385`), TCC-BK (`432`), and pancreas (`171`) match the full-cohort totals minus 1 to 5 covariate-missing cases, and both headline estimates sit on full-cohort cancer counts unaffected by these Table 2 subcohort cells.

## Falsification Checks & Alternative Explanations

Missing PFAS measurements cannot explain the Table 2 discrepancies because footnote a explicitly states that every eligible case had PFAS measurements. Dual-site counting of one participant with both bladder and kidney cancer cannot explain the female `TCC-BK` violation because footnote a excludes any participant with a previous diagnosis of another cancer during follow-up.

Overlapping histology codes cannot explain either violation. Table S1 confirms that `Non-islet` excludes codes `8150` and `8246` from `Pancreas- all`, and that `TCC` codes (`8120, 8122, 8130`) are disjoint from `RCC` codes (`8010, 8260, 8310, 8312, 8317, 8318, 8323`).

Three minor non-headline observations were checked and left outside the confirmed defect list: Table 2 row 9 prints the label "Non-islet cell carcinoma/neuroendocrine tumors" without repeating "excluding" before neuroendocrine tumors (clarified by Methods and Table S1), Table S3 (page 9, Males) prints serum collection year `1988` instead of `1998` for `43 (8.6)` men, and Table S4 `PFBS` prints `ICC = 0.857` and `CV_i = 0.473`, both reproducible from unrounded variance components inside the printed 3- and 4-decimal rounding bounds (for example `vw = 0.00257`, `ve = 0.000429`, `mean = 0.0438`).

## Limitations & Scope of Verdict

This audit establishes three deterministic subset violations inside Table 2 subcohort columns and classifies them as `tier2_table_arithmetic` with `headline_finding_impact` set to `does_not_affect_headline`. Without individual-level CPS-II LifeLink data, the audit cannot prove whether row 9 subcohort printed excluded counts or whether row 5 subcohort transposed one case between sexes. Those mechanisms are neutral arithmetic counterfactuals consistent with the published tables, not determinations of how the discrepancies arose.

Automated retraction screening returned HTTP 429 Too Many Requests for the 91 extracted reference DOIs, so reference-list retraction status remains inconclusive. Supplemental PDF checks ran locally outside the pinned `source_snapshot.json` hash and are recorded transparently as supplemental review.

Audit metadata and prose are licensed under CC0-1.0, verification code under Apache-2.0, prepared by `antigravity-hourly`.
