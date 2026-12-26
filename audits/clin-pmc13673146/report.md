# Audit Report: Nirmatrelvir-ritonavir targeting viral persistence in post-COVID-19 condition (long COVID) in the USA (RECOVER-VITAL): a randomised, double-blind, placebo-controlled, phase 2 trial.

- Work ID: `clin-pmc13673146`
- Track: `clinical-trials`
- DOI: `10.1016/s1473-3099(26)00406-8`
- PMCID: `PMC13673146`
- Journal: The Lancet. Infectious diseases

## Target Work & Canonical Source Anchors

The article reports a phase 2, double-blind, placebo-controlled randomised trial of nirmatrelvir-ritonavir for 15 or 25 days, against a placebo-ritonavir control, in adults with persistent symptoms after SARS-CoV-2 infection. Participants were assigned to one of three symptom phenotypes (cognitive, autonomic, exercise) at 69 US sites. The article reports 964 randomised participants, 959 in the modified intention-to-treat population (332 cognitive, 334 autonomic, 332 exercise; some participants were enrolled in more than one phenotype) and 963 in the safety population. The registration is NCT05595369.

Canonical sources used:

- `pmc_pmc13673146` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13673146&retmode=xml` (SHA-256: `5bb133d9f010bfb14c378e40aed9a2c49de4771b8fcfd66754b9a35b2bb45176`)
- `ctgov_nct05595369` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05595369` (SHA-256: `fbe28c8839a0b0f4d56b5dbbbba73c32622c1735b13e824f0b00072b061a2074`)

The supplementary appendix (statistical analysis plan, participant lists, phenotype definitions, adherence and safety detail) was not downloaded. Figure 1 (participant flow) and Figure 2 (subgroup forest plot) are images and were not read; no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The following printed claims were audited against their own tables and counts:

1. Table 1 (demographics by phenotype and arm): age category, race, ethnicity, sex assigned at birth and COVID-19 vaccination. Example row: ethnicity, Hispanic, Latino or Spanish, with cells 10/110 (9%), 16/121 (13%) and 11/101 (11%).
2. Table 2 (unadjusted percentages improving at day 90, primary and secondary, by phenotype and arm). Example row: exercise secondary endpoint, with cells 16/98 (16%), 22/90 (24%) and 34/103 (33%).
3. Table 3 (adverse events by arm), whole-number percentages and counts.
4. Results text: COVID-19 diagnosis certainty (768, 96, 45 and 50 cases, summing to 959), the sex split in the 959 participants, and the diarrhoea and nausea counts by arm.
5. Primary and secondary adjusted differences with 95% confidence intervals and p-values (Table 2 and Results). These are stated in the Results text and in Table 2 and could not be recomputed, because the g-computation model coefficients and standard errors are not printed.

The Results text gives the exercise secondary endpoint for the 25-day regimen with a 95% confidence interval whose upper limit is printed without a minus sign (2·8), and p=0·014. Table 2 prints the same row with the upper limit as -2·8. The two upper limits differ in sign.

## Deterministic Forensic Verification

Ten contingency checks were sealed. Together they recompute 150 printed percentage cells and the count sums in the Table 1 age and race blocks, and in the COVID-19 diagnosis-certainty sentence of the Results. All 150 percentages reproduce at the printed precision, under half-up rounding or half-even rounding (one cell, 14/112 printed as 12%, reproduces only under half-even; the exact value is 12.5%).

Sealed checks:

- chk-1, Table 1 age block (3 rows x 9 columns, 27 cells): counts, percentages against column n, and column sums against the printed n. Column sums equal the printed n in all nine columns.
- chk-2, Table 1 race block (27 cells): counts, percentages and column sums. Column sums equal the printed n in all nine columns.
- chk-3, Table 1 ethnicity block (18 cells): counts and percentages against each cell's printed denominator.
- chk-4, Table 1 sex block (18 cells): counts and percentages against each cell's printed denominator.
- chk-5, Table 1 received any COVID-19 vaccine (9 cells), against the printed n.
- chk-6, Table 2 unadjusted percentages (6 endpoint rows x 3 arms, 18 cells), against the printed denominators in each cell.
- chk-7, Table 3 adverse events (10 rows x 3 arms, 22 percentages): counts for every cell, whole-number percentages against the arm denominators in the table header (323, 320, 320).
- chk-8, Results text COVID-19 diagnosis certainty: 768 + 96 + 45 + 50 = 959, with percentages against 959.
- chk-9, Results text sex split: 643 (67%) and 314 (33%) of 959.
- chk-10, Results text diarrhoea and nausea counts by arm, each against its arm denominator.

Rows run: 150 percentage cells in ten checks, plus the count sums in chk-1, chk-2 and chk-8. Rows sealed: all ten checks. Rows that miss: none among the sealed checks.

Items reviewed and not sealed:

- Table 1 ethnicity block. The two rows sum to 119 against a printed n of 121 (autonomic, 25-day arm), 102 against 103 (autonomic, 15-day arm), 104 against 105 (exercise, 15-day arm) and 113 against 115 (exercise, placebo arm). The paper does not print a missing-data count for ethnicity by arm, so this shortfall is not sealed. Each percentage in the block was tested against its own printed denominator (chk-3).
- Table 1 sex block. The male and female counts sum to 111 (n=112, exercise 25-day arm) and 104 (n=105, exercise 15-day arm). The paper prints an unknown-sex count only for the whole population (two participants), not by arm, so the shortfall is listed and not sealed.
- Table 2 exercise secondary endpoint, 25-day regimen, upper confidence limit. Table 2 prints -2·8; the Results text prints 2·8. Both values use middle-dot decimals, which the kernel cannot bind (middle-dot decimal, cannot be bound). Recalculated by hand: with the Table 2 limit, the midpoint is -13.85 (printed -13.8), the implied standard error is 5.64 and the two-sided p is 0.014, matching the printed p. With the Results text limit, the midpoint is -11.05, the implied standard error is 7.07 and the p is 0.051, which does not match the printed 0.014. The Table 2 value is the one consistent with the printed estimate and p-value. The Results text value is listed as unsealed.
- Table 3 placebo, any adverse event related to treatment: 90 (28·1%). 90/320 = 28.125%, which reproduces as 28.1 at one decimal. The middle-dot decimal cannot be bound (middle-dot decimal, cannot be bound), so the cell was counted but its percentage was not sealed.
- Results text adherence: 307 (95%) of 323, 293 (93%) of 316 and 306 (96%) of 320. Each percentage reproduces with its stated denominator; 293/316 = 92.7%, whereas 293/320 = 91.6%. Table 3 prints n=320 for the 15-day arm, but the text denominator of 316 is not explained in the article. The check was not sealed.
- Results text, secondary endpoints: "There were no differences in secondary endpoints" (Findings). Table 2 prints p=0·01 for the exercise secondary endpoint at 25 days, with a confidence interval that excludes zero, and the article states that no adjustments were made for secondary endpoints. No kernel mode tests a qualitative no-difference statement, so the sentence is listed as inconsistent with the printed table and not sealed.
- Table 2 adjusted differences and p-values. The midpoint of each printed interval equals the printed estimate within rounding for all twelve rows. The standard error implied by each interval (width divided by 3.92) gives a two-sided p that matches the printed p to within 0.01 (for example, cognitive primary 25-day: 0.645 against printed 0.65; cognitive primary 15-day: 0.746 against 0.74; exercise primary 15-day: 0.886 against 0.88). These were checked by hand and not sealed, because the standard errors are not printed and the estimates come from a model whose coefficients are not reported.
- Table 3 risk differences. The twenty risk-difference point estimates were recomputed from the printed arm counts and match the printed values at one decimal (half-up rounding for 6.25 against printed 6.3). The Miettinen-Nurminen intervals were not recomputed. No kernel mode tests risk differences, so these were not sealed.
- Table 1 years of education, time from infection, C-reactive protein, PROMIS and OHQ scores and symptom counts. These report means, standard deviations, medians and interquartile ranges with middle-dot decimals, which the kernel cannot bind. Only their participant counts were examined, and those counts are at most the arm n.
- Results text, multiple-phenotype participants. The phenotype n values sum to 998 against 959 participants. The article states that 31 participants were enrolled in more than one phenotype. The 39 extra enrolments fit this statement (for example, 23 participants in two phenotypes and 8 in three). Not a finding.
- Leads from the lead script (33 count/percentage leads, all in Table 1). Each lead arose from a guessed denominator. Each flagged cell was recomputed against its printed denominator or its header n and reproduces, so none is a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The only discrepancy found in the printed numbers concerns the upper confidence limit of the exercise secondary endpoint at 25 days. The diagram shows the two readings. The Table 2 value (-2.8) gives a midpoint of -13.85 that rounds to the printed estimate of -13.8, an implied standard error of 5.64, and a p-value of 0.014 that matches the printed p. The Results text value (+2.8) gives a midpoint of -11.05, an implied standard error of 7.07 and a p-value of 0.051. The printed p-value cannot follow from the text value. The rounding interval of the printed endpoints is ±0.05 on each limit, and the table reading stays consistent with the printed estimate and p-value across that interval.

For the primary endpoints, the Bonferroni-Holm threshold stated in the article is p < 0.01667. The printed primary p-values (0.19 to 0.99) lie above that threshold in every phenotype and regimen, so the primary conclusion does not depend on the rounding of any printed value checked here. The exercise secondary p-value of 0.014 is described in the article as unadjusted for secondary endpoints.

## Falsification Checks & Alternative Explanations

- Rounding convention. Every whole-number percentage was tested under both half-up and half-even rounding. The only cell where the two conventions differ, 14/112 printed as 12%, passes under half-even. The risk-difference value 6.25 printed as 6.3 is consistent with half-up rounding.
- Denominator choice. Ethnicity and sex cells print their own denominators. Recomputing them against the column header n would change several printed percentages (for example, 9/119 = 7.6% against 9/121 = 7.4%), so the printed denominators are the ones that reproduce, and they were used.
- Alternative explanations for the confidence-limit difference. The two readings could arise from a typesetting sign loss in the text, or from a sign loss in the table. The p-value and the midpoint favour the table reading, so the text reading is the one that does not agree with the printed statistics. Neither reading can be confirmed from the printed values alone.
- Multiple enrolment. The phenotype counts exceed the mITT total by 39. The article attributes this to participants enrolled in more than one phenotype, and the 31 multi-phenotype participants could produce that total.
- Narrative statement about secondary endpoints. The Findings sentence "no differences in secondary endpoints" can be read as describing unadjusted or non-significant comparisons, but the article states that no adjustments were made for secondary endpoints and Table 2 prints a p-value of 0.014 with an interval that excludes zero for one secondary comparison. No benign reading of the printed sentence was found that accounts for that p-value.

## Limitations & Scope of Verdict

The verdict is limited to the ten sealed contingency checks. These check printed counts, denominators and whole-number percentages, plus the count sums stated in the Table 1 age and race blocks and in the Results text. They do not test the adjusted treatment effects, which depend on a model whose coefficients are not printed, nor any result that exists only in the supplementary appendix, which was not downloaded.

The verdict does not assess trial conduct, outcome measure validity, the choice of the modified intention-to-treat population or the appropriateness of the adjustment set. Items listed as unsealed (the ethnicity and sex shortfalls, the middle-dot decimals in the confidence limits and percentages, the adherence denominator and the qualitative secondary-endpoint sentence) are reported for review and are not counted toward the verdict. No value in this report was read from a figure image.
