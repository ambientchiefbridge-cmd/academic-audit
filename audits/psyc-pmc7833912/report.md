# Audit Report: Household transmission of SARS-CoV-2 and risk factors for susceptibility and infectivity in Wuhan: a retrospective observational study.

- Work ID: `psyc-pmc7833912`
- Track: `psych-behavior`
- DOI: `10.1016/s1473-3099(20)30981-6`
- PMCID: `PMC7833912`
- Journal: The Lancet. Infectious diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc7833912` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7833912&retmode=xml` (SHA-256: `180f40d97d5796e42108a04b4f14e129ff7ea9cc2ce9dc32c490ba6b3a674bb7`)

The target is a retrospective observational study of household transmission of SARS-CoV-2 in Wuhan, China, published in 2021. Its Results text reports 27 101 households containing 29 578 primary cases. The primary cases had 57 581 household contacts, made up of 10 367 secondary cases, 29 658 test-negative contacts, and 17 556 untested contacts. The canonical source is the JATS XML full text listed above. The full text contains four tables and one figure. The precheck identified two supplement files. The figure and the supplements were not read, and no value in this report is taken from them. The reference-level citation lookup returned HTTP 429 (Too Many Requests), so the zero retracted-reference count from precheck is not a completed check.

## Audited Claims & Verbatim Quotes

The Methods sentence that defines the study population reads "This retrospective cohort study included the households of all laboratory-confirmed" and continues with clinically confirmed cases and asymptomatic infections. The audited tables are Table 1, the demographic and clinical characteristics for all cases, primary cases, secondary cases, and test-negative or untested contacts, and Table 2, the observed secondary attack rates. Table 1 gives the denominators n = 39 945 for all cases, n = 29 578 for primary cases, n = 10 367 for secondary cases, and n = 47 214 for test-negative or untested contacts. The age row for contacts uses a denominator of 46 102, and the table footnote states that age data were missing for 1 112 contacts, which reconciles to 47 214.

Printed values used in this audit are the Table 1 counts and percentages, the Table 2 counts and secondary attack rates, and the printed denominators. Values derived by the audit are the recomputed percentages, the row sums, and the absolute differences from the printed values. The 95 percent confidence intervals in Table 2 were not recomputed in this pass. No value was read off a figure image.

## Deterministic Forensic Verification

Sixteen `contingency` checks were run, all with the verdict REPRODUCED_CLEAN. Each check entered a group of printed counts as a one-row table. Where the printed counts sum to a printed denominator, that denominator was entered as the row total. Each printed percentage was entered as a count over its denominator at one-decimal precision. The checks are:

- Table 1, all cases (n = 39 945): age (chk-1), sex (chk-2), household size (chk-3), clinical severity (chk-4), case type (chk-5), and epidemic phase (chk-6).
- Table 1, primary cases (n = 29 578): epidemic phase (chk-7) and household size (chk-8).
- Table 1, secondary cases (n = 10 367): sex (chk-9) and epidemic phase (chk-10).
- Table 1, test-negative or untested contacts: age over n = 46 102 (chk-11), sex over n = 47 214 (chk-12), and epidemic phase over n = 47 214 (chk-13).
- Table 2, secondary attack rate by household size (chk-14), by epidemic phase (chk-15), and by sex of contact (chk-16). In these checks the count is the secondary cases and the denominator is the household contacts for that row.

The 16 checks contain 48 printed percentages. All 48 reproduce at one-decimal precision. The largest absolute difference between a derived value and its printed value is 0.046 points, for 637 of 29 578 printed as 2.2. Every count group sums to its printed total. For Table 1 all-cases columns, each row equals the sum of the primary and secondary columns. For example, the age row gives 413 + 495 = 908, 16 892 + 5 750 = 22 642, and 12 273 + 4 122 = 16 395. The same additive relation holds for every all-cases row checked.

One printed value does not reproduce. Table 2 gives the secondary attack rate for male primary cases as 16.5 percent, from 4 188 secondary cases out of 25 464 male household contacts. The derived value is 16.4467 percent, which rounds to 16.4. This value was not entered as a check, and it is reported here as a discrepancy the audit did not count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity to rounding: the kernel flags a printed percentage only when the derived and printed values differ by more than two times the half-unit of the printed precision. At one decimal the half-unit is 0.05 points, so the flag threshold is 0.10 points. The largest difference among the 48 checked values is 0.046 points, which is below that threshold. The unchecked value (16.5 against a derived 16.4467) differs by 0.053 points, which is also below 0.10 points, so under the kernel tolerance it would not be flagged. It lies 0.0033 points outside the rounding interval for 16.5, which runs from 16.45 to 16.55.

Sensitivity to denominator: a printed 16.5 would be reproduced by any denominator from about 25 305 to 25 459 male contacts. The paper prints no denominator in that range, and its printed male contact count is 25 464. The audit records this as a rounding-level discrepancy only.

Sensitivity to exclusions: the Table 2 age-of-contact rows sum to 50 418 contacts and 8 114 secondary cases, against totals of 52 822 contacts and 8 447 secondary cases. The difference is 2 404 contacts and 333 secondary cases. The table footnote states that 1 027 contacts with missing age were excluded from the age-group rates, and that the households containing them were excluded as units. The difference exceeds 1 027 because the excluded households contain other contacts, so the disclosed exclusion accounts for the gap.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the 16.5 value is a different denominator. The denominator range above shows that no printed or disclosed male contact count reproduces it. The second alternative is that the value was computed from a different numerator. The printed male secondary count of 4 188 is the only numerator in that row, so this explanation was not tested further.

The third alternative explanation concerns repeated values. Several printed percentages recur across rows, such as 25.0 and 8.2. These occur in different variables with different counts, and each follows from its own count over its own denominator. No whole row of Table 1 or Table 2 is duplicated, so no cloned-tuple concern was recorded.

The fourth alternative explanation is that the Results text and Table 1 use different contact totals. The Results text gives 29 658 test-negative contacts and 17 556 untested contacts, which sum to 47 214. That matches the Table 1 contact column. The Results text also gives 57 581 household contacts, which equals 10 367 secondary cases plus 47 214 contacts. These count reconciliations were verified but were not entered as checks.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the internal arithmetic of the printed Table 1 counts and percentages, the printed Table 2 secondary attack rates, and the count reconciliations described above. It rests on sixteen substantive count-sum checks. It does not evaluate the transmission model, the odds ratios in Table 2 and Table 3, the reproduction numbers in Table 4, or the appendix estimates. The Table 1 p values, reported as below 0.0001, were not recomputed because the test statistics are not printed. Median and interquartile range values were not checked. The 95 percent confidence intervals were not recomputed. Figure 1 was not read at pixel level, and the two supplement files were not retrieved. Reference-level integrity checks were not completed because the lookup returned HTTP 429. The verdict describes only what was recomputed from the printed material, and it makes no claim about the study's conclusions.
