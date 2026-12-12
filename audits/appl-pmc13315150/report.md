# Academic Audit: Barriers for Secondary Hypertension Screening in the United States: A National Physician Survey (`appl-pmc13315150`)

## Target Work & Canonical Source Anchors

This audit examines Turcu et al., "Barriers for Secondary Hypertension Screening in the United States: A National Physician Survey," published in the Journal of the American Heart Association (2026;15:e049858; DOI `10.1161/jaha.126.049858`, `PMC13315150`, PMID `42216298`). The study surveyed active American Medical Association members across primary care, cardiology, endocrinology, and nephrology to identify self-reported barriers to screening for secondary hypertension, obtaining 425 completed responses from 633 response-eligible physicians (67% response rate; Figure 1).

Three canonical public source files anchor the bundle in `source_snapshot.json`:
1. `pmc_pmc13315150`: PMC JATS full-text XML retrieved via NCBI E-utilities (`sha256: f21857c766365c28b929d46e0e3bac505312c7fae688448f0de9f60437ed2f6f`).
2. `pmc_s3_main_pdf`: Open-access article PDF retrieved from the PMC Open Data S3 bucket (`PMC13315150.1.pdf`, `sha256: 4d2478466b5a654b7cdfdddd722ed3fc00537c0b7d94fb677b237aedf4d532ab`).
3. `pmc_s3_supp_s001`: Open-access Supplemental Material PDF retrieved from PMC Open Data (`JAH3-15-e049858-s001.pdf`, `sha256: 84ac1de3e74abb833fa30ec8cf7fb6498ca01d7b4a2527e49aabf05fd2676e38`), containing Survey Instrument Data S1 and Supplemental Tables S1 and S2.

No ClinicalTrials.gov registration or public raw survey dataset was deposited; the Data Availability statement notes that underlying data are available from the corresponding author upon reasonable request.

## Audited Claims & Verbatim Quotes

In the Results section ("Sample Characteristics", XML/PDF page 3), the article reports overall and sex-stratified years in medical practice immediately after summarizing respondent counts from Table 1:

> "Respondents included 230 (55.2%) men, 271 (63%) White, 101 (23.8%) Asian, and 24 (5.6%) Black physicians (Table). ... The mean number of years in practice since completing clinical training was 24.49 (+-13.64) years. On average, male physicians had been in practice longer than female physicians (means+-SD: 19.60+-11.62 years versus 15.68+-9.25 years, P <0.001)."

In Table 1 ("Respondent Characteristics"), the Sex distribution sums to 417 out of 425 total respondents (8 missing):
- Men: 230 (55.2%)
- Women: 177 (42.4%)
- Prefer not to answer: 10 (2.4%)

In Data S1 (Supplement page 7, item D10), the single survey question for practice duration reads:

> "D10. How many years have you been in practice since completing your last clinical training (residency or fellowship)?"

Orthogonal claims checked across the same sources include:
- Results (page 4) and Figure 2 bar chart (`JAH3-15-e049858-g003.jpg`): leading barriers cited as clinic visit time constraints (43.5%), poor ancillary support (29.4%), and testing-related logistics complexity (27.5%), down through patient satisfaction concerns (2.6%).
- Results (page 4) and Supplemental Table S2 (Supplement page 10): Medicare-covered practice association with poor ancillary support (aOR 2.02 [95% CI, 1.16-3.53]).
- Article Information (PDF page 7 and JATS front matter): "Received February 2, 2026; accepted May 1, 2026," published online May 29, 2026 (88-day review turnaround; PDF page 1 names Sula Mazimba, MD, MPH as Associate Editor, while JATS XML contains zero `<contrib contrib-type="editor">` entries).

![Subgroup Mean Conservation Failure Diagram](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Running the `table_ratio_and_subgroup` kernel (`mode="subgroup_weighted_mean_conservation"`) confirms a mathematical conservation violation (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`) in the reported years-in-practice statistics:

1. Weighted Mean Conservation Failure: Pooling Male (n=230, mean=19.60) and Female (n=177, mean=15.68) physicians yields 407 respondents (95.8% of the 425-respondent sample and 97.6% of the 417 reporting sex) with a combined weighted mean of 17.895 years. The reported overall mean of 24.49 years exceeds this combined subgroup mean by 6.595 years (maximum two-decimal rounding bound: 0.01 years).
2. ANOVA Pooled SD Conservation Failure: Applying the exact within-group plus between-group sum-of-squares identity across two-decimal rounding bounds gives a feasible pooled sample SD range of [10.8125, 10.8241] years (`df = 406`), contradicting the reported overall SD of 13.64 years by 2.82 years.
3. Passing Orthogonal Checks: Seven independent deterministic checks in `proof.json` pass without discrepancy: male subgroup GRIM feasibility (`n=230`, `mean=19.60`, integer sum 4508), female subgroup GRIMMER feasibility (`n=177`, `mean=15.68`, `sd=9.25`), Table 1 Sex contingency conservation (`230+177+10=417`; percentages exact to 1 decimal), Medicare ancillary support log-odds CI midpoint symmetry (`2.02 [1.16-3.53]`, implied midpoint 2.024, asymmetry z=0.0062), Figure 2 pixel-to-label bar geometry across all 11 horizontal bars (calibrated axis 319.5 px to 697.0 px spanning 0% to 50%, maximum discrepancy 0.156 percentage points within 0.580 tolerance), 88-day editorial review chronology, and full JATS XML scan for unedited AI prompt residue (0 hits).

## Counterfactual Mechanism & Sensitivity Analysis

Under exact partition conservation, an overall sample of 425 physicians with mean 24.49 requires `425 x 24.49 = 10,408.25` total practice-years. Because Male and Female subgroups already contribute `230 x 19.60 + 177 x 15.68 = 7,283.36` practice-years, the at most 18 remaining respondents (10 "Prefer not to answer" plus 8 missing sex in Table 1) would have to contribute 3,124.89 practice-years, an impossible mean of 173.60 years since completing residency or fellowship per respondent. Restricting the total denominator to the 417 physicians who answered the Sex item leaves only 10 remaining respondents, requiring 292.90 practice-years per physician.

Welch t-test sensitivity confirms that differential missingness on Question D10 among men and women cannot resolve the contradiction. Comparing `19.60 +- 11.62` against `15.68 +- 9.25` yields `t = 3.7888` (`df = 404.5`, `p = 0.000174`) at `(230, 177)`. Sustaining the paper's reported `P < 0.001` (`|t| > 3.31`) at the same sex ratio requires at least 311 responding men and women (`n=311` yields `p = 0.00104`). Even at that minimum 311-physician floor, maintaining an overall mean of 24.49 across all respondents still forces the remaining 18 physicians to average at least 138.4 years in practice (`(311 x (24.49 - 17.90)) / 18 + 24.49 = 138.4`), which remains physically impossible for living active physicians.

## Falsification Checks & Alternative Explanations

We evaluated four non-error explanations before confirming the finding:
1. Unreported non-binary or missing-sex respondents: Ruled out numerically above; even 18 individuals practicing 75 years post-residency (over age 100) could raise a 425-respondent pooled mean to at most `(7283.36 + 18 x 75)/425 = 20.31` years, leaving a 4.18-year deficit below 24.49.
2. Item-level missingness on D10: Excluded as a plausible explanation by the `P < 0.001` t-test floor (`n >= 311`) and the high item completion across Table 1 demographics (97.6% to 98.1% across Gender, Specialty, Setting, and Insurance).
3. Distinct variable mislabeling or column mixup: The ratio of the overall mean to the pooled sex-subgroup mean (`24.49 / 17.90 = 1.37`) and overall SD to pooled SD (`13.64 / 10.82 = 1.26`), roughly a 6.6-year shift, would arise if the overall line summarized a different numeric variable (for example, years since medical school graduation or a coding mismatch on D10 vs overall respondent age offset) while the stratified line reported post-training practice years. No note or erratum in the XML, PDF, or Crossref record discloses a distinct variable definition.
4. Separate external checks verified clean context: NIH RePORTER records confirm `1R01HL155834-01` and `1R01AG080516-01` belong to PI Adina F. Turcu at the University of Michigan; CMS Open Payments records for Turcu (`NPI 1235314816`, $4,761.96 from AstraZeneca across 2024 and 2025) match the paper's AstraZeneca advisor and investigator disclosure; all 36 PubMed-indexed references return zero retraction flags. Three minor text-to-table rounding differences appear outside the headline defect: Table 1 lists White race as `271 (63%)` against `271/425 = 63.76%` (`63.32%` over the 428 multi-select race checks, while Asian, Other, and Black use denominator 425 to one decimal place); Results text cites `25.4%` for training reliance where Table 1 reports `105 (25.2%)` out of 416; Results text summarizes Table S1 rows as `57.0%`, `11.1%`, and `71.6%` where exact sums are `234/411 = 56.93%`, `46/411 = 11.19%`, and `293/410 = 71.46%`.

## Limitations & Scope of Verdict

This audit inspected published text, tables, figures, supplemental survey forms, and external bibliographic, grant, and payment registries without access to individual-level respondent microdata (`Data S1` responses). Consequently, it cannot determine which underlying variable or R summary script generated the `24.49 +- 13.64` line versus the sex-stratified `19.60 +- 11.62` and `15.68 +- 9.25` figures, nor whether an underlying dataset column shift affects downstream multivariable models (`Table S2` does not adjust for years in practice, and Discussion states years in practice had no association with reported barriers). Within the published record, however, the inconsistency between overall and sex-stratified years in practice is an exact algebraic contradiction that cannot be explained by rounding, nonresponse, or undisclosed subgroups.

## License & AI-Assistance Disclosure

This audit report and bundle artifacts are dedicated to the public domain under CC0-1.0, and accompanying verification code and kernels are licensed under Apache-2.0. Forensic drafting, arithmetic checks, and bundle serialization were assisted by the Antigravity model pipeline (`antigravity-hourly`) against SHA-256-pinned canonical public sources.
