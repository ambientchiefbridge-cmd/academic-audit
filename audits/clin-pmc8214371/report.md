# Audit Report: College Mental Health Before and During the COVID-19 Pandemic: Results From a Nationwide Survey.

- Work ID: `clin-pmc8214371`
- Track: `clinical-trials`
- DOI: `10.1007/s10608-021-10241-5`
- PMCID: `PMC8214371`
- Journal: Cognitive therapy and research

## Target Work & Canonical Source Anchors

- `pmc_pmc8214371` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8214371&retmode=xml` (SHA-256: `94d12fe0e709887eedd0cc8bad7f39b553ad29ac004465a7ffbc659aba4cec68`)
- `ctgov_nct04162847` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04162847` (SHA-256: `12473a4af9641040b786eeda56cd5345e830a16271f3ef7ceb46633cb439b485`)

The target paper reports a cross-sectional comparison of first- and second-year undergraduates at four-year institutions. Students completed a mental health screening survey either from October 7 to December 1, 2019 (pre-pandemic cohort, n = 3643) or from March 2 to May 9, 2020 (pandemic cohort, n = 4970), for a combined sample of 8613. Screening positives were defined with validated self-report instruments for depression, anxiety disorders, posttraumatic stress disorder, eating disorders, insomnia, suicidality, and alcohol use disorder, and with a comorbidity count. The cached JATS full text contains three tables and no figures. Table 1 gives demographics, Table 2 gives prevalence by cohort, and Table 3 gives Wald statistics for demographic interactions. The registry record linked to the screening survey lists a start date of 2019-10-07 and a first-submission date of 2019-10-25, which is 18 days after the listed start date (computed). That interval is context only and was not counted as a check.

## Audited Claims & Verbatim Quotes

The audited claims are the percentages printed in Tables 1 and 2, the demographic chi-square statistics printed in the Table 1 footnote and Results paragraph, the pandemic-versus-pre-pandemic age test, and the printed chi-square statistics and p values for depression, alcohol use disorder, and comorbidity in the Table 2 discussion.

The age comparison is quoted verbatim from the Results: "independent samples t test" and the printed statement "t(8611) = 10.45, p < 0.001". The Table 1 caption begins "Table 1 Participant demographic characteristics". The depression claim reads "there was a significantly greater proportion of participants meeting criteria for MDD in the pandemic period, χ2(1) = 21.67, p < 0.001, OR 1.32". Each claim was located with the verified source locator for its table or sentence.

## Deterministic Forensic Verification

Fifteen checks were sealed, and all fifteen returned REPRODUCED_CLEAN. Eleven are contingency checks on printed counts with printed percentages, six of which also compare a printed p value. Four are nhst checks that recompute a p value from a printed test statistic and its degrees of freedom. The contingency kernel uses Pearson chi-square, so each printed p value was compared against the Pearson variant and the kernel's other p variants. For the six Table 1 comparisons with printed p values, the Pearson p values were 0.00138 (sex, printed 0.001), 1.0e-10 or smaller (gender identity, printed p < 0.001), 0.0501 (ethnicity, printed 0.051), below 1e-27 (sexual orientation, printed p < 0.001), 0.9716 (year in school, printed 0.972), and effectively zero (region, printed p < 0.001).

The printed chi-square statistics in Table 1 are likelihood-ratio statistics, as the table footnote states. I recomputed them from the printed counts outside the kernel. Sex gives 13.2167 (printed 13.22), gender identity gives 45.5598 (printed 45.56), ethnicity gives 3.8193 (printed 3.82), sexual orientation gives 119.3165 (printed 119.32), year in school gives 0.0013 (printed 0.00), and region gives 3127.8385 (printed 3,127.84). The counts are printed values; the recomputed statistics are derived values.

The age comparison was recomputed from the printed means and standard deviations (pre-pandemic 18.85 and 2.08; pandemic 19.50 and 3.30) using the pooled-variance independent-samples formula, giving t = 10.46 with SE = 0.0621 and df = 8611. The printed t is 10.45, and the difference is within the rounding of the printed means. This derived value is not a kernel verdict. The kernel check on the printed t (10.45, df 8611) returned a recomputed two-tailed p of 0.0, which matches the printed p < 0.001.

No figure images were read. No supplementary files were found, and the raw data were not available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The pandemic race column was also recomputed outside the kernel. The printed pandemic counts (3551, 261, 683, 22, 11, 220) sum to 4748 (computed), and each printed percentage (74.79, 5.50, 14.39, 0.46, 0.23, 4.63) reproduces on that denominator at two decimals. The likelihood-ratio chi-square on the two-by-six race table built from the printed counts is 110.0383 (computed) with 5 degrees of freedom, which matches the printed 110.04 (5). The pre-pandemic race row reproduces on its own count sum of 3466 and is sealed as a kernel check. No cell in the race table was found to be inconsistent.

## Falsification Checks & Alternative Explanations

Table 2 chi-square values are described as Wald statistics from logistic regression adjusted for demographics, so they cannot be recomputed from the crude counts. The kernel checked only the p value implied by each printed statistic and its degrees of freedom. The Table 2 percentages were checked from the crude counts, and they reproduce at one decimal using the row-sum denominators.

The Table 1 denominators differ from the cohort sizes because the Results state that missing data were handled with pairwise deletion. The percentages reproduce only with the row-specific totals, so those totals, not the cohort n, were used. The race table follows the same pattern: the pre-pandemic and pandemic race rows reproduce on their own count sums of 3466 and 4748, which are below the cohort sizes.

The simple-contrast odds ratios in the moderator analysis depend on model-estimated probabilities that are printed only to two decimals. They were not recomputed as kernel checks. The printed odds ratios and confidence intervals were not checked for containment alone, because containment-only checks are not counted.

## Limitations & Scope of Verdict

The verdict covers the fifteen sealed checks only: printed counts and percentages in Tables 1 and 2, the Table 1 demographic chi-square statistics as recomputed from the printed counts, the age t-test, and three printed chi-square p values. Table 3 interaction statistics and the adjusted odds ratios were not recomputed because the adjusted models and covariate values are not printed. The pandemic race row and the race likelihood-ratio statistic were recomputed outside the kernel and reproduce, but they are not among the sealed checks. The verdict does not address the validity of the screening instruments, the recruitment method, or the causal interpretation in the Discussion, which the audit does not evaluate. The registry dates are context only.
