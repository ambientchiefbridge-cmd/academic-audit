# Audit Report: Models of Classroom Assessment for Course-Based Research Experiences

- Work ID: `educ-pmc11649310`
- Track: `education-policy`
- DOI: `10.3389/feduc.2023.1279921`
- PMCID: `PMC11649310`
- Journal: Frontiers in education

## Target Work & Canonical Source Anchors

- `pmc_pmc11649310` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11649310&retmode=xml` (SHA-256: `1e5f4110c0cc72e4f88abe3e50cb0bd36fcb9ccad536ff1999119ddcdaf50cc2`)

The target is a 2023 paper on assessment practices in Course-Based Research Experiences (CREs) in the Science Education Alliance program. The quantitative part of the study is a survey. A request went to 330 instructors, 105 responded, and 72 gave full answers. Tables 1 to 3 print the demographics, the assessment-knowledge means, and the confidence means. Table 4 lists assessment aims and practices with mention counts. The audit covers only the printed tables and the sentences that state how the survey was scored. No supplementary data were listed in the source record, and no registry or code repository is linked.

## Audited Claims & Verbatim Quotes

The methods state the scoring rule. Confidence items were rated on "an agreement scale (1=Strongly Disagree, 5=Strongly Agree)", and the familiarity terms on a 5-point scale. The sample is stated as "105 faculty responded with 72 instructors providing full answers on the survey". Table 2 is titled "Mean and Standard Deviation for Assessment Knowledge Levels (n=72)", and Table 3 is titled "Faculty Assessment Confidence Levels (n=72)". The Results give the grand means as "Grand Mean= 4.26" for the program and instrument block and "Grand Mean = 3.34" for the validation block, and "Grand Mean =4.04" for confidence.

The three checks below use rows printed in those tables. The verbatim source locators were generated with the quote tool. Every value in this report is either printed in the paper or derived by the calculations described in the next section.

## Deterministic Forensic Verification

Three printed means were tested for arithmetic feasibility with the GRIM procedure at n = 72, integer responses, and a 1 to 5 scale. The test asks whether some integer sum k between 72 and 360 divided by 72, rounded to two decimals, returns the printed mean. The results are:

- Table 3, OVERALL row, printed 4.04: k = 291 gives 4.0417, which rounds to 4.04. Clean.
- Table 3, first confidence item, printed 4.47: k = 322 gives 4.4722, which rounds to 4.47. Clean.
- Table 2, Student Learning Outcomes, printed 4.89: k = 352 gives 4.8889, which rounds to 4.89. Clean.

These three rows are the verified clean checks. They are derived values, computed from the printed means and the printed n = 72.

Two grand means were recomputed as unweighted averages of the printed item means. The 14 program and instrument means average to 4.2614, which rounds to the printed 4.26. The 8 validation means average to 3.3375, which rounds to the printed 3.34. These are derived values. They agree with the printed figures.

The confidence block was recomputed both ways. The 12 printed rows average to 4.0608, which does not round to the printed 4.04. The 11 rows that leave out the row labelled "Overall, I am confident in my ability to assess my students appropriately" average to 4.0427, which rounds to 4.04. The paper does not state which rows enter the OVERALL row. This is recorded under discrepancies below and is not counted.

For Table 1, each block was summed and each count was divided by 105. The five blocks (gender, ethnicity, rank, years teaching in the SEA program, and years teaching postsecondary science) each sum to 105, which matches the printed "No Response" rows and the 105 respondents. For example, 52 of 105 is 49.5 percent and 61 of 105 is 58.1 percent. Each printed percentage matched its count after rounding to one decimal. The 1 percent entry for "Unlisted" is 0.95 percent before rounding and is printed at integer precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The GRIM check is sensitive to the denominator. Four printed means do not match n = 72 under the rounding used here. Each of them does match a smaller denominator. Assessment Task (4.27) matches n = 70 and n = 71. Assessment Validity (3.66) matches n = 70 and n = 71. Item Difficulty (3.91) matches n = 70. The confidence row for reporting outcomes to administrators (3.87) matches n = 70 and n = 71. A smaller n is consistent with item-level missing responses, which the paper does not report. The text says 72 instructors gave full answers, but it does not say whether every item had 72 responses. Because a plausible denominator the paper does not rule out removes each mismatch, these four values are not counted as findings.

The rounding bounds for the three clean checks are narrow. A printed mean of 4.04 covers true means from 4.035 up to but not including 4.045. With n = 72 that corresponds to sums from 290.52 to 291.24, so only k = 291 fits. The same reasoning gives k = 322 for 4.47 (true means 4.465 to 4.475, sums 321.48 to 322.20) and k = 352 for 4.89 (true means 4.885 to 4.895, sums 351.72 to 352.44).

## Falsification Checks & Alternative Explanations

The main alternative explanation for a GRIM failure is item-level missingness or a different n for a single item. The paper's table captions state n = 72 for the whole block, so per-item n is an unverified assumption. For that reason, the four failing values are reported only as discrepancies.

A second alternative is that the OVERALL row in Table 3 was computed from a different set of rows. The 11-row average reproduces the printed 4.04, and the 12-row average does not. The paper does not describe which rows enter the overall mean. This is not counted, because an undisclosed exclusion of this kind is a plausible reading that the paper does not rule out.

A third point concerns counts. The methods text says the survey covers 24 established terms. Table 2 prints 14 program and instrument terms and 8 validation terms, which is 22 rows. This is a text and table mismatch in the number of items. It is noted here and not counted, because it concerns item labelling rather than a computed statistic.

Table 4 prints percentages of faculty during the community checking stage, for example 85.95 percent, 80.99 percent, 63.64 percent, and 76.85 percent. No denominator for that stage is printed. No integer count out of 72 or 105 reproduces 85.95 percent to two decimals. The community-checking respondent count is not stated, so these percentages could not be tested and are not counted.

The Results text gives standard deviations for the grand means (0.55, 0.35, and 0.65). The item-level standard deviations and per-item n are not printed, so the composite standard deviations could not be recomputed. They are not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on a scope of three checks. Each check tests whether one printed mean can arise from integer responses to n = 72 on a 1 to 5 scale. The tests show that the three values are arithmetically possible. They do not show that the underlying data are correct, that the survey was administered as described, or that the conclusions follow from the data.

The audit did not recompute the Table 4 frequencies, because the mention counts are reported without a denominator or method for the community-checking stage. The audit did not test the qualitative content analysis, the model diagrams, or the figures, which were outside the deterministic scope. No figure images were read for numbers in this report. All numbers in this report are either printed in the paper or derived from printed values by the calculations described above.

Four GRIM mismatches, one overall-mean exclusion, one term-count mismatch, and the Table 4 percentages are recorded here as discrepancies. None of them is a confirmed finding. Each would need per-item response counts or the full item list to resolve.
