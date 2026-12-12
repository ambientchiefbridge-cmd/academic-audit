# Audit Report: Comparing Digital to Conventional Physical Therapy for Chronic Shoulder Pain: Randomized Controlled Trial.

- Work ID: `clin-pmc10474513`
- Track: `clinical-trials`
- DOI: `10.2196/49236`
- PMCID: `PMC10474513`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc10474513` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10474513&retmode=xml` (SHA-256: `5d21ad0b7be33ad159c00ae8d317e67d2cfa02a330598c290c2453fd5578b221`)
- `ctgov_nct04636528` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04636528` (SHA-256: `7515d5d1b087b9f9368e55789c6e5374e77e761fc18b85d68378ee83f6799265`)

The target is a single-center, parallel-group randomized controlled trial of 82 adults with chronic shoulder pain, randomized 1:1 into a digital physical therapy program (DGPT) or conventional in-person physical therapy (CG), with an 8-week intervention. Table 1 prints 41 participants per arm. The primary outcome is the change in the short-form Disabilities of the Arm, Shoulder, and Hand questionnaire (QuickDASH) from baseline to 8 weeks. The trial is registered as NCT04636528. The canonical anchors above are the PMC JATS full text and the ClinicalTrials.gov record cached for this audit. Only printed tables and printed text were used. No figure values were read, and no value in this report was taken from a figure image. Supplementary Table S1 and the quantile mixed-effects estimates were not present in the cached source, and the paper states that raw data are available on request.

## Audited Claims & Verbatim Quotes

Five printed items were audited. The first is the analgesic comparison in the Results text, quoted as: "4.9% (2/41) participants in the DGPT and 17.1% (7/41) in the CG reported taking analgesics". The second and third are the age mean and standard deviation for each arm in Table 1, printed as "Age (years), mean (SD) 49.7 (12.6) 50.8 (12.9) .71". The Table 1 race block, quoted from the start of the race rows as "Race, n (%) .64 Asian or Pacific Islander 14 (34.1) 9 (22)", is the fifth item. The fourth is the session count in Table 3, printed as "Total sessions ITT 41 26.1 (11.6) 41 13.4 (4) <.001". Each quote was extracted with the repository quote tool and anchored to the JATS source. The statistical method for categorical rows is stated in the Methods as "the Fisher exact test for categorical variables", and the intention-to-treat population is stated as "Analyses were conducted considering intention-to-treat (ITT) (ie, all participants starting the study)".

## Deterministic Forensic Verification

Check `chk_analgesic_use_contingency` (contingency) used the 2x2 table of 2 and 7 analgesic users out of 41 per arm, with the printed percentages 4.9 and 17.1 and the printed P of .16. Both percentages reproduce at one decimal. The printed P matches the Yates-corrected chi-square p-value of 0.158 when rounded to two decimals. The exact two-sided Fisher value is 0.155, which rounds to .15, and this is noted in the falsification section.

Check `chk_age_mean_sd_feasibility_digital` (grimmer) tested the printed mean 49.7 and SD 12.6 for n=41, and check `chk_age_mean_sd_feasibility_conventional` tested 50.8 and 12.9 for n=41. Both pairs are arithmetically feasible at one decimal under the verifier.

Check `chk_sessions_mean_feasibility_conventional` (grim) tested the printed ITT mean of 13.4 sessions for n=41, which is feasible.

Check `chk_table1_race_percentages` (contingency) tested the six race rows of Table 1 in both arms. Each column sums to 41 (derived), and all twelve printed percentages reproduce from count over 41 at their printed precision (for example 14 of 41 is 34.15, printed 34.1, and 9 of 41 is 21.95, printed 22). The printed P of .64 for this row was not tested because the test for a six-category row is not named.

All five checks returned a reproduced verdict. The clean verdict rests on the two contingency checks. At a group size of 41 and one decimal, every mean is attainable by some integer sum, so the GRIM and GRIMMER checks have little power to detect an error and are supporting checks only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from printed summaries to the recomputation and the comparison at printed precision. Values in this section are labelled by source. Printed values are the counts, means, standard deviations, percentages, and P values as they appear in the paper. Derived values were computed in this audit from those printed values.

For the analgesic row, 2 of 41 is 4.88% and 7 of 41 is 17.07% (derived). The printed P of .16 corresponds to the Yates-corrected chi-square value of 0.158 (derived), while the uncorrected chi-square gives 0.077 (derived) and the exact Fisher value is 0.155 (derived). The named Fisher value therefore sits at the rounding boundary and rounds to .15, which is a difference in the second decimal place.

For the age comparison in Table 1, a Welch t statistic from the printed means and SDs gives t = -0.39 with df = 79.96 and a two-sided p of 0.697 (derived). Allowing each printed mean and SD to vary by plus or minus 0.05 across the rounding grid gives a range of 0.670 to 0.724 (derived). The printed .71 lies inside that range. The Table 1 footnote names the Mann-Whitney U test or the Fisher exact test for that row, so the t-based value is shown only as a sensitivity bound and is not counted as a recomputed test.

For the session mean in Table 3, a Welch t statistic from the printed ITT means and SDs gives t = 6.63 with df = 49.38 and a two-sided p of 2.4 x 10^-8 (derived). This is consistent with the printed P below .001, but Table 3 names the Mann-Whitney U test for that row, so it is noted rather than counted.

## Falsification Checks & Alternative Explanations

The alternative explanation for the analgesic P value is a different test or a continuity correction. The Yates-corrected chi-square reproduces .16, and the named Fisher exact test does not at two decimals. The Freeman-Halton exact test was not run for the analgesic row because it is a 2x2 table, and the 2x2 Fisher value is the named test.

For the gender row of Table 1, a 3x2 table of 24, 16, and 1 women, men, and non-responders by arm with a printed P of .27 was examined. The chi-square p-value is 0.282 (derived), which the verifier flags because it only implements chi-square and 2x2 Fisher. The exact Freeman-Halton p-value enumerated over 78 tables is 0.268 (derived), which rounds to .27 and agrees with the named Fisher test. This row was not counted as a check because the verifier cannot run the exact r x c test.

The Mann-Whitney rows in Table 3 cannot be recomputed from means and SDs. For the total time row, the Welch t value from the printed means gives a two-sided p of 0.086 (derived), while the printed P is .36. This is a difference between a t-based value and a rank-based test, and it is noted but not counted.

The power statement in Sample Size uses SD 19, a minimal detectable difference of 11.2 points, two-sided alpha 0.05, and power 0.80. These inputs give 45.2 per group before inflation, which rounds up to 46 per group and 92 in total (derived, normal approximation), and 94 total using a t-based iteration (derived). A 10% dropout inflation gives 104 total (derived). The printed target of 82 does not follow from the stated inputs. The SD of 19 was taken from a separate cohort, so this is noted as a discrepancy in the design statement and not counted as a computational defect.

The Results text reports the least-pain median difference as -1.1 with a 95% CI of -1.5 to 0.6 and P below .001. The interval includes zero, and the median-based CI method is not disclosed in a form that can be recomputed from printed values. This is noted and not counted. The cached XML has replacement characters in place of some minus signs in Table 2, so no sign in Table 2 was relied upon.

The registry record lists a study start date of 2021-08-04, while the paper states that treatment and follow-up occurred between March 25, 2021 and December 15, 2022. Both values are printed in their respective sources. No registry_diff check was run because the registry field is outside the scope of the printed-statistic audit.

## Limitations & Scope of Verdict

The verdict covers five printed items and the three flagged-but-uncounted rows described above. It does not cover the quantile mixed-effects model, the multiple imputation, the sensitivity analyses, or the per-protocol analysis, because their outputs were not printed in the cached source and the model was not refit. The GRIM and GRIMMER checks test arithmetic feasibility only; they do not test whether the reported mean or SD is correct. The contingency check reproduces the analgesic P value through the Yates variant, and the named Fisher variant differs at the second decimal. The verdict is therefore limited to printed arithmetic and to the stated tests where they can be recomputed from the printed summaries, and it makes no statement about the underlying patient-level data, which the paper states are available only on request.

One further Table 1 item was seen and not counted. The comorbidity row "None of the above" prints 38 (54.3) and 37 (52.9). Out of 41 these counts give 92.7 and 90.2 percent (derived), while 38 of 70 and 37 of 70 give 54.3 and 52.9 percent (derived). The row therefore appears to use a base of 70 that is not printed, possibly a count of responses rather than participants, and it is reported as unresolved rather than counted.
