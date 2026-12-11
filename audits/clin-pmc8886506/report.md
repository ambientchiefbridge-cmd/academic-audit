# Audit Report: A telehealth lifestyle intervention to reduce excess gestational weight gain in pregnant women with overweight or obesity (GLOW): a randomised, parallel-group, controlled trial.

- Work ID: `clin-pmc8886506`
- Track: `clinical-trials`
- DOI: `10.1016/s2213-8587(20)30107-8`
- PMCID: `PMC8886506`
- Journal: The lancet. Diabetes & endocrinology

## Target Work & Canonical Source Anchors

- `pmc_pmc8886506` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8886506&retmode=xml` (SHA-256: `01f44f949c4d3adf3b653730ffd14d1ac9cd06d58770c7176cce45d47fcf5865`)
- `ctgov_nct02130232` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02130232` (SHA-256: `5fab5c35f3683c2fb24047fb3523669c6966d99422cd372a28839ce8a40831cd`)

The target is a two-arm, parallel-group randomised controlled trial named GLOW. It tested a lifestyle intervention adapted from the Diabetes Prevention Program, delivered primarily by telehealth, against usual antenatal care in women with pre-pregnancy BMI of 25.0 to 40.0 kg/m2. Randomisation took place at five Kaiser Permanente Northern California antenatal clinics. The printed analysed population is 199 women in the intervention arm and 195 in the usual care arm, 394 in total. The printed randomised counts are 200 and 198. The ClinicalTrials.gov record NCT02130232 lists 398 enrolled participants with an actual enrollment type, and it was first posted on 2014-05-05. The journal metadata gives a publication date of 2020-05-20.

Two canonical sources were cached and hashed: the PubMed Central JATS full text and the ClinicalTrials.gov JSON record. All quotations in this report were obtained through the desk quote tool against those two sources. The scanned trial-profile figure and the supplementary appendix were not used for any value in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the printed summary values in the tables of the full text, together with the registered primary outcome. The following printed table rows were used as inputs.

- Table 1 age row, from which the GRIM integer-mean test was applied: "Mean (SD) 32·4 (4·1) 32·6 (4·3) 32·5 (4)".
- Table 2 primary weekly-rate row for all women: "0·26 (0·15, n=199) 0·32 (0·13, n=195)".
- Table 2 relative risk for exceeding the Institute of Medicine weekly rate: "0·70 (0·59 to 0·83)".
- Table 2 total GWG by BMI stratum: "10·21 (5·63, n=194)" with the stratum rows that follow it.
- Table 3 sedentary-behaviour change: "−4·78 (−9·12 to −0·44) 0·031".
- Registry primary outcome: "Rate of gestational weight gain per week".

## Deterministic Forensic Verification

Seven checks were run. Each returned REPRODUCED_CLEAN from the kernel, and each carries a methods statement in its falsification block. The first two are GRIM integer-mean tests on the age row of Table 1 for the intervention arm (n 199, mean 32.4) and the usual care arm (n 195, mean 32.6). Age is recorded in whole years, so the integer-sum test applies. Both means are feasible at one decimal. The third check is a log-scale midpoint test on the relative risk of 0.70 with CI 0.59 to 0.83. The implied log-midpoint is 0.6998 (derived), and the kernel reports an implied Wald p of 4.2e-05 (derived), below the printed bound of 0.0001. The fourth and fifth checks are weighted-mean conservation tests on the BMI subgroups for the weekly rate (n 131 and 68, total 0.26) and for total GWG (n 126 and 68, total 10.21). Both are feasible under rounding, but the margins are narrow, as described in the sensitivity section. The sixth check is a regression interval test on the sedentary-behaviour change (point estimate -4.78, CI -9.12 to -0.44). The residual degrees of freedom are not printed, so 380 was assumed. The seventh check compares the registry primary outcomes and enrollment with the paper. The kernel reports a minimum token overlap of 0.4286 between the published and registered primary outcome descriptions, above its 0.25 divergence threshold. The analysed-to-registered enrollment ratio is 0.9899 (derived). The kernel reports a retrospective-registration interval of 27 days, below its 90-day threshold.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed table values to the kernel outputs. Each check recomputes a quantity from printed numbers only. Where a printed value is rounded, the rounding window was propagated to the derived quantity. For the weekly-rate subgroup check, the weighted mean of the two subgroup means is 0.2527 (derived). Rounding windows on the subgroup means give a range of 0.2477 to 0.2577 (derived), which overlaps the printed-total window only in its lower part. For total GWG, the weighted mean is 10.2017 (derived) with a rounding range of 10.1968 to 10.2068 (derived), overlapping the printed window only between 10.205 and 10.2068. These checks are consistent, but a small shift in the subgroup means would move them outside the printed value.

For the sedentary-behaviour interval, the implied standard error from the CI half-width is 2.214 (derived). The two-sided p value is 0.0309 under a normal approximation and 0.0315 with 380 degrees of freedom (both derived), and both round to the printed 0.031 at three decimals.

The relative risk check was also repeated on an unadjusted basis. The printed counts of 96 of 199 and 134 of 195 give an unadjusted relative risk of 0.702 with CI 0.591 to 0.834 (derived). This cross-check is close to the printed adjusted estimate, but the printed estimate comes from modified Poisson regression with covariate adjustment, so the unadjusted figure is not a reproduction of the paper's method.

## Falsification Checks & Alternative Explanations

The main alternative explanation for differences between raw and printed values is covariate adjustment. The raw change in total calories is 50.2 minus 149.2, which gives -99.0 (derived). The printed adjusted difference is -107.3 with CI -192.2 to -22.5. The raw total GWG difference is -2.15 (derived), while the printed adjusted difference is -2.19. These differences are expected under adjustment and were not counted as discrepancies.

A second observation concerns age. Eligibility states ages of 18 years or older, but the Table 1 age bands start at 20 to 29 years. The band counts sum to 199 and 195, so the table implies no participants aged 18 or 19 in the analysed population. This is internally consistent and was not counted.

A third observation concerns registration timing. The registry gives a start month of 2014-04 and a first-posted date of 2014-05-05. The paper reports eligibility screening from March 24, 2014. That interval to the 2014-04-30 submission date is 37 days (derived), below the 90-day threshold the kernel applies. This was not counted.

## Limitations & Scope of Verdict

The verdict covers only the printed summary values in the full text, the registry record cached on the audit date, and the seven checks listed above. Individual-level trial data were not available, so no check of the adjusted models was possible. The residual degrees of freedom for the sedentary-behaviour regression were not printed, and 380 was an assumed value. The supplementary appendix, which the paper cites for eligibility and measurement detail, was not audited. The trial-profile figure was not read for any value.

Two checks have narrow margins under rounding, and they are reported as consistent rather than as strong. The verdict does not address the validity of the intervention, the choice of outcomes, the handling of pregnancy losses beyond the stated exclusions, or the statistical adequacy of the target sample size. The verdict is limited to whether the printed numbers can be reproduced arithmetically from one another and from the registry record.
