# Audit Report: Efficacy and safety of nilotinib in patients with KIT-mutated metastatic or inoperable melanoma: final results from the global, single-arm, phase II TEAM trial

- Work ID: `clin-pmc5452069`
- Track: `clinical-trials`
- DOI: `10.1093/annonc/mdx079`
- PMCID: `PMC5452069`
- Journal: Annals of Oncology (2017)

## Target Work & Canonical Source Anchors

- `pmc_pmc5452069` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5452069&retmode=xml` (SHA-256: `4a6bf4848abb2479b368ff8b9fc99e71fc948c4b6945ad80c78068a702e52109`)

The article reports the final results of the single-arm phase II TEAM trial (NCT01028222) of nilotinib 400 mg twice daily in patients with KIT-mutated advanced melanoma. The nilotinib-arm analysis set has 42 patients; 55 were enrolled in total, including 13 randomized to dacarbazine before the protocol amendment. The primary endpoint is objective response rate. The cached JATS XML is the audited source, and its supplementary tables and figures were not available.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline counts and percentages in Table 1 (sex, age and race), and the response percentages and 95% confidence intervals in Table 2 for the total group and by KIT exon. Verbatim locators for the five sealed checks are stored in `proof.json`: the Table 1 header with N = 42, the sex, race and age cells, the Table 2 DCR row, and footnote b of Table 2. Every quote was extracted with `routine.py desk quote` against the cached XML. The Table 2 intervals are printed with en dashes in the cached XML, and the quotes keep that character. Footnote b reads: "Percentages for mutation subgroups are reported according to the number of patients in the respective mutation subgroups."

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 5. Three return REPRODUCED_CLEAN:

1. `chk-t1-sex-percent` (`contingency`): 19 male and 23 female of N = 42. The printed 45.2% and 54.8% reproduce at one decimal (19/42 = 45.238 and 23/42 = 54.762, both derived).
2. `chk-t1-age-percent` (`contingency`): 20 under 65 and 22 aged 65 or older. The printed 47.6% and 52.4% reproduce (20/42 = 47.619 and 22/42 = 52.381, both derived).
3. `chk-t1-race-percent` (`contingency`): 26 Caucasian, 10 Asian and 6 other. The printed 61.9%, 23.8% and 14.3% reproduce (derived 61.905, 23.810 and 14.286), and the three counts sum to 42.

Two return REGRESSION_CI_STAT_IMPOSSIBILITY, because the printed estimate lies outside its printed interval:

4. `chk-t2-dcr-exon11` (`regression_consistency`): the exon 11 disease control rate is 61.5, and the printed 95% interval is 23.6 to 54.4. The estimate is 7.1 points above the upper limit.
5. `chk-t2-dcr-exon13` (`regression_consistency`): the exon 13 disease control rate is 30.8, and the printed 95% interval is 2.7 to 22.6. The estimate is 8.2 points above the upper limit.

The sixth row, the total-column disease control rate (47.6, 32.0 to 63.6), contains its estimate. A containment-only pass is not a substantive check, so it was not sealed.

Interval checks run by hand (derived, Clopper-Pearson, two-sided 95%): the total ORR interval 13.9 to 42.0 for 11 of 42 and the total DCR interval 32.0 to 63.6 for 20 of 42 both reproduce. The six subgroup intervals do not match their own subgroup denominators. Each printed subgroup interval equals the exact interval for the count over 42 patients, not over the subgroup denominator. The exon 11 ORR interval 12.1 to 39.5 equals 10 of 42; the exact interval for 10 of 26 is 20.2 to 59.4. The exon 13 ORR interval 0.1 to 12.6 equals 1 of 42; the exact interval for 1 of 13 is 0.2 to 36.0. The exon 11 DCR interval 23.6 to 54.4 equals 16 of 42; the exact interval for 16 of 26 is 40.6 to 79.8. The exon 13 DCR interval 2.7 to 22.6 equals 4 of 42; the exact interval for 4 of 13 is 9.1 to 61.4. The other-mutation intervals 0.0 to 8.4 equal 0 of 42; the exact interval for 0 of 3 is 0.0 to 70.8. Because the point estimates use the subgroup denominators, the 42 denominator is not a benign alternative.

Count checks by hand, not substantive: response counts by exon in Table 2 (PR 10, 1, 0; SD 13, 5, 2; PD 3, 6, 1; unknown 0, 1, 0) match the patient rows in Table 3. Table 3 gives 35 PFS events (42 minus 7 PFS-censored patients) and 26 deaths (24 melanoma, 1 multi-organ dysfunction, 1 cardiopulmonary arrest), matching the text. Exon 11 deaths in Table 3 number 17, matching the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed percentages, moving any count by one changes the percentage by about 2.4 points for the total group (1/42) and by about 3.8 points for the 26-patient exon 11 group (1/26). The printed one-decimal values therefore fix each count uniquely. Printed values are the counts, denominators and percentages and the Table 2 intervals. Derived values are the shares and exact binomial intervals. No figure values were read; Figure 1 was not used.

For the Table 2 subgroup intervals, the counterfactual is the denominator. Replacing 42 with the subgroup n (26, 13 or 3) moves each interval as listed above. The exon 11 DCR interval moves from 23.6 to 54.4 (42 denominator) to 40.6 to 79.8 (26 denominator), so the printed estimate of 61.5 is excluded under the printed interval but included under the subgroup-denominator interval.

## Falsification Checks & Alternative Explanations

The interval method is not stated in the paper. Two alternatives were tested: exact Clopper-Pearson and Wilson score intervals, each computed for the subgroup denominator and for 42. For the exon 11 DCR cell, the Wilson interval for 16 of 26 is 42.5 to 77.6, which contains 61.5. The exact interval for 16 of 42 is the only tested pairing that reproduces the printed bounds. The estimate-outside-interval finding is therefore not explained by a method choice.

Several text statements do not match the tables or definitions. The Results state that 20 patients (47.6%) had stable disease for at least 6 weeks, while the Methods and the footnote to Table 2 define the disease-control category as lasting at least 12 weeks. The Results also state that three exon 11 patients were alive on nilotinib with at least 25.8 months of follow-up. Table 3 censors four exon 11 patients for overall survival at 25.8 months or more (patients 1, 10, 18 and 24), but Table 3 does not record treatment status, so the statement cannot be checked.

The registry record NCT01028222 lists the primary outcome as overall response rate by RECIST, which matches the paper, and an actual enrollment of 55, which matches the 55 enrolled in the paper. The registry_diff kernel was not run; the comparison was made by hand.

## Limitations & Scope of Verdict

The audit used the cached JATS XML at the anchor above. Supplementary Tables S1 to S7 and Figures S1 and S2 were not available, so the DTIC-arm data and the safety tables were not checked. Kaplan-Meier estimates (PFS, OS and DOR) were not recomputed because patient-level data are not printed. The verdict is FINDING_CONFIRMED at tier 2 and covers the two exon-subgroup disease control rows. It does not affect the headline, because the primary endpoint is the overall response rate in all 42 patients, and that estimate and interval reproduce. The remaining subgroup intervals contain their estimates, so they are described above and not sealed. The cached text is the version audited; the paper does not describe a correction.
