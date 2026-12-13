# Audit Report: CMT subtypes and disease burden in patients enrolled in the Inherited Neuropathies Consortium natural history study: a cross-sectional analysis.

- Work ID: `clin-pmc4516002`
- Track: `clinical-trials`
- DOI: `10.1136/jnnp-2014-308826`
- PMCID: `PMC4516002`
- Journal: Journal of neurology, neurosurgery, and psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc4516002` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4516002&retmode=xml` (SHA-256: `79d8bf3452b7330b4a1a46619cad48310adf65ab47a9962fedaf6cf5ae6e3221`)
- `ctgov_nct01193075` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01193075` (SHA-256: `2d910a32281bd92ccc357ecf4d17bee7ca616a12f322c414ad0e4a403abef59b`)

The target is a cross-sectional description of 1652 patients enrolled at 13 sites of the Inherited Neuropathies Consortium (INC) natural history study. The Methods state that data were collected between April 2009 and 2013, and that each patient was scored with the CMT Neuropathy Score (CMTNS) and, when no neurophysiology was available, the CMT Examination Score (CMTES). The paper reports subtype frequencies from genetic testing (Table 1), CMTNS summaries by subtype (Table 2), and CMTNS summaries by site for the four most common subtypes (Table 3). The PMC JATS full text was the source for every printed number used here. The ClinicalTrials.gov record (NCT01193075) was read only for its registration dates, which are discussed under Limitations.

## Audited Claims & Verbatim Quotes

The audit covered four groups of printed numbers. First, the site rows of Table 3 were pooled for the three subtypes whose site counts sum to their Table 2 totals (CMT1B, CMT2A and CMT1X), and the pooled mean and SD were compared with the Table 2 entries. Second, all 25 percentages in Table 1 were recomputed as n/997 (genetic diagnosis column) or n/1652 (total column). Third, the Results prose was checked for percentages that have a printed denominator. The prose sentence "997 patients (60.4% of total patients enrolled) received a genetic diagnosis" matches the derived value 997/1652 = 60.35%, which rounds to 60.4. Fourth, the CMT1A site rows were compared with the CMT1A total in Table 2. That comparison is discussed in the falsification section because it did not reconcile.

Three prose percentages did not reproduce from the printed counts: "Of the total patients with CMT1, 836 (91.2%)", "CMT1A comprised 67.5% of patients with a known genetic diagnosis and 36.9% of total patients", and "only 43% of patients with CMT2 received genetic confirmation". These are recorded as discrepancies below and are not part of the checks. The sentence reporting intersite variability (p<0.0001) names no test, so it was not recomputed.

## Deterministic Forensic Verification

Three checks use the `table_ratio_and_subgroup` kernel in `subgroup_weighted_mean_conservation` mode. Each pools the printed Table 3 site rows (site n, mean and, where printed, SD) and compares the derived weighted mean and pooled SD with the Table 2 total. The totals are printed values. The site rows are printed values. The weighted means, bands and pooled SD ranges are derived by the kernel from those printed values.

chk-cmt1b-site-pooling: site n sum 42 matches the printed total n of 42. The derived weighted mean is 13.714 against the printed 13.7. The derived pooled SD range is 7.646 to 7.765 against the printed 7.7. Verdict: REPRODUCED_CLEAN.

chk-cmt2a-site-pooling: site n sum 42 matches the printed total n of 42. The derived weighted mean is 14.281 against the printed 14.3. No SD comparison was run, because the Milan row has n = 1 and no printed SD. Verdict: REPRODUCED_CLEAN.

chk-cmt1x-site-pooling: site n sum 53 matches the printed total n of 53. The derived weighted mean is 13.011 against the printed 13. The derived pooled SD range is 6.583 to 7.001 against the printed 6.8. Verdict: REPRODUCED_CLEAN. The printed total is an integer, so this check has a wide tolerance and carries less weight than the other two.

Two further sanity checks were run but are not counted as substantive, because the GRIM family of tests is weak by design. Every printed mean in Tables 2 and 3 and in the Results prose that has a printed n (30 values) is consistent with some integer score sum divided by n, assuming CMTNS and CMTES totals are integers. The 25 Table 1 percentages all agree with n/997 or n/1652 at the printed precision. The five printed subtype counts in the common-mutation group sum to 889, which matches the printed total of 889, and 889/997 = 89.2%, as printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in each check is a weighted average. A printed total mean is reproduced when the site-row means, weighted by site n, fall inside the rounding band of the total. For CMT1B the derived band from site-mean rounding of plus or minus 0.05 is 13.664 to 13.764, which overlaps the printed-total window of 13.65 to 13.75. A total printed as 13.6 or 13.8 would not overlap the derived band, so the printed value is the one that the site rows support. For CMT2A the derived band is 14.231 to 14.331, overlapping the printed-total window of 14.25 to 14.35. For CMT1X the derived band is 12.961 to 13.061, which overlaps the integer-rounded window of 12.5 to 13.5, but this window is too wide to discriminate.

The CMT1A case shows the sensitivity more clearly. The Table 3 site rows for CMT1A (n = 38, 20, 135, 33 and 93) sum to 319, while Table 2 prints n = 324. The derived site-weighted mean is 13.604, with a band of 13.554 to 13.654 from site-mean rounding. The printed total of 13.7 has a window of 13.65 to 13.75, so the two windows overlap only in the range 13.650 to 13.654. For the five patients absent from the site rows to lift the pooled mean to a value inside the printed window, their mean would have to be between about 16.6 and 23.0 (derived). The CMTNS version split in the text (n = 54 at 14.7, and n = 271 at 13.5) sums to 325 patients with a derived pooled mean of 13.699, so the printed CMT1A total is itself not fixed by the paper. The CMT1A site comparison is therefore reported as a discrepancy and not as a counted check.

## Falsification Checks & Alternative Explanations

Each counted check passed. The methods quote used for each check is the Methods sentence describing the pooling of the remaining sites. For an adversarial reading, the principal alternative explanation for a passing rounding check is that the printed subgroup and total values were produced from the same rounded inputs, so agreement does not establish that the patient-level data are correct. The checks test internal arithmetic consistency of the printed tables only.

The following discrepancies were observed and not counted as findings:

1. CMT1A site rows sum to 319 against a printed total of 324 (and a CMTNS version split summing to 325). The paper does not disclose missing patients or a site assignment gap, but a plausible reading is that a small number of patients lack a site label. Under the exclusion rule this mismatch is not counted, and the report records it so that a reader can check the supplementary tables, which were not retrieved.
2. "Of the total patients with CMT1, 836 (91.2%)". The printed CMT1 denominator is 910, and 836/910 = 91.87%, which is 0.67 points from the printed 91.2. No plausible denominator in the paper reproduces 91.2 (836/917 would). The text figure contradicts its own printed counts, so it is treated as a single-value typo and not counted.
3. "CMT1A comprised 67.5% of patients with a known genetic diagnosis". Table 1 prints 61.6% for CMT1A among the 997 patients with a genetic diagnosis, which matches 614/997 = 61.59%. The 67.5% figure equals 614/910 (67.47%), which uses the clinical CMT1 count as denominator. Because another plausible denominator reproduces the text value, it is not counted.
4. "36.9% of total patients" for CMT1A. Table 1 prints 37.2% in the total column, and 614/1652 = 37.17%. The text value equals the printed Wayne State prior-series figure in the same table row, which is consistent with a copy error, so it is not counted.
5. "HSN1, which accounted for 2.5% of patients". Table 1 prints 2.4%, and 24/997 = 2.41%. The gap is 0.09 points, inside the 0.2 point tolerance, so it is not counted.
6. "only 43% of patients with CMT2 received genetic confirmation". The CMT2 rows of Table 1 (CMT2A 70, CMT2C 3, CMT2D 2, CMT2E 7, CMT2K 3) sum to 85, and 85/237 = 35.9%. The paper does not define the CMT2 grouping used for the 43% figure, and reaching 43% needs about 102 genetic diagnoses. Because the grouping is undefined, this is recorded as uncertain and not counted.
7. The intersite comparison reports p<0.0001 without naming the test. The derived site SDs and n values could support an ANOVA, but choosing a test would be an assumption, so this claim was not recomputed.
8. Registration timing. The Methods state data were collected from April 2009. The registry record gives a study start of 2010-04-01 and a first submission of 2010-08-09. This is a registration-timing fact and not a numerical check of the kernel type, so it is noted and not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three subgroup pooling checks on printed tables and sanity checks on printed percentages. It does not cover patient-level data, which were not available, and it does not cover the supplementary tables S1 through S5, which the bundle cache did not contain. Discrepancies 1 through 8 are unresolved from the printed material. Discrepancy 1 in particular could be explained by an unreported site assignment, and nothing in the paper confirms or rules that out. The verdict does not state whether any printed value is right or wrong. It states only that three subgroup-level pooled values agree with the printed totals within the rounding of the printed inputs. The GRIM-style and percentage checks support the same narrow conclusion. Figure 1 was not used for any number. All derived values in this report were computed from printed table values with the kernel and with direct arithmetic, and the rounding bands are stated for each derived value.
