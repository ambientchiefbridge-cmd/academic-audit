# Audit Report: Cardiac amyloidosis is prevalent in older patients with aortic stenosis and carries worse prognosis.

- Work ID: `psyc-pmc5719789`
- Track: `psych-behavior`
- DOI: `10.1186/s12968-017-0415-x`
- PMCID: `PMC5719789`
- Journal: Journal of cardiovascular magnetic resonance

## Target Work & Canonical Source Anchors

- `pmc_pmc5719789` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5719789&retmode=xml` (SHA-256 recorded in the source snapshot)

The study is a retrospective single-centre cohort of 113 consecutive patients with moderate or severe aortic stenosis who had a clinical cardiovascular magnetic resonance study between 2012 and 2015. Nine patients had suspected cardiac amyloidosis (CA) on late-gadolinium enhancement imaging and clinical evaluation. The paper compares baseline characteristics (Table 1), describes the nine CA patients (Table 2), tests univariable predictors of all-cause mortality (Table 3) and reports multivariable Cox models (Table 4). Numbers below are printed in the paper, derived by arithmetic from printed numbers (marked as derived), or read from table layout. No figure image was used for any value.

## Audited Claims & Verbatim Quotes

The principal claims were:

1. The adjusted hazard ratio for cardiac amyloidosis and mortality, stated in the abstract as 2.92 (95% CI 1.09-7.86, P = 0.03), with aortic valve replacement, STS-PROM and LVEF as covariates.
2. The Results sentence giving 59 male patients among 113.
3. The Table 1 categorical rows, each with two group counts, two percentages and a printed P value. The Methods state that "the chi-square test for categorical variables" was used.

Verified quotes for each check are stored in `proof.json`.

## Deterministic Forensic Verification

Twelve checks were sealed. Nine record discrepancies: one abstract-to-table `claim_consistency` mismatch, two text-to-table count mismatches, one group mean that does not follow from its printed values, and five Table 1 `contingency` P values that do not reproduce (male sex, hypertension, diabetes, prior revascularization and severe AS). Three Table 1 rows reproduce (NYHA class, any AVR, low-flow low-gradient physiology).

The abstract hazard ratio (2.92; 1.09 to 7.86) differs from Table 4 Model 2 (2.84; 1.07 to 7.56). Model 2 contains the same covariates as the abstract sentence: time-dependent aortic valve replacement, STS-PROM and LVEF. The difference is 0.08 on the hazard ratio and exceeds the 0.01 combined rounding tolerance at two decimals. Model 1 (2.80) and Model 3 (2.95) do not give 2.92 either.

The Results text gives 59 men among 113 patients. Table 1 prints 58 men among the 104 aortic stenosis patients and 8 men among the 9 CA patients. These two groups are disjoint and exhaustive, so the male counts should sum to the cohort total. They sum to 66, which differs from 59 by 7.

The abstract and Results give 96 of 113 patients (85%) with severe AS. Table 1 prints 80 of 104 and 8 of 9, which sum to 88, or 78% (derived). The Methods define severe AS as an indexed valve area of 0.6 cm2/m2 or less, and the Table 1 row label prints the same criterion.

Table 2 lists a CMR ejection fraction for each of the nine CA patients (23, 45, 35, 53, 35, 67, 18, 49 and 51). Their mean is 41.8 (derived), against 43 in Table 1. Rounding of the nine values allows 41.28 to 42.28 (derived), which does not reach 42.5. The same nine patients reproduce the Table 1 means for end-diastolic volume index, mass index and septal thickness.

For the five failing Table 1 rows, the Pearson chi-square test named in the Methods (no continuity correction) was pinned as the test. Each printed P value was also checked against the Yates-corrected test, Fisher's exact test and the likelihood-ratio test. The recomputed values are in each check's `counterfactual_summary` (derived). None of the four variants reproduces the printed value for male sex (printed 0.057; Pearson 0.0531), hypertension (printed 0.866; Pearson 0.7593), diabetes (printed 0.890; Pearson 0.9381), prior revascularization (printed 0.968; Pearson 0.9211) or severe AS (printed 0.43; Pearson 0.4067). Each of the three passing rows reproduces under the uncorrected chi-square test. The counts and percentages in every Table 1 row reproduce at the printed precision.

The atrial fibrillation row (printed P = 0.006) is not sealed. Its uncorrected chi-square P is 0.0017, but its Yates-corrected (0.0063) and Fisher (0.0057) P values round to the printed value. The Methods do not say which variant was used, so the test choice is not fixed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the hazard ratio, the value that would reproduce the abstract (2.92) is not printed in any model. The abstract's covariate list matches Model 2, whose printed value is 2.84. The abstract's P = 0.03 is also not the Model 2 value (0.037 printed, 0.036 implied by the printed interval, derived). Both the abstract and the table therefore report a significant association with mortality. The direction and significance of the association are unchanged.

For the cohort male count, the table-consistent values are 66 (58 + 8, derived) against the text's 59. If the text count were correct, the aortic stenosis group would have 51 men (59 - 8, derived), which would give 49% against the printed 56%. The printed 58 and 56% are mutually consistent, so the error, if any, lies in the text.

For the five Table 1 P values, the benign alternatives checked were a different denominator and a different test. The different-test alternatives are listed above. For the denominator, the aortic stenosis group size was varied from 90 to 119 and the amyloidosis group from 5 to 13, with the uncorrected chi-square test (derived). Each printed P value is reproduced at one size only: 103 for male sex and severe AS, and 101 for hypertension, diabetes and prior revascularization. Those sizes do not reproduce the printed percentages in the same rows. At 101, hypertension gives 75.2% (printed 73.1%), diabetes 35.6% (printed 34.6%) and prior revascularization 32.7% (printed 31.7%). At 103, severe AS gives 77.7% (printed 77%). Male sex at 103 gives 56.3%, which rounds to the printed 56%, so that row is consistent with 103 on both measures. The printed header N = 104 is not explained by any footnote, and the paper states no missing data for these variables. The male row would be explained if one patient were missing, and a similar undisclosed loss of one to three patients could account for the other P values, but the paper reports none and the printed counts and header N are complete. The printed P values therefore do not follow from the printed counts and group sizes under the tests tried.

## Falsification Checks & Alternative Explanations

Alternatives for the abstract hazard ratio: a different model, a different population and a different covariate set. The Table 4 models are the only printed Cox models, and none gives 2.92. The abstract does not name a different model, so the discrepancy is recorded as printed.

Alternatives for the male count: a different cohort or a missing-sex footnote. The Table 1 footnotes print missing data only for native T1 and ECV, not for sex, and both groups are complete at N = 104 and N = 9. No footnote explains a count of 59.

Alternatives for the Table 1 P values: a continuity correction, Fisher's exact test or the likelihood-ratio test. Each was recomputed and none reproduces the printed value. The remaining alternatives, a different denominator and a different test, were checked as described above.

Alternatives for the severe AS count and the mean ejection fraction: no second definition of severe AS, and no missing valve area or ejection fraction, is reported. Rounding cannot close either gap.

Not sealed: Table 2 ECV. Table 1 says 5 of 9 CA patients had ECV available, while Table 2 prints six numeric ECV values. The kernel's tolerance for integer counts is one unit, so it does not flag a one-count difference. This is reported only.

Not sealed: Table 3 P values. The degrees of freedom for a univariable Cox term are not printed, so no sealed kernel check applies. Recomputed by hand from each printed chi-square, all 27 P values agree with the printed values at the printed precision (derived).

Not sealed: Table 4 Model 2 aortic valve replacement. The printed hazard ratio 0.33 with interval 0.16 to 0.65 implies a Wald P of about 0.0019, and 0.0012 to 0.0030 across the rounding of the printed values (derived). The printed P of 0.001 is inside that range.

## Limitations & Scope of Verdict

This audit covers the printed JATS full text for PMC5719789 and its tables. Supplementary material was not retrieved, and the patient-level data were not available. The findings are arithmetic and consistency findings on printed numbers. They do not establish which number is correct, nor the cause of any discrepancy.

The CA sample is nine patients, so the hazard ratio intervals are wide and sensitive to small changes in the printed rounding. The cohort is described as consecutive, but the selection and the indication for each CMR are not fully specified in the text.

The overall verdict is FINDING_CONFIRMED. The discrepancies do not change the direction or significance of the mortality association. The count of twelve sealed checks is taken from the verifier's list.
