# Audit Report: Generative AI-Powered Mental Wellness Chatbot for College Student Mental Wellness: Open Trial.

- Work ID: `psyc-pmc12303582`
- Track: `psych-behavior`
- DOI: `10.2196/71923`
- PMCID: `PMC12303582`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

- `pmc_pmc12303582` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12303582&retmode=xml` (SHA-256: `b44c5ed96006292f458ce999616523c7989cf7843933843a6527b5c54ba5c1a8`)

The target is a single-group open trial of Wayhaven, a generative-AI mental wellness chatbot, used for one week by 50 college students with elevated depression or anxiety symptoms. The article reports feasibility and satisfaction, plus within-person change in depression, anxiety, hopelessness, agency, self-efficacy and well-being across three time points (preintervention, after one session, and one week). The article was received 2025-01-30, accepted 2025-05-26 and published 2025-07-28 according to the JATS metadata. The audited tables are Table 1 (demographics, n = 50), Table 2 (means and SDs), Table 3 (mixed-model parameters for change over time) and Table 4 (satisfaction items). The article carries one figure and one supplement reference (Multimedia Appendix 1, which holds the full mixed-model output). The supplement was not retrieved, so its contents are outside this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 3 time coefficients with their standard errors, t ratios and 95% intervals, and the well-being paired test printed in the Results section. The Results section states: "Students' well-being scores significantly increased from preintervention (mean 18.98, SD 4.35) to follow-up (mean 21.66, SD 0.79; t 40 =2.90; P =.006, d =0.45)." The Table 3 rows used are the time effects for anxiety, depression, hopelessness, agency and self-efficacy, quoted through the verified locators stored in `proof.json`. The methods state that "The linear mixed-effects models procedure of SPSS 28 was used for these analyses." The well-being test is described as "2-tailed paired samples t tests were used to examine within-participant change."

## Deterministic Forensic Verification

Six substantive checks were run and sealed: five Table 3 regression rows (each with beta, SE, t ratio and CI printed) and one paired t test (t(40) = 2.90 with printed p = .006). Each check uses only printed values. The Table 1 count blocks (eleven blocks, all summing to 50) and the Table 4 item rows were recomputed by hand; they reproduce, but they were not sealed as kernel checks, so they are not counted. The Table 2 rows were not counted because they are means and SDs without a test statistic that binds them to a recomputable value.

For each Table 3 row the printed t was compared with beta divided by SE, with the rounding bounds of the printed beta and SE. Anxiety gives -4.574 (bounds -4.634 to -4.516; printed -4.60). Depression gives -3.767 (bounds -3.824 to -3.713; printed -3.74). Hopelessness gives -4.000 (bounds -4.161 to -3.848; printed -4.09). Agency gives 2.133 (bounds 2.082 to 2.186; printed 2.17). Self-efficacy gives 2.348 (bounds 2.277 to 2.422; printed 2.35). All five printed t values fall inside their bounds. The printed CI midpoints equal the printed betas to within 0.005. The well-being check gives a two-sided p of 0.0060 at df = 40, matching the printed P = .006. The verdict is REPRODUCED_CLEAN for the sealed checks.

Discrepancies that were seen but not counted are listed here so that a reviewer can see them. First, the Table 2 well-being pre-intervention mean is printed as 10.50 (SD 4.52). The baseline paragraph gives 19.50 (SD 4.52), and the well-being paragraph gives 18.98 (SD 4.35). The table cell conflicts with two text values, and it is recorded here as a discrepancy outside the sealed checks. Second, the Table 2 follow-up SD for well-being is printed as 5.05, while the well-being paragraph gives 0.79 for the same follow-up mean of 21.66. Third, the abstract and the Results paragraph print P = .32 for the agency time effect (beta .64) and describe the increase as significant. Table 3 prints t = 2.17 with the marker for P < .05, and a two-sided p for t = 2.17 is 0.036 at df = 40 (0.038 at df = 30, 0.032 at df = 100). A p of 0.32 at df = 40 would need |t| of about 1.01. Because the table cells and the t statistic contradict the single printed p value, it is recorded here as a text discrepancy outside the sealed checks. It is the discrepancy most relevant to the stated conclusion, and a reviewer should resolve it against the source article. Fourth, the self-efficacy beta is printed as .53 in the abstract and Results and as .54 in Table 3; this 0.01 difference is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed table values through the kernel checks to the verdict. Rounding sensitivity is derived from the printed decimals. For the agency row, a printed beta of 0.64 and SE of 0.30 bound the t ratio to 2.082 through 2.186, so the printed 2.17 is reproduced without adjustment. For the anxiety row, the same method bounds the ratio to -4.634 through -4.516, and the printed -4.60 lies inside. No printed value needed to change to reproduce the table. The only quantity that would change a conclusion is the agency p value; a p of 0.32 cannot be reproduced from the printed t and any df between 30 and 100, since those give 0.032 to 0.038. The printed t, not the text p, is the value consistent with the table.

Degrees of freedom are not printed for Table 3. Using a t(40) multiplier, the anxiety half-width would be 0.95 against the printed 0.93, and the depression half-width would be 0.869 against 0.855. These are within 0.02 and are described here rather than treated as defects, since the mixed-model df method is not stated in the article.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the agency p mismatch is a different denominator, df or correction. Each was tested: changing df from 30 to 100 moves the two-sided p only between 0.032 and 0.038, so no plausible df reproduces 0.32. A Bonferroni correction across the five outcome models would multiply 0.036 by at most 5, giving at most 0.18, which is still below 0.32 and would not make the printed p consistent with the printed t. The methods do not describe a correction across models. The mismatch is therefore not explained by df or correction, and it is listed as a text discrepancy.

The well-being mismatch is an alternative-explanation case as well. The Table 2 pre mean of 10.50 cannot be reconciled with the t of 2.90 and d of 0.45 printed in the Results, because the text means differ from the table. The reconciliation available from the text is internal to the Results paragraph (18.98 to 21.66, difference 2.68) and is consistent with t(40) = 2.90 only if the standard deviation of the paired differences is about 5.9. That standard deviation is not printed, so this was not treated as a finding.

For the regression rows, the alternative that a different model produced the printed statistics was considered. The methods state a linear mixed-effects model with random slopes and intercepts. Because each row's beta, SE, t and CI agree with each other within rounding, the printed table is internally consistent under that model. The article reports a sensitivity analysis that added current mental health treatment as a covariate and states that it did not meaningfully change the results; the printed rows are those of the reported model.

## Limitations & Scope of Verdict

The audit covers the printed values in the article's JATS XML, the Table 1 through Table 4 contents, and the Results and methods text. It does not cover the supplement (Multimedia Appendix 1), the raw data, the instruments or the trial registration, none of which were available. The verdict is limited to the six sealed checks. The count blocks in Table 1 and the satisfaction items in Table 4 were checked by hand and are not part of the sealed verdict. The verdict says nothing about whether the chatbot is effective, because the design is single-group without a control condition, and the audit does not assess that design. The text discrepancies listed above are reported as observed and are not interpreted as the authors' intent. The audit does not characterise any author or editor; it describes printed numbers and what they reproduce.
