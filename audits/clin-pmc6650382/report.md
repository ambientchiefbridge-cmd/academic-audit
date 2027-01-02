# Audit Report: CYP2D6-guided opioid therapy improves pain control in CYP2D6 intermediate and poor metabolizers: a pragmatic clinical trial.

- Work ID: `clin-pmc6650382`
- Track: `clinical-trials`
- DOI: `10.1038/s41436-018-0431-8`
- PMCID: `PMC6650382`
- Journal: Genetics in medicine : official journal of the American College of Medical Genetics

## Target Work & Canonical Source Anchors

The target is a 2019 pragmatic proof-of-concept trial of CYP2D6-guided opioid prescribing for chronic pain, published in Genetics in Medicine. The trial enrolled 375 participants from seven University of Florida Health primary care clinics, with 235 in the CYP2D6-guided arm and 135 in the usual care arm (Table 1 headers; Results, study participants). The canonical source is the PubMed Central JATS XML, recorded as `pmc_pmc6650382`, and the audit used the article body, Table 1 and Table 2 from that XML. The registry record NCT02335307 was also present in the source cache; it was read but not sealed (see below).

The article contains two numeric tables and many count-and-percentage pairs in the results text. Table 1 gives baseline characteristics by arm with counts and whole-number percentages, arm headers n = 235 and n = 135, and p values. Table 2 gives CYP2D6 phenotypes by genotype and by genotype plus inhibitor use, with the header n = 343. The three figures are image files whose underlying data were not retrieved, so no value was read from a figure. The supplementary tables (S1 to S6) and the supplementary figure were not retrieved.

The article's abstract restates the sample sizes 235 and 135, the 45 IM/PM participants on tramadol or codeine, and the 24% versus 0% response comparison. These agree with the results text and with Table 1 where they can be compared.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages of Table 1 (all blocks), the two printed percentages of Table 2 and the count-and-percentage pairs of the results text: the 30% reduction responder counts, the pharmacotherapy change counts, the usual-care genotyping count, and the follow-up and baseline completion counts. Also audited are the printed Table 1 p values and the overall means (age 59 years and composite pain intensity 6.55) against the arm means in Table 1.

Verbatim quotes used as source locators were produced by `desk quote`. Representative examples: the Table 2 locator reads "PM 18 (5.3) 66 (19.2) IM 17 (5.0) 55 (16.0) NM 294 (85.7) 208 (60.6) Other b 14 (4.1) 14 (4.1)" within table-wrap T2. The results locator for the oxycodone subgroup reads "4 of 44 [7%]" and "1 of 10 [9%]" within the change-in-pain-intensity paragraph. The methods quote used in every clean check reads "Baseline characteristics were compared between CYP2D6-guided and usual care arms using a two-sample t-test, chi-square analysis, or Fisher's exact test as appropriate."

## Deterministic Forensic Verification

The contingency and subgroup checks sealed here cover 26 checks in total: 6 sealed findings (claimed as FINDING_CONFIRMED) and 20 reproduced-clean checks. Every printed count, header n, printed percentage and printed p value entered a check through an input binding.

Percentages. 92 printed percentage cells were run. 89 reproduced at their printed precision and 3 did not: the Table 2 PM genotype percentage (chk-1), and the two oxycodone percentages in the results text (chk-12 and chk-13). The Table 1 count-sum blocks reconcile: race 183 + 41 + 11 = 235 and 80 + 44 + 11 = 135; duration 13 + 90 + 132 = 235 and 18 + 64 + 53 = 135. The Table 2 genotype column sums to 343 (18 + 17 + 294 + 14), and the genotype plus inhibitor column sums to 343 (66 + 55 + 208 + 14).

Sealed findings.

- chk-1, Table 2 PM genotype: 18 of 343 is 5.248%, which rounds to 5.2, not the printed 5.3. The gap between the printed 5.3 and the exact 5.248 is 0.052 points, beyond the 0.05 half-unit tolerance. At n = 343 no integer count gives 5.3% (18.0 to 18.35 would be needed). Count 18 gives 5.3% only with a denominator between 337 and 342. No single denominator reproduces the whole genotype column: at 340, the NM row would read 86.5%, against the printed 85.7%. The footnote states that two usual-care participants who refused genotyping are not shown, which does not change the column total of 343. Tier 3, does not affect the headline.
- chk-12, oxycodone subgroup, CYP2D6-guided arm: 4 of 44 is 9.1%, printed 7%. The printed percentage is reproduced by a count of 3 at n = 44, or by a denominator between 54 and 61 for the count 4. The sum of the two printed oxycodone denominators (44 + 10 = 54) gives 4/54 = 7.4%, which would reproduce the printed value. That denominator is not printed as a total, and it conflicts with the 47 oxycodone participants the same paragraph states (chk-26), so it does not clear the check. Tier 3, does not affect the headline.
- chk-13, oxycodone subgroup, usual care arm: 1 of 10 is 10.0%, printed 9%. No integer count at n = 10 gives 9%. The printed value is reproduced by 1 of 11 (9.1%). Tier 3, does not affect the headline.
- chk-11, Table 1 other-opioid row: counts 32 of 235 (guided) and 8 of 135 (usual care) give Pearson chi-square p = 0.0218, Yates-corrected p = 0.0340, Fisher exact p = 0.0236, and likelihood-ratio p = 0.0168. None rounds to the printed p = 0.029 at three decimals. The decision at alpha = 0.05 is unchanged. The check is specified with the uncorrected chi-square (test_method chi2_uncorrected, the first form the paper names). The methods name chi-square analysis or Fisher's exact test "as appropriate", and neither the Yates-corrected nor the Fisher form reproduces the printed value either. Tier 3, does not affect the headline.
- chk-24, weighted mean of composite pain intensity: arm means 6.50 (n = 235) and 6.59 (n = 135) give a weighted mean of 6.533 across 370 participants, which lies 0.017 below the printed overall 6.55 and outside the 2 x 0.005 tolerance. With printed-precision bounds the implied mean lies between 6.528 and 6.538. The unweighted average of the two arm means is 6.545, which rounds half up to 6.55, so averaging the arms without weights is a benign route to the printed value; the paper does not state it. Tier 3, does not affect the headline.
- chk-26, oxycodone subgroup size: the paragraph opens with "the 47 IM/PMs prescribed oxycodone at baseline", but its two arm denominators are 44 and 10, which add to 54. Each participant is in one arm, and follow-up losses could only lower the sum. The two parallel subgroups do add up (29 + 16 = 45 and 51 + 19 = 70). Tier 2, does not affect the headline.

Sibling conservation check. The age mean was run on the same table. Arm means 58 (n = 235) and 59 (n = 135) give a weighted mean of 58.36 across 370, against the printed 59 (gap 0.64, inside the 2 x 0.5 = 1.0 tolerance). This passes (chk-25).

Leads from the pre-screen. Three count-and-percentage leads were raised: Table 2 PM 18 (5.3), "4 of 44 [7%" and "1 of 10 [9%". All three are sealed above (chk-1, chk-12, chk-13).

Pain duration, unsealed. The Discussion says "most patients (91%) experienced pain for over a year". The Table 1 duration rows over one year add to 339 of 370, or 91.6%, which rounds to 92. The sentence states no denominator, and the count has to be built by adding four cells, so no check was sealed.

Reproduced-clean checks. Table 1 blocks sex, race, duration, pain indication, opioid use, non-opioid analgesic use and comorbidity were run as contingency checks with arm denominators. Table 2 was run as three checks (the failing PM row, the passing rows, and the drug column). The text pairs were run as ten checks (chk-14 to chk-23) with one check per sentence. The ten passing text checks are within the limit of 10 per table for single-row checks.

Table 1 p values that were recomputed but not sealed: the chi-square p values for 2x2 rows reproduce at three decimals, using Pearson chi-square, except Codeine (printed 0.219, reproduced by Fisher exact 0.2188) and Any opioid (printed 0.047, reproduced by Fisher exact 0.0470). The age and composite t-test p values lie inside the rounding range. These were not sealed as checks.

Rows run and sealed, counted from the sealed proof after the last change: 26 checks sealed, 96 printed table cells entered, 92 printed percentage cells, 3 percentage cells failing, 1 p value failing, 2 weighted means tested (1 failing, 1 passing), 1 subgroup total tested (failing).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed misses range from 0.02 to 2.1 percentage points or composite points: the Table 2 PM cell differs by 0.05 points, the pain composite mean by about 0.02, and the oxycodone percentages by 2.1 and 1.0 points, while the other-opioid p value differs from its nearest standard form by 0.005 to 0.011. For the Table 2 PM cell the exact percentage is 5.25% (with two decimals 5.2478%). For the oxycodone cells, the alternative readings are a count of 3 at n = 44 (giving 6.8%), or a denominator of 54 (giving 7.4%) for the guided arm, and a denominator of 11 for the usual-care arm. For the other-opioid p value, the range of p across the Pearson, Yates, Fisher and likelihood-ratio tests is 0.017 to 0.034, and the printed 0.029 sits inside that range but matches none of the four exactly. For the pain composite mean, the largest weighted mean reachable from the printed arm means at these arm sizes is 6.538.

Sensitivity of the headline. The paper's primary result is the adjusted change in composite pain intensity among IM/PMs prescribed tramadol or codeine (n = 29 and 16, with 7 of 29 and 0 of 16 reaching a 30% reduction). Every sealed discrepancy lies in a secondary, baseline, or descriptive value, not in that adjusted result. The adjusted P = 0.016 could not be recomputed from the printed summary data.

## Falsification Checks & Alternative Explanations

Alternative 1, other denominators for the percentage misses: for Table 2, no single denominator reproduces the whole genotype column; the alternatives listed above were tested and rejected. For the oxycodone percentages, the block sum of 54 explains the guided value only, and the usual-care value is not explained by any printed denominator. Alternative 2, missing data: the paper discloses that 370 of 375 completed baseline measures and that one participant with incomplete PROMIS data was excluded from the change analysis. Neither disclosure can lower the oxycodone denominators enough to reach 7% from a count of 4 or 9% from a count of 1. Alternative 3, p-value test: the paper names chi-square analysis and Fisher's exact test, and the Table 1 2x2 rows reproduce for most cells with one or the other. The other-opioid row matches neither. Alternative 4, adjustment: Table 1 p values are unadjusted baseline comparisons, as the methods describe; no correction is named, and none reproduces 0.029. Alternative 5, overall mean population: the 6.55 could refer to the 344 analysed participants, but those are post-baseline completers and the paper reports the composite as the study population's baseline mean, so the check uses the 370 baseline participants.

Registry. The cached ClinicalTrials.gov record (NCT02335307, titled IGNITE proof of concept) registers as its primary outcome "change in overall pain score" measured with PROMIS instruments for the whole cohort, with an actual enrollment of 505. The paper's stated primary outcome is the composite pain intensity change among IM/PMs prescribed tramadol or codeine, measured with Pain-CHOIR items, in a 375-participant analysis. The record is the current version and not an archived one, so registration history cannot be compared. The difference is reported here and not sealed.

Items not tested: the adjusted regression results and their confidence intervals, the 30% reduction analysis beyond its counts, the Figure 2 and Figure 3 outcome plots, the Supplementary Tables S1 to S6, and the cluster design's effect on the degrees of freedom. The statement that 93% had back or arthritis pain cannot be recomputed from the printed counts.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on six sealed items, five of tier 3 and one of tier 2 (the oxycodone subgroup size), none affecting the headline. Reproduction is at printed precision only; the checks do not recompute the adjusted regression, which depends on covariates reported in supplementary tables not retrieved. The figures were not digitized. The registry record is a current version, and the registered and published outcomes differ in wording and population, which is reported without a finding. Statements in the text about the PROMIS and Pain-CHOIR instruments are not tested against the instrument definitions.
