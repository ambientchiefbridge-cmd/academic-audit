# Independent Verification Audit: appl-pmc6829981

Verdict: FINDING_CONFIRMED (CONTINGENCY_MARGIN_IMPOSSIBILITY)

## Target Work & Canonical Source Anchors

This audit evaluates "Evaluation of the impact of calorie labeling on McDonald's restaurant menus: a natural experiment" by Joshua Petimar, Maricelle Ramirez, Sheryl L. Rifas-Shiman, Stephanie K. Linakis, Jewel Mullen, Christina A. Roberto, and Jason P. Block, published in The International Journal of Behavioral Nutrition and Physical Activity (2019; 16:99, DOI 10.1186/s12966-019-0865-7, PMID 31684961, PMCID PMC6829981, OpenAlex W2987631967). The manuscript was received 2019-04-02, accepted 2019-10-21 (202-day review turnaround), and published 2019-11-04.

All seven JATS contrib entries carry contrib-type="author"; zero handling editors are recorded in the canonical XML, so work_meta.editors is empty. The canonical source file is the NCBI Entrez E-utilities JATS XML fetched from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6829981&retmode=xml` (116,360 bytes; SHA-256 `eddbc580f9ea6dbe1ffa44a90ae90609cec31bab0c20a3143d950ca5bd53773f`), retrieved 2026-12-22T20:30:17Z (2026-12-22 14:30:17 CST). OpenAlex metadata lists is_retracted as false, and Crossref reports no update-to or updated-by correction or retraction notices.

Queue priority scoring linked this work via same_funder metadata (National Heart, Lung, and Blood Institute; NHLBI NIH HHS) to four prior confirmed audits (`appl-pmc4679830`, `prec-pmc10954546`, `prec-pmc8387338`, and `psyc-pmc8939766`) and one clean audit (`nutr-pmc13138925`, which also shares Harvard Medical School and Harvard Pilgrim Health Care Institute). None of those linked audits share any authors with PMC6829981. Because `appl-pmc4679830` involved grant-record contradictions, both NHLBI awards cited in PMC6829981 were queried in NIH RePORTER with exact project numbers: `K23HL111211` resolved to 5 records (PI: Jason Perry Block, Harvard Pilgrim Health Care, Inc., FY2013-2017), and `T32HL098048` resolved to 18 records (Harvard T.H. Chan School of Public Health, through FY2026).

## Audited Claims & Verbatim Quotes

Abstract and Results report the post-exclusion analytic sample sizes:

> "The study population after exclusions (Table 1 ) included 2971 adults (31% McDonald’s customers; mean age, 37.6 years [SD, 15.9]; 43% female), 2164 adolescents (41% McDonald’s customers; mean age, 16.3 years [2.7]; 48% female), and 447 children (41% McDonald’s customers; mean age, 8.2 years [3.1]; 51% female)."

Methods specify the exclusion criteria and complete-case adjustment set:

> "We excluded participants whose estimated or actual calorie intake exceeded 5000 cal (< 1% in all samples) and those who had missing data on any of the covariates in our main model ( n = 179 adults [6%], n = 115 adolescents [5%], n = 72 children [14%])."

Table 1 lists the four adult cell counts: `Pre ( n = 579) Post ( n = 343) Pre ( n = 1294) Post ( n = 755)`. Table 2 reports the primary adult difference-in-differences estimate as `−19 (−112, 75)`. Table 4 reports stratified subgroup counts and estimates:

> "Male 1707 −19 (− 122, 85) 1121 −81 (− 203, 41) Female 1264 −12 (− 130, 106) 1043 − 12 (− 115, 92)"

> "Obesity 889 −112 (− 282, 56) 284 −246 (− 500, 9) No obesity 2086 19 (− 67, 105) 1880 −30 (− 112, 52)"

Table 4 footnote c defines obesity deterministically as a binary partition:

> "Obesity defined as BMI ≥30 in adults and BMI-for-age-and-sex z score ≥ 1.645 in adolescents"

## Deterministic Forensic Verification

Six deterministic checks were executed through the repository kernel against the SHA-256-pinned JATS XML.

In `check_01_table4_adults_obesity_margin` (contingency), the Table 4 adult Obesity Status partition `[889, 2086]` sums to 2,975, which exceeds both the reported column cohort total of 2,971 and stated_subject_n of 2,971 by 4 participants (inflation ratio 1.0013). The kernel flags both `col_total_mismatch` and `pseudoreplicated_table_exceeds_subject_n` and returns `CONTINGENCY_MARGIN_IMPOSSIBILITY`.

Five companion control checks returned `REPRODUCED_CLEAN`. In `check_02_table4_adults_sex_control`, the Table 4 adult Sex partition (`1707 + 1264`) equals exactly 2,971. In `check_03_table4_adolescents_obesity_control`, the Table 4 adolescent Obesity Status partition (`284 + 1880`) equals exactly 2,164. In `check_04_table1_adult_total_n`, the four Table 1 adult cells (`579 + 343 + 1294 + 755`) sum to exactly 2,971. In `check_05_table2_adults_did_ci` and `check_06_table4_adol_white_ci`, reported difference-in-differences point estimates (-19 cal inside -112 to 75; -141 cal inside -291 to 10) satisfy CI containment and reproduce within 0.5 cal midpoint rounding tolerance.

![Sample-size conservation comparison between Table 1 and Table 4 in PMC6829981](diagrams/mechanism.svg)

Outside the primary Table 4 discrepancy, Table 1 pooled ages, pooled SDs, pooled adult calories (806.8 vs. 807 reported), pooled adolescent calories (745.4 vs. 746 reported), pooled child calories (694.4 vs. 694 reported), Table 1 vs. Table 4 sex/race bounds, Table 3 crude percentage differences, and all four Europe PMC open-access papers linked to first author Joshua Petimar's ORCID (`0000-0002-3025-5931`) showed zero competing-interest contradictions or additional arithmetic errors.

## Counterfactual Mechanism & Sensitivity Analysis

Because adult BMI is a continuous variable used as a covariate in the main complete-case model, every retained adult record has a single numeric BMI value falling either at or above 30 kg/m2 or strictly below 30 kg/m2. Under strict conservation, `N_obesity + N_no_obesity` must equal 2,971.

The observed +4 excess (0.13% of 2,971) represents a minimal sample-size perturbation. Even in a hypothetical sensitivity scenario where 4 adults were shifted or removed from either stratum (reducing `N_obesity` from 889 to 885 or `N_no_obesity` from 2086 to 2082), the effect on the adult obesity subgroup estimate (-112 cal, 95% CI: -282, 56; SE ~ 86.2) or no-obesity subgroup estimate (19 cal, 95% CI: -67, 105; SE ~ 43.9) would be negligible relative to confidence-interval widths of 338 cal and 172 cal. The primary adult difference-in-differences result (-19 cal, 95% CI: -112, 75) is unaffected.

## Falsification Checks & Alternative Explanations

Four falsification checks were evaluated before finalizing this finding.

First, Table 4 footnotes a, b, and c were inspected verbatim to confirm that neither Obesity Status nor the adult stratified models disclose missing data exemptions, overlapping definitions, or a different base cohort from the post-exclusion N = 2,971 sample. Second, Table 1 percentage cells for "Estimation of daily calorie needs" in the Children McDonald's Post column (`n = 59`: 46%, 34%, 16%, 4%) initially failed naive rounding checks for `n = 59`, because no integer divided by 59 rounds to 16% or 4%. This candidate finding was falsified and excluded: daily calorie needs estimation was not a covariate in the main complete-case model, and `n = 56` (3 missing responses) reproduces `[46%, 34%, 16%, 4%]` identically from integer counts `(26, 19, 9, 2)`. Third, the Children Other Chain Post column (`n = 85`: 44%, 35%, 18%, 3%) similarly resolves cleanly with item-level missingness (e.g., `n = 79` with counts `35, 28, 14, 2`). Fourth, all four omitted NIH/ORCID grant and competing-interest checks returned clean records; the funding text mentions an unrestricted grant from the McLaughlin Family Foundation not mirrored in Crossref FundRef metadata, which is a metadata omission rather than a competing-interest contradiction.

Plausible benign causes of the Table 4 adult obesity sum (2,975 vs. 2,971) include a single-digit typographical transcription error (such as 2082 transcribed as 2086, or 885 as 889) or an inadvertent SAS filtering omission in the obesity-stratified subgroup run (for example, omitting the `> 5000 cal` exclusion, which Methods notes affected `< 1%` of each sample).

## Limitations & Scope of Verdict

Individual-level receipt and survey data are not publicly deposited; the Data Availability statement requires executed data use agreements with Harvard Pilgrim Health Care. Accordingly, this audit cannot re-execute the underlying GEE regressions or inspect which 4 adult records account for the Table 4 Obesity Status surplus. Publisher HTML on BioMed Central returned a minimal redirect stub without table markup, so verification rests strictly on the canonical PubMed Central JATS XML returned by NCBI E-utilities (`efetch`). Additional file 1 (Tables S1-S4) was not audited. This verdict documents an objective arithmetic discrepancy between two published integers in Table 4 and the stated adult sample size; it makes no claim regarding the cause of the discrepancy.

## License & AI-Assistance Disclosure

Audit records, structured proof JSON payloads, and local SVG diagrams in this bundle are dedicated to the public domain under CC0-1.0. Any verification or reproduction scripts referenced from the repository are licensed under Apache-2.0. This audit was assisted by the automated `antigravity-hourly` agent workflow running deterministic Python verification checks from `tools/forensics/` against canonical public XML records, with final validation enforced by `tools/verify_audit.py`.
