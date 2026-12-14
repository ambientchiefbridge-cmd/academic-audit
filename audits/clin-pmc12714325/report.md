# Audit Report: A Randomized Controlled Trial of Intrathecal 1% Chloroprocaine Versus 0.75% Hyperbaric Bupivacaine for Short Obstetric Procedures.

- Work ID: `clin-pmc12714325`
- Track: `clinical-trials`
- DOI: `10.7759/cureus.97173`
- PMCID: `PMC12714325`
- Journal: Cureus

## Target Work & Canonical Source Anchors

- `pmc_pmc12714325` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12714325&retmode=xml` (SHA-256: `f0eeab355a2b319e6bb95b506a770832ee3c8afa9788503956ef16394da02ae3`)
- `ctgov_nct03967288` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03967288` (SHA-256: `56a7e30d9d76a8cb71e073606881a4a7b78a0885498a6baf2923cddb0f6dea06`)

The audited paper reports a single-center, randomized, parallel-group trial (the Maternal CLIMB study) that compared 50 mg of intrathecal 1% chloroprocaine with 10.5 mg of 0.75% hyperbaric bupivacaine in 8.25% dextrose for short obstetric procedures. The Results text reports 186 cases screened, 175 judged eligible, and 27 enrolled. Table 3 and Table 4 give arm sizes of 16 (bupivacaine) and 11 (chloroprocaine). Enrollment ran from October 2019 to June 2021. The text reports a halt from March 16 to July 13, 2020, a second halt after conversions to general anesthesia on November 19, 2020, a restart on December 9, 2020, and a permanent stop on June 4, 2021. The trial is registered as NCT03967288. The cached metadata gives Cureus as the journal and 2025 as the publication year.

The analysis used only the printed tables and text of the JATS full text. No individual-level records and no supplementary files were present in the cache.

## Audited Claims & Verbatim Quotes

The audited claims are the printed summary statistics in Table 5, the printed counts and percentages in Tables 3 and 4, the enrollment total in the Results text, and the stated statistical methods. The following fragments were located with the quote tool and are reproduced in the sealed checks.

- Primary endpoint row, Table 5: "Count of assessments every 5 min from IT injection to knee flexion 24.6 (7.2) 16.9 (4.8) 7.6 (2.9, 12.4) 0.003".
- PACU discharge readiness row, Table 5: "36.8 (15.6, 58.0) 0.001".
- Intraoperative phenylephrine row, Table 5: "-397 (-945, 152) 0.15".
- Bladder catheterization row, Table 5: "11 (69%) 2 (18%)", with the printed relative risk 3.8 and P of 0.02.
- Inadequate anesthesia row, Table 5: "7 (44%) 3 (27%)", P of 0.45. Intraoperative hypotension row: "8 (50%) 8 (73%)", P of 0.43.
- Enrollment, Results text: "27 subjects were enrolled", followed by "there were no withdrawals".
- Most cephalad sensory level, Table 4: "5 (31%) / 8 (50%) / 3 (19%)" for bupivacaine and "5 (45.5%) / 5 (45.5%) / 1 (9%)" for chloroprocaine.
- Methods: continuous endpoints were compared with the unequal variance t-test, and categorical endpoints with Fisher's exact test.

## Deterministic Forensic Verification

Nine checks were sealed. The printed inputs are the means, standard deviations, arm sizes, 95% confidence intervals and P values in Table 5, the arm and level counts in Tables 3 and 4, and the enrollment total in the Results text. The derived values are the standard errors, t statistics, Welch degrees of freedom, two-sided p-values and Fisher exact p-values. All derived values were computed in Python from the printed summaries. The paper does not print degrees of freedom, so the sealed df_resid values are the derived Welch values (24.99 for the primary endpoint, 24.66 for PACU, 20.08 for phenylephrine). No value was read from a figure image, and the Kaplan-Meier log-rank p-values in Figure 2 are not used by any sealed check.

Sealed checks and results:

1. Primary endpoint, regression_consistency. Printed 7.6 (2.9, 12.4), P=0.003. Derived SE 2.31, t 3.33, p 0.0027. Across rounding bounds of the printed means and SDs the p ranges from 0.00224 to 0.00318.
2. PACU discharge readiness, regression_consistency. Printed 36.8 (15.6, 58.0), P=0.001. Derived SE 10.30, t 3.58, p 0.00146. Rounding range for p is 0.00140 to 0.00152.
3. Intraoperative phenylephrine, regression_consistency. Printed -397 (-945, 152), P=0.15. Derived SE 262.96, t -1.51, p 0.1467. Rounding range for p is 0.1454 to 0.1477.
4. Rescue bladder catheterization, contingency. Fisher exact on 11 of 16 versus 2 of 11, derived two-sided p 0.0183 (printed 0.02). Relative risk (11/16)/(2/11) = 3.78 (printed 3.8).
5. Inadequate anesthesia, contingency. Fisher exact on 7 of 16 versus 3 of 11, derived p 0.4475 (printed 0.45). Relative risk 1.60.
6. Intraoperative hypotension, contingency. Fisher exact on 8 of 16 versus 8 of 11, derived p 0.4267 (printed 0.43). Relative risk 0.688 (printed 0.69).
7. Enrollment denominator, supplement_conservation. Arm sizes 16 + 11 = 27, equal to the enrolled count, with zero declared withdrawals.
8. Bupivacaine level counts, supplement_conservation. 5 + 8 + 3 = 16. Printed percentages reproduce: 5/16 = 31.25% (printed 31%), 8/16 = 50%, 3/16 = 18.75% (printed 19%).
9. Chloroprocaine level counts, supplement_conservation. 5 + 5 + 1 = 11. Printed percentages reproduce: 5/11 = 45.45% (printed 45.5%), 1/11 = 9.09% (printed 9%).

Discrepancies seen but not counted:

- Table 4 prints 36.5% for the 4 of 11 chloroprocaine patients in both the cerclage and external cephalic version cells. The exact value is 36.36%, which rounds to 36.4%. The 0.14-point gap is inside the 0.2-point tolerance, so it is not a finding.
- Methods power statement. The paper states a required total of 50 patients for 90% power, with an eight-interval (40-minute) difference, a pooled SD of 40 minutes, and two-sided alpha 0.05. Recomputed with a noncentral t calculation, those inputs give 23 patients per arm (46 total, power 0.913). A normal approximation gives 22 per arm (44 total). The 50-patient figure is not reproduced. No kernel check type covers power calculations, so this is reported here only.
- Text count conflict. The Discussion states "Four out of 11 patients undergoing postpartum tubal ligation received general anesthesia". Table 4 and the Limitations text give three tubal ligation patients in the chloroprocaine arm. This is a text-level count that the other cells do not match, and it is not counted.
- Categorical P values in Table 4 (0.33 for surgical procedure, 0.77 for most cephalad level) name no test in the Methods, so they were not recomputed.
- Risk ratio confidence intervals were stated to come from a bootstrap, and the Kaplan-Meier log-rank p-values are not recoverable from summary statistics. Neither was recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of each sealed check is the same: printed means, SDs and arm sizes produce a standard error, from which the printed P value and 95% interval are compared. For the two sealed timing endpoints (primary endpoint and PACU discharge readiness), the printed interval and P value both reproduce at the printed precision. The rounding sensitivity is small. Across the half-unit rounding bounds of the printed means and SDs, the primary endpoint p ranges from 0.00224 to 0.00318, PACU from 0.00140 to 0.00152, and phenylephrine from 0.1454 to 0.1477. The printed P values fall inside each range.

The Fisher exact results do not depend on rounding of the printed counts, because the counts are integers. The three binary p-values match the printed values at two decimals. The risk ratios match the printed values at one decimal (3.78 to 3.8, 1.60 to 1.6, 0.688 to 0.69).

No printed value in the sealed checks requires a counterfactual correction. The one printed value that does not reproduce, the 50-patient total in the power statement, is described above and is not part of the verdict.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the printed values is the rounding of the printed summaries, which was quantified above. The second is the degrees-of-freedom choice. The paper does not state the df, so the derived Welch values were used. The third is the test family. The Methods name the unequal variance t-test for continuous endpoints and Fisher's exact test for categorical endpoints, and the sealed checks use those named tests. The categorical three-level P values in Table 4 name no test, so no check was sealed for them.

The bootstrap confidence intervals for the risk ratios and the Kaplan-Meier log-rank p-values depend on resampling or on individual-level data. Those values were not recomputed, so they are not evidence for or against the sealed results.

A single-center trial halted early after four spinal failures can produce wide and unstable estimates. The sealed checks test whether the printed arithmetic is internally consistent. They do not test whether the estimates are precise or whether the trial design supports the conclusions drawn in the Discussion.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the nine sealed checks listed above. It means that those printed values reproduce from the printed summaries within the stated rounding bounds. It does not assess randomization, allocation concealment, outcome assessment, the choice of doses, or the clinical interpretation in the Discussion. The study enrolled 27 patients against a stated target of 50 and was stopped early, and the paper states that its estimates are low-powered. The first-ambulation interval (157, 94.7 to 219.3, printed P<0.001) also reproduces from the printed summaries, with a derived two-sided p of 0.00002 and lower and upper limits in the rounding ranges 94.54 to 94.81 and 219.19 to 219.46, but it was not sealed because the regression check requires a numeric printed p value and the printed value is an inequality. The verdict does not extend to the Kaplan-Meier analyses, the bootstrap risk ratio intervals, the categorical P values in Table 4 that name no test, or the Table 4 and power-statement discrepancies listed above, none of which were counted. No supplementary file or individual-level records were available.
