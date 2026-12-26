# Audit Report: Adverse Childhood Experiences and Electronic Cigarette Use among U.S. Young Adults (nutr-pmc10675573)

Verdict: FINDING_CONFIRMED (CONTINGENCY_MARGIN_IMPOSSIBILITY). One unweighted count in Table 2 fails both column-sum and cross-table row-sum conservation by 54 participants. All other Table 1 and Table 2 margin totals, and all 36 logistic regression odds ratios with 95% confidence intervals and p-values in Tables 3 and 4, pass internal algebraic checks.

## Target Work & Canonical Source Anchors

Target work: Afolakemi C. Olaniyan, Laura A. Nabors, Keith A. King, and Ashley L. Merianos, "Adverse Childhood Experiences and Electronic Cigarette Use among U.S. Young Adults," Toxics 11(11):907 (2023), DOI 10.3390/toxics11110907, PMCID PMC10675573, PMID 37999559, OpenAlex W4388408443. The article was received on 2023-10-10, revised on 2023-10-31, accepted on 2023-11-02, and published online on 2023-11-06 (23-day turnaround). The JATS XML lists Youssef Sari as Academic Editor with contrib-type="editor" at `/pmc-articleset/article/front/article-meta/contrib-group[2]/contrib` (distinct from the four author entries under `contrib-type="author"`).

Canonical source snapshot: NCBI PMC E-utilities JATS XML (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10675573&retmode=xml`), retrieved 2026-12-26 06:24:49 CST (2026-12-26T12:24:49Z), 142,922 bytes, SHA-256 `21c2f0d68c496265652f1593e083e1b8799f2330e69847215b62df00bcb2fc76`. OpenAlex reports `is_retracted: false` and Crossref reports no `updated-by`, `update-to`, or correction relation for DOI 10.3390/toxics11110907. Europe PMC reports `commentCorrectionList: null`.

Cross-audit associations from `priority_profile.json` link this work to prior audits through two major federal funding institutes: National Institute of Environmental Health Sciences (`appl-pmc12459635`, confirmed verdicts `REGRESSION_CI_STAT_IMPOSSIBILITY` and `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`; clean link `prec-pmc6776443`) and NIDA NIH HHS (`ml-pmc6544023` and `psyc-pmc6581260`, confirmed verdict `UNDECLARED_SUBSET_DEPENDENCE`; clean links `appl-pmc10986106` and `appl-pmc9082267`). Those links reflect broad agency-level funding rather than a shared author team, laboratory, or handling editor. The catalog also contains one unclaimed later article sharing corresponding author Ashley L. Merianos (`nutr-pmc13600172`, DOI 10.3390/epidemiologia7050127, 2026).

## Audited Claims & Verbatim Quotes

Table 2 (`/pmc-articleset/article/floats-group/table-wrap[2]`) reports cumulative ACE score column headers of `0 ACEs (n = 602)`, `1 ACE (n = 543)`, `2 ACEs (n = 378)`, `3 ACEs (n = 228)`, and `≥4 ACEs (n = 786)` (total N = 2,537). The Education Level block reads verbatim:

> Education Level High school graduate or less 255 (38.5) 222 (43.7) 172 (42.1) 97 (41.0) 413 (52.4) Some level of college education 200 (33.7) 205 (36.0) 138 (40.1) 86 (38.3) 217 (34.6) College graduate 147 (27.8) 116 (20.3) 68 (17.8) 45 (20.7) 102 (13.0)

Table 1 (`/pmc-articleset/article/floats-group/table-wrap[1]`) reports overall Education Level totals for the same N = 2,537 sample:

> Education Level 0.006 High school graduate or less 1159 (44.6) 897 (43.2) 262 (50.8) Some level of college education 900 (35.8) 718 (35.6) 182 (36.7) College graduate 478 (19.6) 420 (21.2) 58 (12.5)

Section 2.1 (`/pmc-articleset/article/body/sec[2]/sec[1]`) states that every analyzed participant had complete covariate data: "Specifically, of the 26,025 young adults aged 18-24 years who participated in the survey, 2556 had ACE data available for analysis. Of those, 2537 had current e-cigarette use and covariate data available and were included in the current study's analysis." Table 2's footnote (`/pmc-articleset/article/floats-group/table-wrap[2]/table-wrap-foot`) reads verbatim: "Notes: Abbreviations: ACEs, adverse childhood experiences; BRFSS, Behavioral Risk Factor Surveillance System; e-cigarette, electronic cigarette. a n refers to unweighted sample counts and weighted column percentages. b Unspecified category includes unknown and not sure. c Current other tobacco use is defined as current use of combustible cigarettes or smokeless tobacco products."

For control checks, Table 1 Sex reports `Male 1438 (55.4) 1124 (53.2) 314 (64.9) Female 1099 (44.6) 911 (46.8) 188 (35.1)`, Table 2 Current Other Tobacco Use reports `No 563 (96.5) 511 (93.6) 344 (90.9) 212 (93.5) 656 (85.3) Yes 39 (3.5) 32 (6.4) 34 (9.1) 16 (6.5) 130 (14.7)`, Table 3 reports adjusted `≥4 ACEs` as `2.73 (1.58-4.71) <0.001`, and Table 4 reports adjusted `Child Sexually Abused` (`Yes`) as `1.59 (1.01-2.53) 0.049`.

## Deterministic Forensic Verification

Running `verify_contingency` on Table 2's Education Level count matrix against the reported row totals from Table 1 (`[1159, 900, 478]`) and column totals from Table 2's header (`[602, 543, 378, 228, 786]`) produces `CONTINGENCY_MARGIN_IMPOSSIBILITY`. The matrix sums to 2,483 rather than 2,537. Specifically, row 1 (`Some level of college education`) sums to 846 (200 + 205 + 138 + 86 + 217) instead of 900, and column 4 (`≥4 ACEs`) sums to 732 (413 + 217 + 102) instead of 786. Both deficits equal exactly 54 participants.

All five Table 1 variable blocks (Sex, Race/Ethnicity, Education Level, Household Income Level, Current Other Tobacco Use) sum to 2,537 overall, 2,035 without e-cigarette use, and 502 with e-cigarette use, and every row total equals the sum of its two sub-cells. Five of six Table 2 variable blocks (Current E-Cigarette Use, Sex, Race/Ethnicity, Household Income Level, Current Other Tobacco Use) sum to the exact column headers (`602, 543, 378, 228, 786`) and to Table 1's overall row totals. Weighted column averages across Table 2 weighted by the cumulative ACE percentages reported in Section 3 (23.6%, 22.1%, 13.0%, 10.7%, 30.6%) match Table 1's overall weighted percentages within 0.07 percentage points for all 17 rows, including `Some level of college education` (35.81% implied vs. 35.8% printed in Table 1).

Across Tables 3 and 4, all 18 Table 3 and 18 Table 4 odds ratios and adjusted odds ratios exhibit symmetric 95% confidence intervals on the log-odds scale and Wald p-values consistent within rounding bounds (checked arithmetically in prose rather than as literal-bound `regression_consistency` entries in `proof.json`, because log-transformed coefficients and standard errors are not literally printed in the XML). All nine individual ACE unadjusted odds ratios in Table 4 also match the odds ratios implied by the weighted row percentages reported in the same table within 0.01 units. Five literal-bound control contingency checks (`t1_sex_margin_control`, `t1_education_margin_control`, `t1_other_tobacco_margin_control`, `t2_sex_margin_control`, and `t2_other_tobacco_margin_control`) are included in `proof.json` and all return `REPRODUCED_CLEAN`.

The diagram at `diagrams/mechanism.svg` compares the six Table 2 column sums for `≥4 ACEs` against the header `n = 786` alongside the weighted-to-unweighted share alignment for Education Level in that column.

![Table 2 margin conservation deficit and counterfactual digit-transposition check](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

A single digit transposition in the `≥4 ACEs` / `Some level of college education` cell, replacing printed `217` with `271`, accounts for the entire 54-participant deficit (`271 - 217 = 54`). Under `271`, column 4 sums to `413 + 271 + 102 = 786`, row 1 sums to `200 + 205 + 138 + 86 + 271 = 900`, and the matrix grand total returns to `2,537`.

Two independent internal checks reinforce that candidate explanation. First, the ratio of reported weighted column percentage to unweighted column share in the `≥4 ACEs` Education Level block is `0.997` for `High school graduate or less` (52.4% vs. 52.54%) and `1.002` for `College graduate` (13.0% vs. 12.98%). Under printed `217`, `Some level of college education` yields an unweighted share of 27.61% against weighted 34.6% (ratio `1.253`); under `271`, the unweighted share becomes 34.48% (ratio `1.004`). Second, five rows lower in the same `≥4 ACEs` column, the cell `≥USD 50,000` prints `217 (30.2)`, an identical three-digit count. On an unweighted chi-square basis (reported tests use complex-sample weights), the printed matrix yields chi-square = 50.8872 (`p = 3.0e-8`), whereas the counterfactual `271` matrix yields chi-square = 41.4612 (`p = 1.71e-6`).

## Falsification Checks & Alternative Explanations

We searched Table 2 footnotes, Table 1 footnotes, Section 2.1, Section 2.3, Section 3.2, and the Discussion for any mention of item-level missingness, education-specific exclusions, or imputed categories. No footnote or text passage discloses missing education counts; Section 2.1 explicitly states that all 2,537 included participants had covariate data available. We checked whether an erratum or corrigendum corrected Table 2 after publication using Crossref and Europe PMC metadata; none is recorded.

Three minor non-blocking editorial discrepancies also appear in the JATS XML: Section 3.3 labels four adjusted covariate estimates from Table 3 as `OR` rather than `AOR` while reproducing the exact adjusted values; Section 3 prose prints income range `USD 25,000-USD 49,000` whereas Table 1 prints `USD 25,000-USD 49,999`; and Section 1 prints `myocardial infection` in a list of cardiovascular outcomes. These wording differences do not trigger a kernel defect code and are noted solely for completeness.

Funding disclosures in JATS XML list National Institute of Environmental Health Sciences grant `R21ES032161` and National Institute on Drug Abuse grant `K01DA044313`. The Conflicts of Interest note states that the authors declare no conflict of interest. Crossref metadata cross-assigns both grant IDs to both NIH institutes, which differs slightly from the JATS XML pairing (`R21ES032161` under NIEHS, `K01DA044313` under NIDA) but involves no undisclosed commercial funder.

## Limitations & Scope of Verdict

The confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` verdict applies strictly to the arithmetic conservation of Table 2's printed unweighted Education Level counts. It does not assert that the regression models, weighted percentages, or substantive associations between ACEs and e-cigarette use are invalid. Because Table 2's weighted percentages and Table 1's row totals remain mutually consistent, the discrepancy is consistent with a localized typographical or digit-transposition error during table preparation rather than a sample-wide data error.

We did not download or re-execute the external 2021 CDC BRFSS microdata file because the authors did not deposit analysis code or exact SPSS Complex Samples recoding scripts. We also did not evaluate external preprint alignment or run full-text plagiarism comparisons against external corpora beyond the automated precheck SpinBot screen, which returned zero flags. The paper contains zero figure elements.

## License & AI-Assistance Disclosure

This audit record, structured proof payload (`proof.json`), source snapshot (`source_snapshot.json`), and SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under CC0-1.0. Any reusable verification and reproduction scripts in this repository are licensed under Apache-2.0.

This audit was drafted and executed with AI assistance under the contributor model identifier `antigravity-hourly`, using deterministic Python verification kernels from the repository's `tools/forensics/` suite against the SHA-256-pinned NCBI PMC JATS XML source. All quoted strings, counts, and kernel outputs were verified programmatically prior to submission.
