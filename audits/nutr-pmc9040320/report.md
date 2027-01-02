# Audit Report: Global use of SGLT2 inhibitors and GLP-1 receptor agonists in type 2 diabetes. Results from DISCOVER.

- Work ID: `nutr-pmc9040320`
- Track: `nutrition-epi`
- DOI: `10.1186/s12902-022-01026-2`
- PMCID: `PMC9040320`
- Journal: BMC endocrine disorders

## Target Work & Canonical Source Anchors

- `pmc_pmc9040320` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9040320&retmode=xml` (SHA-256: `5d664675a677c0faf0e9efc584980c5471c5ceb91bdd5144786b9c253d782ef4`)

The target is a 2022 report from the DISCOVER cohort: a prospective, observational study of adults with type 2 diabetes enrolled from 37 countries at initiation of second-line glucose-lowering therapy and followed for three years. The analysed cohort has 14,576 patients. The canonical source is the PMC JATS XML record named above. It contains one table (Table 1), two figures and no linked supplement. The figure images were not retrieved, so no value in this audit was read from a figure; the two figure captions were checked against the text. Precheck recorded no registered trial numbers, no retracted references and no prior scrutiny notice. The reference-integrity lookup returned an HTTP 400 error, so the citation checks were not completed.

## Audited Claims & Verbatim Quotes

The cohort sentence in the Results reads: "Among 14,576 patients with diabetes from 37 countries, mean age was 57.5 ± 12.0 years, 6718 (46.1%) were women, mean diabetes duration was 5.7 ± 5.3 years, and mean HbA1c was 67 ± 7 mmol/mol (8.3 ± 1.7%)."

The physician-specialty sentence in the Results reads: "use of SGLT2i and GLP-1 RA in patients treated by primary care physicians ( n = 4105) was 10.4% [SGLT2i 7.7%, GLP-1 RA 3.2%]; endocrinologists ( n = 9234): 16.9%", followed by "cardiologists ( n = 380): 26.1%" and "other specialists ( n = 109): 22.0%". The Abstract repeats the cardiology (26.1%) and primary care (10.4%) rates.

Table 1, row "Specialty of Main Investigator", prints: "Primary care 20.2% 31.4%; Endocrinology 74.0% 65.5%; Cardiology 4.7% 2.4%; Other 1.1% 0.7%", for the treated (n = 2348) and untreated (n = 12,228) columns.

The model sentence in the Results reads: "younger age (OR 0.77 per 10 year increase, 95% CI 0.73-0.81), male sex (OR 1.17, 95% CI 1.05-1.30), and higher body mass index (OR 1.51 per 5 kg/m 2 , 95% CI 1.45-1.58)". The comorbidity sentence reads "CAD (OR 1.29, 95% CI 1.08-1.54)" and "PAD: OR 0.73, 95% CI 0.54-1.00; CKD: OR 0.73, 95% CI 0.58-0.94". Quotations are as returned by the XML verification step; en dashes are shown as hyphens there.

## Deterministic Forensic Verification

Nine kernel checks were sealed and all nine passed: three subgroup weighted-mean checks (age, diabetes duration, HbA1c) and six log-scale midpoint checks (age, male sex, BMI, CAD, PAD and CKD odds ratios).

Specialty counts (examined, not sealed). The four specialty counts printed in the Results sum to 13,828 (4105 + 9234 + 380 + 109), which is 748 fewer than the cohort total of 14,576 printed in the same section. The paper prints no missing-data note for specialty. The Table 1 specialty percentages settle which base was used. Applying the printed use rates to the printed counts gives about 427, 1561, 99 and 24 users, or 2111 in total (derived). Their shares are 20.2%, 73.9%, 4.7% and 1.1%, against the printed 20.2%, 74.0%, 4.7% and 1.1%; the 0.1-point difference for endocrinology is inside the rounding of the printed 16.9%. The remaining 11,717 non-users split 31.4%, 65.5%, 2.4% and 0.7%, which equals the printed untreated column. Table 1 was therefore computed on the same 13,828 patients as the text, and its columns add to 100.0% because patients with no recorded specialty are outside the base.

Subgroup weighted-mean checks (raw, unadjusted means; subgroups are the two treatment arms). Age: arm means 56.1 (n = 2348) and 57.7 (n = 12,228) give a weighted mean of 57.44; with each arm mean at its rounding limits the weighted mean spans 57.39 to 57.49, which overlaps the printed 57.5 band of 57.45 to 57.55. Diabetes duration: 5.6 and 5.8 give 5.77; with each arm mean at its rounding limits the weighted mean spans 5.72 to 5.82, which overlaps the printed 5.7 band of 5.65 to 5.75. HbA1c: 8.3 and 8.3 give 8.30, matching the printed 8.3. All three pass.

Log-scale midpoint checks (ratio_kind OR, decimals 2, interval 95%). The geometric midpoints of the printed intervals are: age 0.769 (printed 0.77), male sex 1.168 (1.17), BMI 1.514 (1.51), CAD 1.290 (1.29), PAD 0.735 (0.73) and CKD 0.738 (0.73). All six pass the kernel's tolerance. The CKD value is the closest to the limit: the printed 0.73 lies 0.008 below the midpoint of 0.738, which the kernel accepts. The Methods do not name the interval method, so a midpoint offset of this size would be consistent with a non-Wald interval; the check was nevertheless run and passed.

Hand-computed rows (not sealed as kernel checks). Enrollment: 1261 SGLT2i-only + 304 GLP-1-only + 14 both = 1579 (10.8% of 14,576; the component percentages 8.7, 2.1 and 0.1 reproduce). The Abstract figures 1275 (SGLT2i total, 8.7%) and 318 (GLP-1 RA total, 2.2%) equal the component sums. Last visit: 1870 + 376 + 102 = 2348 (16.1%), and the component percentages 12.8, 2.6 and 0.7 reproduce. The Table 1 arm sizes 2348 and 12,228 sum to 14,576. Women: the treated share 42.4% and the untreated share 46.8% can sum to the printed 6718. Region: the untreated column sums to 99.9%, inside the rounding tolerance for six categories.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual asks which specialty base reproduces Table 1. If Table 1 had been computed on all 2348 treated patients, 20.2% would mean about 474 treated primary care patients, while the text implies about 427 (10.4% of 4105). If instead Table 1 was computed on the roughly 2111 treated patients whose specialty appears in the text, 427 of 2111 is 20.2%, as printed. The same base reproduces the other three treated rows and all four untreated rows. The second reading is the only one under which the text and the table agree.

For the log-scale checks, the printed ratio must equal the geometric midpoint of its limits within rounding. A printed CKD ratio of 0.70, for example, would fall outside the kernel tolerance for the interval 0.58 to 0.94, while the printed 0.73 does not.

For the weighted means, the printed overall age of 57.5 requires arm means at the upper part of their rounding windows; an overall value of 57.6 could not be reached from 56.1 and 57.7 with these arm sizes.

## Falsification Checks & Alternative Explanations

Specialty counts. A denominator check that assumes the four groups cover all 14,576 patients would fail by 748. That assumption is not stated in the paper, and the paper's own percentages contradict it: the Table 1 rows reproduce in both arms from the 13,828 patients counted in the text. The pattern is what 748 patients with no recorded specialty would produce. The absence of a missing-data note is a reporting gap that readers should know about, because the specialty rates in the Abstract describe 94.9% of the cohort. It is not an arithmetic contradiction between printed numbers.

Interval method. The Methods do not name how the odds ratio intervals were computed. All six are symmetric on the log scale within rounding, so a Wald-type interval is consistent with the print.

Items not sealed, with reasons. (1) Education, treated column: 10.1 + 51.6 + 37.3 = 99.0%. The shortfall of 1.0 point (about 24 of 2348 patients) has no missing row and no printed total, and education is an item a patient can leave unanswered, so it is listed rather than sealed. (2) Comorbidity use rates in the text: CAD 20.0% vs 13.8%, heart failure 22.5% vs 14.1%, CKD 17.1% vs 14.4%. Table 1 prints comorbidities at last follow-up, while the text describes comorbidity as time-dependent (prior to enrollment and during follow-up). Table-derived use rates are CAD 21.9-22.1% (non-users 15.4%), heart failure 24.8-25.4% (non-users 15.6-15.7%) and CKD 18.5-18.9% (non-users 16.0%). The definitions are not shown to match, so the difference is not a sealed finding. The printed rates also imply a pooled use near 14.5%, against 16.1% overall, which again points to patients with unrecorded status whose number is not printed. (3) The HbA1c spread is printed as 67 ± 7 mmol/mol and 8.3 ± 1.7%. The means agree, but a standard deviation of 1.7 percentage points corresponds to about 19 mmol/mol (derived). No kernel check can test a unit conversion, so this is listed here. (4) The standardized difference for current smoking is printed as 21.5; a two-category formula on 18.0% and 12.5% gives about 15.3 (derived). The number of smoking categories used is not stated and no kernel check can test it.

Other observations. The Abstract sentence giving the peripheral artery disease odds ratio repeats "(OR 0.73, 95% CI 0.54-1.00)" twice in one sentence. The PAD interval includes 1.00 while the text describes PAD as associated with lower use; the paper prints no p value for it. If the interval were symmetric on the log scale, the implied two-sided p would be about 0.045, which is close to the Methods' 0.05 threshold. No finding is recorded for this.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on nine sealed checks. It means that the tested means and odds ratios are internally consistent. It does not mean that every printed figure was verified: the specialty base, the education column, the comorbidity rates, the HbA1c standard deviation and the smoking standardized difference are described above as open or untestable.

Scope: the audit used the cached JATS XML text and Table 1. Figure images were not retrieved, so the country-level percentages in Figure 1, the forest-plot values in Figure 2 and any figure-only odds ratios are not audited. The median odds ratio of 3.48 was not recomputed because the random-effect variance is not printed. Individual-level records were not available, and the analysis was not rerun on any dataset.

Not audited: the hierarchical model itself, including the time-dependent comorbidity definitions, the random-effect specification and its software settings; the unadjusted country-level percentages; and the reference list, because the citation lookup returned an HTTP 400 error and was not completed. The verdict covers the printed numbers only.
