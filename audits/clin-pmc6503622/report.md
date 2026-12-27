# Audit Report: Five-year survival outcomes for patients with advanced melanoma treated with pembrolizumab in KEYNOTE-001.

- Work ID: `clin-pmc6503622`
- Track: `clinical-trials`
- DOI: `10.1093/annonc/mdz011`
- PMCID: `PMC6503622`
- Journal: Annals of Oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc6503622` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6503622&retmode=xml` (SHA-256: `975bca1903e233ff3da0c70fd7f5ed2a12b2582fbcc929ea0929426238240d6c`)
- `ctgov_nct01295827` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01295827` (SHA-256: `4627a83c5776997673481d97005ed980d3cf7994e55f9dc9156bfc1ff6d3a9d3`)

The paper reports a five-year analysis of the KEYNOTE-001 phase Ib trial in advanced melanoma. It enrolled 655 melanoma patients, of whom 151 were treatment-naive and 496 had been previously treated, with 8 uveal melanoma patients who had no prior systemic therapy. The data cut-off is September 1, 2017, and median follow-up is 55 months. The quantitative content is a set of printed counts and percentages in Table 1, Table 2 (four patients who received a second course), and the Results text. The paper's figures (Kaplan-Meier curves) and supplementary tables were not retrieved as numbers. The registry record for NCT01295827 covers the whole multi-cohort study and was read but not compared as a like-for-like source.

## Audited Claims & Verbatim Quotes

The principal sealed item is the treatment-naive best-response breakdown. The Results state: "In the treatment-naive population, BOR was CR in 38 patients (25%); 40 (27%) achieved PR and 30 (20%) experienced SD, for a DCR of 72% (Table 1)." Table 1 prints the same treatment-naive PR value as 27% against a population of n = 151 (the table header reads "N = 655 n = 151"). Dividing the printed count of 40 by 151 gives 26.49%, which rounds to 26%, not 27%.

Other quoted results reproduce: "104 (16%) achieved CR, 163 (25%) achieved PR, and 156 (24%) achieved SD, for a disease control rate (DCR) of 65%", and "Of the 423 patients who contributed to the DCR". The Results also state "Response was ongoing in 89% ( n = 93) of patients who achieved CR" and "At data cut-off, response was ongoing in 63% ( n = 102) of patients who achieved PR". The abstract states that "73% of all responses and 82% of treatment-naive responses were ongoing at data cut-off."

Two statements were not sealed. The abstract states that "Treatment-related AEs (TRAEs) occurred in 86% of patients and resulted in study discontinuation in 7.8%". The Results state that "65 (10%) discontinued because of a treatment-related AE". The two sentences do not share one stated endpoint, and the abstract's 7.8% of 655 is 51 patients against the 65 printed, so the pair is listed as inconclusive rather than sealed. The Results also state that "569 patients (87%) discontinued because of progressive disease" with listed reasons, while "33 (5%) patients" were still on treatment; the printed status categories sum to 602 of 655.

## Deterministic Forensic Verification

Fourteen contingency checks were run on printed counts with their printed denominators, plus one matched comparison between the Abstract and the Results. One contingency check failed and was sealed as a finding. Thirteen checks passed and were sealed as substantive checks; these are the all-patient best-response row, the all-patient DCR, the treatment-naive CR, SD and PD cells, four ongoing-response rows (CR 89%, PR 63%, treatment-naive CR 92%, treatment-naive PR 73%), the PD discontinuation row (275, 42%), two death rows (412, 63%; 81, 54%), and three treatment-related AE rows (562, 86%; 114, 17%; 65, 10%). Each passing row was computed as count divided by denominator and compared with its printed value at the printed precision.

The matched comparison also fails. The Abstract states that treatment-related AEs "resulted in study discontinuation in 7.8%" of patients. The Results state that "65 (10%) discontinued because of a treatment-related AE", and 65/655 = 9.92% (derived). The gap of 2.2 points is larger than the 0.55 points that rounding of the two values allows. The Abstract figure corresponds to about 51 patients (derived), a count the article does not print.

The sealed contingency finding is the naive PR cell. Count 40 over n = 151 is 26.49%; the printed value is 27%. The miss is 0.51 percentage points, against a half-unit tolerance of 0.50, so it lies outside the rounding tolerance by 0.01 points. Half-up and half-even rounding both give 26%. The count that the printed 27% implies is 41 (41/151 = 27.15%). Count 41 would conflict with the printed 73% ongoing among naive PR responders (29/41 = 70.73%) and with the abstract's 82% ongoing among naive responders (64/79 = 81.01%), while count 40 gives 29/40 = 72.50% and 64/78 = 82.05%. The Results and Table 1 both print 27%.

Derived counts recomputed and consistent, not sealed because the counts are derived rather than printed: all-patient responses ongoing (93 + 102 = 195 of 267, 73.03%); treatment-naive responses ongoing (35 + 29 = 64 of 78, 82.05%); naive DCR (38 + 40 + 30 = 108 of 151, 71.52%, printed 72%); maintained responses after stopping (72 - 7 = 65 of 72, 90.28%, printed 90%); and grade 3/4 and discontinuation totals. The printed sub-counts of the observation group (67 CR and 5 PR, total 72; 6 CR and 1 PR progressing, total 7) add correctly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed 27% for treatment-naive PR is reproduced by the count 41 over n = 151, or by the count 40 over n = 150. The paper prints n = 151 in Table 1 and in the Results, so the denominator of 150 is ruled out by the paper itself. The denominator of 148 also gives 27% for count 40 (40/148 = 27.03%), but 32/148 = 21.62% does not reproduce the printed PD value of 21%, so 148 is excluded by a second printed cell.

The sealed check was rerun under each benign alternative the paper does not rule out: half-up rounding, half-even rounding, and the denominators 148 and 150. Denominator 150 reproduces every treatment-naive percentage, so it is excluded only by the paper's printed n = 151. Count 41 reproduces the printed 27% but conflicts with two printed ongoing-response percentages. The rounding interval of the printed percentage is [26.5, 27.5), so the count 40 cannot round to 27 under any convention that the paper's other rows use. The most parsimonious reading is that the printed 27% should be 26%, a one-digit change. This is a minor rounding finding in the treatment-naive breakdown, and it does not feed the survival estimates or the all-patient response rates.

Confidence intervals in Table 1 were recomputed for comparison, not sealed. The printed limits match the Clopper-Pearson interval in some cells (for example, all-patient PD 25% (22-29) and treatment-naive ORR 52% (43-60)) and the Wilson interval in others (for example, treatment-naive CR 25% (19-33) and PD 21% (15-29) against Wilson 15-28). Because the paper does not state which interval it uses, no CI check was sealed. The printed PR interval of 27% (20-34) matches both methods for count 40 but not for count 41 under Wilson (21-35).

## Falsification Checks & Alternative Explanations

The contingency finding is a single-cell arithmetic mismatch with a stated, unchanged denominator. The alternative that the table is computed on a different population was tested by denominator substitution: n = 148 is rejected by the printed PD cell, and n = 150 is rejected only by the paper's printed n = 151. The alternative that the count is wrong and the percentage is right was tested by count substitution (41) and rejected by two printed ongoing-response percentages.

For the discontinuation mismatch, a difference in definition was considered: the Abstract says "study discontinuation" and the Results say "discontinued". The article defines no separate measure for the two, and both sentences sit beside the same 86% and 17% figures, so the comparison is sealed.

Three candidate discrepancies were examined and not sealed. First, the printed status categories at data cut-off sum to 602 of 655 (33 still on treatment and 569 discontinued), leaving 53 patients with no printed status. The paper does not print a total for the status list and states no other breakdown, and Supplementary Table S2 was not retrieved, so the gap cannot be assigned to a category. Second, the ongoing and progressed counts for CR responders are 93 (ongoing) and 13 (progressed), which total 106 for 104 CR responders. The PR counts close exactly (102 + 61 = 163). The four retreated patients and any response counted on second course may explain part of the CR gap, but the paper does not state how they are counted in these tallies, so the CR gap is listed rather than sealed. Third, the abstract states that one patient each achieved a CR and a partial response "after data cut-off", while Table 2 gives the second-course CR at 6.2 months after the start of a 15.0-month course, which falls within the data; this is a timing statement, not a count, and was not sealed.

The Table 2 durations were read but cannot be tested arithmetically. Patient 4 has a second-course exposure of 4.2 months and a second-course progression at 5.6 months; the paper does not define exposure relative to progression, so this is listed as unverified rather than as a conflict. The ipilimumab subgroup percentages (ORR 46% and 36%; DCR 66% and 64%) appear only in supplementary Table S3, which was not retrieved.

## Limitations & Scope of Verdict

Fifteen checks were run and sealed: two failed (the treatment-naive PR cell, a minor rounding finding, and the Abstract-to-Results discontinuation mismatch), and thirteen passed. Neither failure affects the survival headline. The findings are provisional under the audit rules.

Not checked as numbers: the Kaplan-Meier estimates of overall and progression-free survival (5-year rates 34%, 41%, 21% and 29%) and their medians, which are printed in the text and in Figure 1, which was not read as numeric data. The printed medians lie inside their printed confidence intervals. The supplementary tables (S1 to S4 and Figures S1 to S3) were not retrieved, and they hold the baseline characteristics, the status list, the ipilimumab subgroup, the gene expression score analysis and the immune-mediated AE data. The ClinicalTrials.gov record was retrieved, but it describes the whole multi-cohort KEYNOTE-001 study and was not used for a like-for-like comparison.

The numbers in the discussion about other studies, including ipilimumab (12.3% to 28.4%) and nivolumab (34% and 17.3 months), and the eight-patient nivolumab retreatment series, are cited from other publications and were not retrieved. The arithmetic of the eight-patient series (2/8 = 25%, 3/8 = 37.5%, printed 38%, and 5/8 = 62.5%, printed 62%) is consistent under half-even rounding, but it is not a result of this paper and was not sealed.

The verdict concerns only the printed numbers in this paper and the two places where those numbers do not agree.
