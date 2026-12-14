# Audit Report: Safety and antiviral effect of a triple combination of HIV-1 broadly neutralizing antibodies: a phase 1/2a trial.

- Work ID: `clin-pmc11645281`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03247-5`
- PMCID: `PMC11645281`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11645281` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11645281&retmode=xml` (SHA-256: `3734b2855919d23e89148e5a5cb2783726bd9f55fbaf1dc66679bda1bc1d6bf8`)
- `ctgov_nct03721510` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03721510` (SHA-256: `4099670ed630a4c7485359cc9855a76f5eb5c8e90b196caa15a5b19416e56a63`)

The target article reports a phase 1/2a open-label study of three HIV-1 broadly neutralizing antibodies, PGT121, PGDM1400 and VRC07-523LS. Part 1 enrolled adults without HIV in two single-dose groups: group 1A (n = 3, dual-antibody dose) and group 1B (n = 3, triple-antibody dose). Part 2 enrolled people living with HIV who were virologically suppressed on antiretroviral therapy (ART). The methods give group 2 as n = 13 (3 female, 10 male). The results analyse 12 group 2 participants, and the Results state the exclusion of the 13th: "Of the 13 volunteers enrolled into group 2, 1 volunteer received only 2 of the 3 bNAbs on day 0 owing to a preparation issue and was therefore excluded from further bNAb administrations and excluded from all analyses." The registration is NCT03721510, and the cached ClinicalTrials.gov record is the second canonical source above.

The cached PMC JATS XML contains one table, which lists assay lower limits of quantitation for three antibodies and contains no statistic. The article has 16 figures. The precheck detected 13 supplementary files, which were not retrieved. The precheck found no printed p-value or confidence interval in the full text. A keyword search of the cached text for p-value and confidence-interval patterns returned no printed test result. The precheck found no retracted references and no linked code repositories. The registration record lists a first-posted date of 2018-10-26 and a study start date of 2018-12-03, so the record was posted before the listed start and the precheck retrospective-registration flag did not apply.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the primary antiviral count for group 2. The text states: "Of 12 participants in group 2, 10 (83%) maintained virologic suppression (<200 copies per ml) for the duration of the bNAb dosing period for at least 28 weeks after ART discontinuation." The verified source locator for this passage is in the proof file as chk-1.

Claim 2 concerns the split among those who maintained suppression during dosing. The text states: "Of the 10 participants who showed virologic suppression for the duration of bNAb therapy, 50% (5 of 10) rebounded when bNAb levels declined after week 28." The verified source locator is in the proof file as chk-2.

Claim 3 concerns the long-term subgroup. The text states: "Thus, 5 of 12 (42%) participants in group 2 showed long-term virologic control for the duration of follow-up, which was more than 24 weeks after the final bNAb infusion." This claim was derived from counts and was not a kernel check.

The methods statement for group 2 reads: "(group 2; n = 13, 3 f and 10 m)". This statement is the methods-side denominator and is used as the methods quote for both checks.

## Deterministic Forensic Verification

Two checks were run with the `supplement_conservation` kernel in `denominator_conservation` mode. Each claimed verdict is REPRODUCED_CLEAN.

- chk-1: the main-text denominator is 12 and the three mutually exclusive subgroup counts are 2, 5 and 5. The subgroups are the two early viral-rebound participants, the five participants who rebounded between weeks 28 and 44, and the five participants without rebound. Their sum is 12, with no declared exclusions. The kernel confirms conservation.
- chk-2: the main-text denominator is 10 and the two subgroup counts are 5 and 5, which are the rebound and no-rebound participants among those who maintained suppression during dosing. Their sum is 10. The kernel confirms conservation.

Values are labelled as follows. The counts 12, 10, 5, 2, 83%, 50% and 42% are printed in the text. The subgroup sums, the derived percentages and the rounding checks are derived by me. No value was read from a figure image.

Derived percentages reproduce as follows. 10 / 12 = 83.33, which lies inside the rounding interval for the printed 83, namely [82.5, 83.5). 5 / 12 = 41.67, which lies inside the interval for the printed 42, namely [41.5, 42.5). 5 / 10 = 50.00, which equals the printed 50 exactly. The sex counts also reconcile: 2 + 1 = 3 for group 1A, 2 + 1 = 3 for group 1B, and 3 + 10 = 13 for group 2 as stated in the methods.

The following values could not be recomputed from the published text because the underlying data are not printed: the median elimination half-lives, the serum concentrations at rebound, the intact-provirus reservoir measurements, the ELISpot responses and the values read from figures. No value in this report depends on a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed percentages depend on the denominator 12 for group 2. With 12 participants, 10 / 12 gives 83.3 and 5 / 12 gives 41.7, which match the printed 83 and 42. A one-count change in the denominator-12 group moves the 83 percent by about 8.3 points (100 / 12), which is far larger than the 0.1-point flag threshold that the kernel uses for one-decimal percentages. So any single-count change in that group would be visible in the printed percentages.

The printed percentages do not reproduce with the methods denominator of 13. If the 13th enrolled participant were in the efficacy denominator and had no suppression, 10 / 13 = 76.9 and 5 / 13 = 38.5, neither of which matches the printed 83 or 42. This sensitivity shows that the printed efficacy figures use the 12-participant denominator stated in the results, not the 13 in the methods. The Results state why the efficacy analysis uses 12: one enrolled volunteer received only two of the three antibodies on day 0 and was excluded from all analyses. 13 minus this 1 disclosed exclusion gives the 12 analysed participants.

The diagram shows the flow from the printed subgroup counts to the sum check and to the derived percentages.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the efficacy denominator is 13 and the printed percentages are computed on a different basis. The 13 would give 76.9 and 38.5 as shown above, so this alternative does not reproduce the printed figures. The printed figures are consistent with 12 and not with 13.

The second alternative is that the subgroups overlap. The text describes the two early-rebound participants, the five late-rebound participants and the five no-rebound participants as separate groups, and the sums show no overlap. The cached text contains no repeated numeric tuples in any table, and the precheck reported no cloned tuples.

The third alternative is that the percentages use a different threshold for suppression. The text states the threshold of fewer than 200 copies per ml, and no alternative threshold is printed, so no alternative count can be tested.

A fourth observation concerns one identifier in the list of no-rebound participants. One listed identifier does not follow the prefix pattern of the others. The subgroup count of five is unaffected by this observation, and the identifier was not used in any check.

## Limitations & Scope of Verdict

The verdict covers two subgroup reconciliations and the three printed group 2 percentages that derive from them. Two substantive checks were run, which meets the minimum for a REPRODUCED_CLEAN verdict. The verdict says nothing about the safety tables, the pharmacokinetic fits, the reservoir data, the ELISpot data or the figure values, none of which contain a recomputable table in the cached text.

The verdict uses the results denominator of 12. The methods give 13 enrolled in group 2, and the Results state that 1 of the 13 was excluded from all analyses after a partial first infusion, so 13 - 1 = 12 reconciles with a disclosed exclusion.

The 13 supplementary files were not retrieved, so any denominator or subgroup information held only in them was not checked. No p-value or confidence interval is printed in the text, so no test statistic was recomputed.

Discrepancies seen but not counted: the identifier-pattern observation, described above. It was not counted as a finding and does not change a printed percentage. The enrolment of 13 against the 12 analysed is explained by the exclusion disclosed in the Results and is not a discrepancy.
