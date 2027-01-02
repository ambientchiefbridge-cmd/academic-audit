# Audit Report: Remote versus in-person cognitive testing: the impact of visit modality on longitudinal cognitive outcomes in older adults.

- Work ID: `appl-pmc13728320`
- Track: `applied-econ`
- DOI: `10.1002/dad2.70530`
- PMCID: `PMC13728320`
- Journal: Alzheimer's & dementia (Amsterdam, Netherlands)

## Target Work & Canonical Source Anchors

- `pmc_pmc13728320` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13728320&retmode=xml` (SHA-256: `d8095fa501d8c4e87c2b6f079a8c7a9c690ae1fa8c1cc4cc84060963ecccffff`)

The study is a retrospective longitudinal analysis of 27,144 visits from 13,219 adults aged 65 or older at 37 Alzheimer's Disease Research Centers in the NACC network, between March 2020 and December 2024. Visits were in person (79.2%), by telephone (13.6%) or by video (7.2%). Linear mixed-effects models estimate the association of visit modality with standardized MoCA-22 and domain scores, with in-person visits as the reference. The full-text JATS XML was parsed for the abstract, prose, Table 1 and Table 2. The supplementary tables (S1 to S12) and figures were listed but not retrieved, so no value printed only there was examined.

## Audited Claims & Verbatim Quotes

The audited claims were the counts and percentages in Table 1 (sex, race, and baseline cognitive status), the visit-modality counts and shares in the Results and abstract, and the telephone and video coefficients with their confidence intervals in Table 2. The Table 1 quote used for the sex and race rows reads, in part, "TABLE 1 Participant characteristics at analytical baseline. Characteristics Total N = 13,219 ... Sex Female 7784 (58.9%) Male 5435 (41.1%) Race American Indian or Alaska Native 96 (0.7%) Asian 387 (2.9%) Black or African American 2263 (17.1%) White 10,224 (77.3%) Other/Unknown 249 (1.9%)". The Table 2 quote for the modality rows reads, in part, "Telephone 0.11 0.012 0.089, 0.14 <2.0E-16 Video-enabled 0.15 0.016 0.11, 0.18". The Results sentence on visit shares reads "Of 27,144 visits, 79.2% (n = 21,493) were conducted in person, 13.6% (n = 3685) by telephone, and 7.2% (n = 1966) were video-enabled."

## Deterministic Forensic Verification

Six checks were sealed. All six reproduce within the rounding of the printed values.

- `chk_1_sex_counts_percentages` (contingency, REPRODUCED_CLEAN): counts 7784 and 5435 sum to the printed N of 13,219. 7784/13,219 = 58.89% and 5435/13,219 = 41.11%, matching 58.9% and 41.1%.
- `chk_2_race_counts_percentages` (contingency, REPRODUCED_CLEAN): five race counts (96, 387, 2263, 10,224, 249) sum to 13,219. Each printed one-decimal share matches its count over 13,219.
- `chk_3_visit_modality_percentages` (contingency, REPRODUCED_CLEAN): visit counts 21,493, 3,685 and 1,966 sum to 27,144. Their shares 79.18%, 13.58% and 7.24% match the printed 79.2%, 13.6% and 7.2%.
- `chk_4_cognitive_status_percentages` (contingency, REPRODUCED_CLEAN): baseline cognitive-status counts 7,435, 573, 3,111 and 2,100 sum to 13,219. Each printed share matches its count over 13,219.
- `chk_5_telephone_coefficient` (regression consistency, REPRODUCED_CLEAN): coefficient 0.11 with SE 0.012 implies a 95% interval of about 0.087 to 0.135. The printed interval 0.089 to 0.14 lies within the rounding bounds of the printed coefficient and SE.
- `chk_6_video_coefficient` (regression consistency, REPRODUCED_CLEAN): coefficient 0.15 with SE 0.016 implies a 95% interval of about 0.119 to 0.181. The printed interval 0.11 to 0.18 lies within the rounding bounds.

Rows tested, counted after the last change: the contingency checks covered 2 categories (sex), 5 categories (race), 3 categories (visit type) and 4 categories (cognitive status), with 14 printed percentages in total; all 14 matched. The regression checks covered 2 printed coefficients; both matched. Six checks in total, all clean.

Other arithmetic checked by hand and not sealed: the exclusions (2,021 for MoCA validity plus 647 for battery) total 2,668, and 15,887 minus 2,668 gives 13,219, as stated. The remote visits 3,685 plus 1,966 give 5,651, and the validity counts 5,075, 570 and 6 sum to 5,651. The remote share 5,651/27,144 is 20.82%, matching the abstract. The MoCA-22 conversions (0.10 to 0.12 approximately 0.45 to 0.54 points; 0.13 to 0.15 approximately 0.58 to 0.67 points) imply a scale SD of about 4.5 points, which is consistent across the two statements.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verification asks whether the printed counts and shares could come from different underlying counts. For each table, the counts were tested against the printed denominator, and the printed shares were compared with the ratio at the printed decimal precision. No alternative denominator was needed: each table's counts sum exactly to the printed total. Under a different denominator, for example 13,218 or 13,220 for the sex row, the female share would be 58.90% or 58.88%, which still rounds to 58.9%, so the rounding check alone cannot exclude a one-person difference. The counts sum exactly, so a one-person error would need to fall in two cells at once.

For the two coefficients, the printed SE and interval were tested for consistency. A coefficient of 0.11 with an SE of 0.012 gives an interval whose upper bound, about 0.135, is close to the printed 0.14 once the coefficient and SE are allowed their rounding ranges. The same holds for the video row. Neither check shows that the reported effects are inflated or deflated by the interval construction.

The sensitivity models (Table S4 to S8, not retrieved) were described in the text as giving consistent coefficients (telephone 0.10 to 0.12; video 0.13 to 0.15). These figures are internally consistent with the primary coefficients and with each other, but the underlying tables were not available to test.

## Falsification Checks & Alternative Explanations

Alternative explanations for a mismatch in the Table 1 shares include a different denominator (missing or unknown values) and a rounding convention. Table 1 prints no missing-data footnote, and each row sums to the printed total, so neither explanation was needed. Alternative explanations for the regression checks include a t distribution with few degrees of freedom and a CI based on a different SE. The printed interval is symmetric around the coefficient at the printed precision, which is what a Wald interval from a single SE would give, so no alternative was required to reproduce it.

Items reported and not sealed. First, the Model 5 coefficient of 0.093 with SE 0.017 and p = 2.5E-08 is internally consistent: z = 5.47 gives a two-sided p of about 4.5e-8, inside the rounding range of the printed values. The accompanying statement that 2,735 participants contributed 13,219 visits cannot be checked from the printed sample flow, and the count of 13,219 equals the full sample's participant count. A reviewer should confirm it against the Model 5 sample table. Second, the Cohen's d values (0.21 to 0.26) and their intervals are not recomputable from the printed coefficients without the outcome standard deviations. Third, the p values for the covariate rows and Models 2 to 5 depend on degrees of freedom that are not printed, so they could not be tested.

## Limitations & Scope of Verdict

The verdict covers the full-text XML of the paper, the printed abstract, Results text, Table 1 and Table 2. The supplementary files and Figures 1 to 3 were not retrieved. The verification confirms arithmetic and internal consistency of printed values. It does not test the causal interpretation of the modality effects, the selection into remote visits (which the paper itself flags as a limitation), or the accuracy of the underlying cognitive data. The effects reported are small (about half a MoCA point) and the paper states this. Checks sealed: 6 in total, all REPRODUCED_CLEAN. Items reported and not sealed: the Model 5 visit count, the Cohen's d values, and the covariate and sensitivity-model p values.
