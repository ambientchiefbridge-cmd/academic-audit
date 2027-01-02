# Audit Report: Single-level corpectomy constructs: Is posterior augmentation justified?

- Work ID: `nutr-pmc13843628`
- Track: `nutrition-epi`
- DOI: `10.4103/jcvjs.jcvjs_184_26`
- PMCID: `PMC13843628`
- Journal: Journal of craniovertebral junction & spine

## Target Work & Canonical Source Anchors

- `pmc_pmc13843628` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13843628&retmode=xml` (SHA-256: `267348c86960eb3b764230e9b9f68cf000ab633f1c56a55f50abd70706ae9ec7`)

The paper is a retrospective single-centre cohort of adults who underwent single-level anterior cervical corpectomy and fusion between May 2020 and May 2025. Sixty patients met the inclusion criteria: 45 received anterior-only (AO) fixation and 15 received circumferential fixation with posterior instrumentation (Methods, Participants; Results). The comparison is the primary analysis, with a sensitivity analysis that groups circumferential and posterior-only cases together. Categorical outcomes used two-sided Fisher exact tests, continuous outcomes used Welch's t-test or the Mann-Whitney U test, and odds ratios used the Haldane-Anscombe correction (Methods, Statistical analysis). The source record lists no figures, no supplementary files and no registered trial. Precheck found no registry identifier in the cached text.

## Audited Claims & Verbatim Quotes

The audit covered the two printed tables, the sensitivity-analysis sentence, the participant flow and the abstract numbers that restate the tables. Each check quotes the printed cell or sentence that supplies its inputs. The Fisher test is named in the Methods with this sentence: "Between-group comparisons for categorical outcomes were performed using two-sided Fisher exact tests, with Chi-square testing used when cell counts permitted." The participant flow is stated as: "Of 66 patients identified with single-level corpectomies, 6 were excluded (all underwent posterior-only reconstruction), yielding a final analytic cohort of 60 patients." The sensitivity result is printed as "4/21, 19.0% vs. 0/45, 0%; P = 0.008."

The abstract numbers that restate the tables were compared with the same values in the body. Persistent dysphagia (15.6% and 13.3%, P = 1.000), dysarthria (0 vs 2, P = 0.059), the sensitivity analysis (4/21 vs 0/45, P = 0.008) and the sixty-patient cohort (45 AO and 15 circumferential) all agree with the tables. The abstract's operative-time P value is listed as an open item under the verification section below.

## Deterministic Forensic Verification

The contingency kernel ran 22 checks, and all 22 reproduce (claimed verdict REPRODUCED_CLEAN). Across the checks, 43 printed percentages were recomputed as count divided by group size and rounded to the printed decimals, and all reproduce. The 19 two-by-two checks also recompute the two-sided Fisher exact P value from the printed counts and match the printed P at its printed decimals. The non-event cell of each 2x2 table is the group size minus the printed events; these derived cells are bound through the kernel's difference operation, so each one traces to printed numbers. The participant flow (60 analysed plus 6 excluded equals 66 identified) was tested as a flow claim.

The Table 1 checks cover corpectomy level (column totals 45 and 15), surgical indication (column totals 45 and 15), tobacco use, the four adjacent-segment and hardware rows, persistent dysphagia, dysarthria, durotomy and C5 palsy. The Table 2 checks cover the operative injury, construct degradation and all-complication composites against both the circumferential and the posterior comparisons. The sensitivity check covers dysarthria in the any-posterior group.

No discrepancy was sealed. The operative-time comparison is not sealed. The table prints a mean of 371 ± 160 min for circumferential cases and 220 ± 53 min for AO, with P = 0.001. A two-sided Welch t-test on those printed summaries gives t of about -3.59 on about 15 degrees of freedom and P of about 0.003, which is roughly three times the printed value. The rounding range of the printed means and SDs gives P between 0.0025 and 0.0029. A P of 0.001 at that degrees of freedom would need |t| of about 4.07. The nhst kernel needs a reported statistic, and the paper prints none, so the discrepancy stays open. The median operative time (P = 0.016) and the follow-up median (P = 0.50) use Mann-Whitney tests, which cannot be recomputed from medians and IQRs. The Welch P for age (0.704) falls inside the rounding range of the printed summaries (0.697 to 0.727), so it is consistent but not sealed.

The odds ratios and confidence intervals in Table 2 were recomputed by hand with the Haldane-Anscombe correction. Each matches at printed rounding, but no ratio check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed Fisher tests, the alternative tests were examined as a sensitivity check. For dysarthria in the primary comparison (0 of 45 vs 2 of 15), the uncorrected chi-square P is 0.013 and the Yates-corrected P is 0.097, while the two-sided Fisher P is 0.059. The printed value matches Fisher, which is the test the Methods name. For the sensitivity comparison (0 of 45 vs 4 of 21), the uncorrected chi-square P is 0.003 and the Yates-corrected P is 0.014, while Fisher gives 0.008, which matches the printed value. These results show that the printed P values are the Fisher values and not the chi-square values.

For the operative-time P value, no single mechanism explains 0.001. The Welch value from the printed summaries is about 0.003, and a Student t-test on the same summaries gives a far smaller P. Neither matches. A different transformation, a different variance estimate, or a typographical error are all possible, and the printed values cannot distinguish them.

## Falsification Checks & Alternative Explanations

Each printed percentage was checked against the group size printed beside it (45, 15 or 21), and the kernel's percentage checks confirm that every one reproduces on that printed denominator. The column totals of the two partitions (corpectomy level and surgical indication) both equal 45 and 15, so the printed group sizes are the table denominators.

The sensitivity analysis has an internal design question. The Methods describe 6 posterior-only patients as excluded from the 60-patient cohort, while the sensitivity analysis adds them to the posterior group (21 = 15 + 6). The Discussion states that the 6 were excluded from the primary comparison only. The arithmetic reproduces, and the design is stated in the paper, so this is recorded as an open reading question rather than a numeric discrepancy.

For the composites, the printed operative-injury count for AO (12 of 45) and the all-complication count (17 of 45) are not reconstructible from the component events, because the per-participant records are not printed. The composite totals are therefore checked only against their own printed percentages and P values.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the 22 checks listed above. It records that the printed counts, percentages and Fisher P values in the two tables and the sensitivity sentence reproduce from the printed numbers. It does not assess whether the surgical choice is clinically appropriate, whether the cohort is representative, or whether the retrospective design supports the conclusions, which the paper itself describes as hypothesis-generating.

Several items were not sealed. The operative-time P value of 0.001 is not reproduced by a Welch test on the printed summaries and is listed as an open item. Median-based Mann-Whitney P values, the odds ratios and confidence intervals, the age P value, and the sensitivity-analysis statement about other complication rates cannot be checked from the printed values. The source record lists no figures and no supplementary files, so no value read from a figure was tested. No individual-level data were available, and the verdict does not establish whether any printed count is correct in the source records.
