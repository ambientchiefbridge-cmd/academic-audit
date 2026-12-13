# Audit Report: Student Perceptions of Obstacles in Science Careers are Not Altered by Scientist Stories of Challenges.

- Work ID: `educ-pmc13532989`
- Track: `education-policy`
- DOI: `10.1187/cbe.26-03-0055`
- PMCID: `PMC13532989`
- Journal: CBE—Life Sciences Education

## Target Work & Canonical Source Anchors

- `pmc_pmc13532989` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13532989&retmode=xml` (SHA-256: `25e6cbe80160a2a049cac6c3a0f0c59b06f313ed7c7d590318792b42d6155682`)

The target article is a multi-institution study of undergraduate students at 29 US institutions. Students in courses taught by 34 biology instructors completed an end-of-term survey after using DataVersify activities. Students were assigned to a control treatment (345 students), a visual treatment (472 students), or a humanizing treatment (248 students), with four students lacking assignment information, for a total of 1069 students (printed in the Methods paragraph that describes the final academic term of data collection).

Two open-ended prompts were coded by inductive codebook into 19 codes grouped into six categories. The article reports percentages for the yes/no prompt, for the obstacle prompt, and for the reason prompt, together with mixed-effects logistic regression odds ratios. The audit used the JATS XML cached from PMC. The article contains one table (Table 1), which lists model formulas rather than numeric results. The article has eight figures; no value was read from a figure image in this audit.

## Audited Claims & Verbatim Quotes

Four printed percentages from the qualitative results were audited. Each pairs a printed count and a printed denominator with a printed percentage. The verbatim sources are:

- Yes/no prompt: "the majority of students (87.86%; Figure 4a ) responded “yes,” indicating that they thought they would face obstacles as a". The denominator 1013 is printed in the preceding sentence: "1013 students in our study answered the question".
- Societal discrimination as an obstacle: "We further found that 16.86% of student responses mentioned that they would face societal discrimination as a scientist". The count 131 and the denominator 777 are printed in the surrounding text ("Out of these 131 responses"; "Of the 777 students who answered this prompt").
- Pushback as an obstacle: "We also found that 11.84% of student responses mentioned fear of facing pushback". The count 92 is printed as "we independently coded 92 student responses".
- Pushback as a reason: "Student responses also highlighted societal discrimination (17.01%) and pushback (8.51%". The count 66 is printed as "and 66 student responses from the prompt", and the denominator 776 as "N = 776 responses".

The Methods define each frequency as "number of responses mentioning that category/total number of student responses". That definition was used as the denominator rule for the four checks.

The regression results were not audited as numeric checks. The text prints odds ratios and p-values (for example, "1.96 times higher odds", P = 0.002; "odds = 0.74, P = 0.0052"), but it prints no confidence intervals or standard errors, and the confidence intervals appear only in Figures 7 and 8. The model data are not in the article text.

## Deterministic Forensic Verification

The `contingency` check type was run four times with `reported_percentages`. Each entry gives the printed count, the printed denominator, the printed percentage, and the printed decimal places. The 2-cell table was formed from the count and the denominator minus the count.

- chk-1: 890 of 1013 gives 87.8578 percent (derived). The printed value is 87.86.
- chk-2: 131 of 777 gives 16.8597 percent (derived). The printed value is 16.86.
- chk-3: 92 of 777 gives 11.8404 percent (derived). The printed value is 11.84.
- chk-4: 66 of 776 gives 8.5052 percent (derived). The printed value is 8.51.

The printed counts for chk-1 are 890 and the denominator 1013. The 123 in the table is derived. The rounding bound for a two-decimal percentage is plus or minus 0.005 percentage points. Each bound contains the derived value, and each neighbouring count (one lower and one higher) falls outside the bound. Those neighbouring values are listed in the counterfactual summary of each check.

Two further values were checked without a check entry, because the count is not printed. The percentage of obstacle responses coded as process of science (58.43 percent of 777) corresponds to 454 responses, and the percentage of reason responses coded as process of science (42.14 percent of 776) corresponds to 327 responses. Both are derived as the unique integers whose percentage rounds to the printed value. The sub-percentage of the process-of-science reasons that cites the challenging nature of science (50.77 percent) was also examined. With the derived denominator 327, no integer count rounds to 50.77 at two decimals. The nearest count, 166, gives 50.76 (derived). The denominator 327 is inferred from the printed 42.14 percent, not printed in the article, so this value was not counted as a finding.

Every check uses printed numbers only. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the audited counts feed the printed percentages. Each percentage is a count divided by a denominator, then rounded. The counterfactual test asks which integer count would have produced the printed value. For chk-1, the count 890 is the only integer in the rounding bound for 87.86 percent of 1013 respondents. For chk-2, chk-3 and chk-4 the same test returns the printed counts 131, 92 and 66, each with an unambiguous denominator.

The sensitivity bound for each check is the rounding interval of the printed percentage. Adding or subtracting one respondent moves the percentage by 1/1013 (about 0.099 percentage points) for the yes/no denominator and by 1/776 (about 0.129 percentage points) for the reason denominator (derived). Under that move, every neighbouring count would print a different value at two decimals, so the printed percentages constrain the counts exactly.

The mechanism that matters for the article's claims is the denominator, not the percentage. Each frequency uses the total number of student responses to the prompt as its denominator. The qualitative results therefore depend on the response totals 1013, 777 and 776, which the article prints. The audit did not test the response totals against the enrollment numbers.

## Falsification Checks & Alternative Explanations

For each check, the methods quote is the Methods definition of the frequency, or the Methods statement of the yes/no prompt. These quotes were used to rule out other denominators. An alternative explanation for a mismatch would be a different denominator, such as the count of all 1069 enrolled students, or a count of coded blocks. Under the printed denominators, the four checks reproduce, so no alternative denominator is needed to explain the printed values.

A second alternative is that the printed percentages were computed from a different set of responses, such as the 971 students in the regression models. The 971 figure is not the denominator of any printed percentage, so this explanation was not tested further.

The 50.77 percent value does not reproduce with the inferred denominator 327. Two benign explanations are possible: the denominator for that sub-percentage could differ from the count of process-of-science reasons, or the value could be a rounding or transcription difference. Neither can be tested from the article text, so the value is reported as a discrepancy and not as a finding.

Other printed numbers are not in conflict with each other. The treatment counts sum to the printed total of 1069 (345 + 472 + 248 + 4). The Bonferroni threshold of 0.00625 equals 0.05 divided by 8, which matches the eight models the article reports running (one yes/no model, three obstacle models and four reason models). The planned count of 13 models equals one model plus six categories for each of two prompts.

Minor counts are not fully explained in the text. The regression models use n = 971 and n = 752, while the Sankey text refers to 753 students, and the yes/no prompt had 1013 answers. The article does not state the reason for these differences. These are reported as unexplained counts and not as errors.

## Limitations & Scope of Verdict

The verdict covers four percentages from the qualitative results and their printed counts and denominators. It does not cover the regression odds ratios, the p-values, the random-effects structure, or the model selection procedure. Those values depend on model data that the article does not print, and the confidence intervals appear only in figures. The supplementary tables (including the model comparison and Table S5) were not retrieved, so they were not audited.

The percentages are reproduced at the printed precision. The audit cannot determine whether the codebook assignments were applied correctly, because the coded responses are not in the article. The average initial inter-coder agreement of 62 percent is printed, but its effect on the counts cannot be tested.

The verdict is limited to arithmetic consistency between printed counts and printed percentages. It does not assess the qualitative interpretation, the attribution-theory framing, or the causal reading of the treatment comparison.
