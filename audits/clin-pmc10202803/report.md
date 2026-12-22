# Audit Report: Dabrafenib plus trametinib in BRAFV600E-mutated rare cancers: the phase 2 ROAR trial.

- Work ID: `clin-pmc10202803`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02321-8`
- PMCID: `PMC10202803`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the phase 2 ROAR basket report in Nature Medicine (2023), a multi-cohort study of dabrafenib plus trametinib in rare BRAFV600E-mutated cancers. The canonical anchors are the JATS full text `pmc_pmc10202803` (SHA-256 `c329eb36e1a0d1649bfecfcf184c6f8d112ee848801e2bafa513fcadf740d27e`) and the ClinicalTrials.gov record `ctgov_nct02034110` (SHA-256 `7f8b01d6ab874f7cf8459635ea5e18784c153e3e5fd245888317315e796dff38`). The Methods name NCT02034110 as the registration.

The source snapshot also holds ten other ClinicalTrials.gov records (NCT01072175, NCT01336634, NCT01584648, NCT01723202, NCT02124772, NCT02465060, NCT02684058, NCT04185831, NCT04341181, NCT04817956). They were retrieved and hashed but not compared, because the paper names only NCT02034110 as its registration.

Values in this section are printed in the paper or the registry record unless labelled derived. The Results report that 206 patients were enrolled between 17 April 2014 and 25 July 2018 across nine cohort labels, with a primary analysis cohort of 108 patients. Table 1 is stated to use the efficacy-evaluable population. The registry record gives an enrollment of 206 (ACTUAL), a phase 2 design, and a study start date of 12 March 2014.

## Audited Claims & Verbatim Quotes

The audited claims are four. First, the Table 1 cohort, sex, age-group and baseline ECOG counts and totals. Second, the Table 1 total mean age against the eight cohort means. Third, the Hairy Cell Leukemia (HCL) investigator-assessed categories in Table 2, which sum to the cohort n only when the footnoted minor responses are included. Fourth, the primary-endpoint statement and the analyzed n against the registry record.

The Results sentence used as the denominator anchor reads "206 patients were enrolled in the study across the ATC ( n = 36)". The Table 1 total header reads "Total ( n = 206)". The Table 2 footnote reads "In the HCL cohort, minor response was reported in four (7%) patients." The primary-endpoint sentence in the abstract reads "The primary endpoint of investigator-assessed overall response rate in these cohorts was 56%, 53%, 0%, 67%, 54%, 33%, 89% and 50%, respectively." The Methods registration sentence reads "The study is registered in ClinicalTrials.gov as NCT02034110". Each quote is stored with its XPath in `proof.json` and was extracted with `desk.py quote`.

The abstract also contains the sentence "hairy cell leukemia ( n = 55) and multiple myeloma ( n = 19)." That multiple myeloma n differs from Table 1, Table 2, and the Results, which give n = 10. It is discussed under the discrepancies below and is not sealed.

## Deterministic Forensic Verification

Rows run: 13 denominator conservation splits, one subgroup weighted-mean check, 12 Table 2 flow rows recomputed by script (investigator and independent columns, HCL included), 10 printed Clopper-Pearson intervals recomputed by script, and one registry comparison. Rows sealed: 6 checks in `proof.json`. The sealed checks are four denominator splits (cohort, sex, age, baseline ECOG), one weighted-mean check (age), and one `registry_diff` (NCT02034110). The 13 denominator runs are the four sealed splits plus nine sibling splits (prior radiotherapy for ATC, BTC, LGG, HGG; stage for ATC, BTC, LGG, HGG, ASI), which were run but not sealed because they re-express the same cohort columns.

Printed values: all counts, totals, percentages, and interval endpoints in the tables and the registry enrollment. Derived values: the cohort-weighted mean age of 57.074 (kernel output), the 81 Table 1 percentages recomputed on cohort denominators (all 81 reproduce at integer precision with half-up rounding), the Clopper-Pearson intervals (all 10 printed intervals reproduce to 0.1 point), and the Table 2 row sums. No value was read off a figure image. The six figures were not used.

The sibling-variable rule was used for Table 1. Sex, age group and ECOG all conserve to 206, and the stage and prior-radiotherapy columns conserve to each cohort n. None of the sibling splits failed. The prior anti-cancer therapy rows are multi-select and are not a partition, so they were not counted. Time since diagnosis is reported as a median with range and cannot be recomputed.

The `registry_diff` check found that the eight registered primary outcomes are investigator-assessed ORR measures, one per cohort (ATC, BTC, GIST, ASI, LGG, HGG, HCL, MM). The paper's primary endpoint sentence names investigator-assessed ORR in these cohorts. The registry enrollment of 206 equals the analyzed n. The HCL flow sums to 55 only when the four minor responses from the footnote are included; it was recomputed by script and not sealed, because the footnote writes that count as the word four and the kernel's numeric input binding cannot cite it.

Discrepancies seen but not counted, reported under the rules of the brief. First, the abstract gives multiple myeloma n = 19. Table 1, Table 2, and the Results give n = 10. The abstract's own figure of 50% for that cohort cannot be produced from n = 19, because 9/19 is 47% and 10/19 is 53% (derived). The abstract cohort n values would sum to 215, not 206 (derived). The text and the other cells contradict the single value, so this is a single-cell typo recorded here only. Second, the GIST cohort (n = 1) has a blank SD in Table 1, so the ANOVA pooled-SD identity was not run. Third, the Table 2 LGG and HCL rows reconcile only with the minor-response footnotes, which are not part of the response-rate denominators.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed cohort counts feed the denominator checks, the weighted-mean check, and the registry comparison. The weighted mean of the eight cohort means is 57.074 (derived; kernel output). The printed total is 57.1. Each cohort mean and the total carry a half-unit of 0.05 at one decimal, so the kernel tolerance is 2 times 0.05, or 0.10 around 57.074. The check would flag a printed total at 57.2 or above, or at 56.9 or below. Printed values of 57.0 and 57.1 pass.

Excluding the GIST cohort (n = 1, mean 77.0) would give a derived mean of 56.98, which rounds to 57.0 and not to the printed 57.1 (derived). The printed value therefore matches the 206-patient weighting and not the 205-patient alternative.

For the HCL flow, removing the four footnoted minor responses gives a total of 51 against a cohort n of 55. Restoring them reproduces 55 exactly. The denominator checks have no tolerance: any cohort sum other than 206 would flag. Near-threshold rows within the audited set are: the HCL male share 47 (85%), derived as 85.45 and printed as 85, which sits 0.05 below the rounding boundary; the HCL female share 8 (15%), derived as 14.55 and printed as 15, which sits 0.045 above the boundary; and the BTC baseline ECOG 0 row 17 (40%), derived as 39.53 and printed as 40, which sits 0.035 above the boundary. All three reproduce. The weighted-mean feasible band of 57.024 to 57.124 overlaps the printed-value interval 57.05 to 57.15, with a margin of 0.024 at the lower bound.

## Falsification Checks & Alternative Explanations

The denominator checks test internal consistency only. A sum that reaches 206 does not establish that each cohort column is correct; the checks would not detect an offsetting pair of errors. The printed percentages in the audited rows reproduce, which is a stronger test than the sums alone.

The registry comparison relies on lexical matching between the paper's primary endpoint and the eight registered ORR measures. The matching is consistent across all eight cohorts, and the enrollment matches. The registry record was not compared against a published timeframe, because the paper does not print one. The precheck flagged three of the other registry records (NCT01072175, NCT01336634, NCT01584648) for registration timing or post-completion updates. Those records are not the registration the paper names, so they were not compared and are not counted here.

The primary analysis cohort is printed as 108 patients, but the sealed checks use the 206-patient population of Table 1 and Table 3. The Table 1 footnote states the efficacy-evaluable population, while the adverse-event tables use all treated patients. The printed total of 206 is the same in both, so no population change is visible in the audited rows.

The HCL and MM rows contain footnoted categories (minor response, VGPR, and CR with and without MRD). The footnotes explain the category totals in both rows, so no finding is recorded for them. The LGG independent-review row uses one minor response and three non-evaluable patients, and the footnote explains the total.

The abstract multiple myeloma n = 19 discrepancy has an alternative explanation: an abstract typo. The tables, the Results, and the 50% figure all point to n = 10, so no alternative explanation with a different denominator reconciles the abstract figure.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the six sealed checks listed in `proof.json`. It does not assess the trial design, the clinical interpretation, the statistical methods of the primary analysis, or the safety conclusions.

The audit used the JATS full text and the ClinicalTrials.gov record for NCT02034110. The supplementary material (12 files listed by the precheck) was not retrieved, so the supplementary tables and any Methods detail held there were not checked. The Extended Data tables 1 to 6, Table 3, and Table 4 were not recomputed. The six figures were not used and no values were read from them.

The ten other registry records in the snapshot were not compared. The Clopper-Pearson intervals were recomputed by script and reproduce, but no check type in the kernel covers proportion intervals, so they are recorded here and not sealed. Sibling variables with no printed total (stage and prior radiotherapy, where the HCL and MM columns are marked as not reported) were checked only by cohort. The HCL flow was not sealed for the reason given above.
