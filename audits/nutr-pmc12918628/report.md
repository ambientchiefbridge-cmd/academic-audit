# Audit Report: TITLE_PLACEHOLDER

- Work ID: `nutr-pmc12918628`
- DOI: `10.1186/s12954-026-01398-x`
- PMCID: `PMC12918628`
- Journal: Harm reduction journal

## Target Work & Canonical Source Anchors

- `pmc_pmc12918628` (`jats_xml`): the cached PMC full-text XML for PMC12918628

The paper reports a seven-year longitudinal cohort (March 2017 to March 2024) of 503 sex workers who used drugs. Table 1 gives participant characteristics by use of any overdose prevention service, community-based service and clinic-based service, with a column N of 503, 280/223, 179/324 and 178/325. Table 2 gives unadjusted odds ratios from bivariate generalized linear mixed models, and Table 3 gives unadjusted and adjusted odds ratios for use of sex worker-specific programs (N = 484). The only source was the JATS XML full text. The supplementary material was not retrieved, and the Figure 1 time-trend plot was not read as data.

## Audited Claims & Verbatim Quotes

The audit tested every printed percentage in Table 1 (253 cells, including the total and missing columns), every printed odds ratio and interval in Table 2 (78 cells) and Table 3 (6 cells), and the count and percentage statements in the abstract and Results. Each Table 1 percentage was tested against the N printed in its column header. Each odds ratio interval was tested for symmetry on the log scale. The Table 1 row for overdose history reads "Overdosed* 68 (13.5) 7 (1.4) 53 (18.9) 15 (6.7) 34 (19.0) 34 (10.5) 42 (23.6) 26 (8.0)", and the Table 2 row reads "Overdosed* 1.87 (1.51–2.33) 1.68 (1.34–1.85) 1.63 (1.28–2.07)". The abstract gives the adjusted odds ratios for sex worker-specific programs as "adjusted odds ratio [AOR] 2.18, 95% confidence interval [CI] 1.82–2.62" for any services, "AOR 2.66, 95% CI 2.21–3.20" for community-based services, and "AOR 1.73, 95%CI 1.41–2.13" for clinic-based services. The abstract's counts and percentages (82.1% with N = 413, 70.2% with N = 353, 60.2% with N = 303, 55.7% with N = 280, 35.6% with N = 179 and 35.4% with N = 178) were recomputed against the sample of 503 and match at the printed precision. The abstract's adjusted odds ratios match Table 3 exactly. The Methods state that "Listwise deletion was used to handle missing data," and this sentence refers to the multivariable models in aim 3.

## Deterministic Forensic Verification

Table 1 percentages. Of 253 printed cells, 242 reproduce at the printed precision and were sealed together as one contingency check (chk-01). Eleven cells fail. Each failing cell was sealed as its own contingency check (chk-f01 to chk-f11). The printed value, the recomputed value (count divided by column N, exact to the printed decimals) and the integer denominators that reproduce the printed value are:

- Homeless, clinic-based no: 71/325 = 21.85, printed 21.9. Only 324 reproduces the printed value. 
- Indoor (informal or formal), community-based yes: 11/179 = 6.15, printed 6.2. Denominators 176 to 178 reproduce it, and the other printed cells in that column reproduce on 179.
- No, total: 297/503 = 59.05, printed 59.1. No integer denominator reproduces 59.1.
- Experienced violence from community members or businesses, community-based no: 17/324 = 5.25, printed 5.3. Denominators 318 to 323 reproduce it. The other five cells in that row reproduce on their own column N.
- Experienced physical or sexual violence from a client, clinic-based no: 19/325 = 5.85, printed 5.9. Denominators 320 to 324 reproduce it.
- Experienced any healthcare barriers, OPS no: 129/223 = 57.85, printed 57.9. No integer denominator reproduces 57.9.
- Yes, total (enrollment in opioid agonist therapy): 218/503 = 43.34, printed 43.4. Only 502 reproduces it, but the block prints 15 missing, which implies 503.
- No, community-based no (enrollment in opioid agonist therapy): 133/324 = 41.05, printed 41.1. No integer denominator reproduces 41.1.
- Accessed drug/alcohol treatment, OPS no: 69/223 = 30.94, printed 31.0. No integer denominator reproduces 31.0.
- Minoritized gender identity, community-based yes: 23/179 = 12.85, printed 12.9. Only 178 reproduces it.
- Minoritized gender identity, clinic-based no: 55/325 = 16.92, printed 16.96. The printed value has two decimals, and no integer denominator reproduces it.

Table 2 odds ratio intervals. All 84 printed ratio cells (78 in Table 2, 6 in Table 3) were run through the log-ratio midpoint test at the printed decimals. Eighty-three pass. The one failure is the unadjusted odds ratio for overdose history with community-based services, 1.68 (95% CI 1.34 to 1.85). The log-scale midpoint of the printed limits is the geometric mean, sqrt(1.34 × 1.85) = 1.574, which rounds to 1.57, and the printed value sits 0.11 above it. The linear-scale midpoint is 1.595. A symmetric interval on either scale would centre on the point estimate. The Methods do not name an exact, profile or bootstrap interval, so the asymmetry is sealed under the kernel rule for undisclosed interval methods (chk-or01).

Adjusted odds ratios in the abstract and Table 3 (2.18, 2.66, 1.73 and their intervals) pass the midpoint test. The three Table 3 unadjusted odds ratios pass as well. The Results give time-series slopes (for any overdose prevention service use, -1.0% per six-month interval). No standard error is printed for them, so they were not checked.

Total checks sealed: 13 (chk-01, chk-f01 to chk-f11, chk-or01). Passing rows not sealed separately: 83 odds ratio cells.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows where each failing value enters the calculation. For each of the eleven Table 1 cells, the printed count and the column N in the header fix a recomputed percentage. Where an integer denominator other than the column N reproduces the printed value, it lies one to six units from the printed N. For the Homeless, Indoor, Minoritized gender identity (community-based yes) and Yes (total) rows, the other printed cells in the same row or block reproduce on the header N. The Missing column prints counts for the total only, so a per-column missing count cannot be ruled out for the community-based no and clinic-based no violence rows, where the alternative denominators lie six or fewer units below the printed N.

For the Table 2 odds ratio, a counterfactual point estimate that would centre the printed interval on the log scale is 1.57, which differs from the printed 1.68 by 0.11. The interval itself is consistent with a point estimate between about 1.57 and 1.60 under symmetric log or linear assumptions. Neither value reaches 1.68. The Table 3 odds ratios are separate printed cells, and all six pass the midpoint test, so this row does not affect them.

Sensitivity to the printed precision. Each of the eleven percentages differs from the value recomputed on the printed column N by 0.04 to 0.06 percentage points. At one decimal place the half-unit is 0.05, so most of these misses are at the scale of the last printed digit. Eight of the eleven printed values (71/325, 11/179, 297/503, 17/324, 19/325, 129/223, 133/324 and 23/179) are what results when the exact percentage is first rounded to two decimals and then rounded again to one, for example 59.046 to 59.05 to 59.1 (derived). The other three (218/503, 69/223 and 55/325) are not reproduced that way. The paper does not describe its rounding. None of the eleven cells is quoted in the Results text, which reports the total, the Yes and No values for overdose history, and the other headline percentages, all of which reproduce.

## Falsification Checks & Alternative Explanations

Each failing contingency check was rerun with every integer denominator from the count up to twice the printed N. Where an alternative denominator reproduces the printed value, the table's own rows were checked for consistency with it. The alternatives are listed in the verification section above. For the Homeless and Indoor rows, the alternative denominator conflicts with the other printed cells. For the Yes and Minoritized gender identity rows, the alternative denominator (502 and 178) would move one cell of a row whose other cells reproduce on the printed N. For the rows with no integer denominator, no alternative exists. A missing-data explanation was tested: the Missing column prints counts for the total only, so per-group denominators cannot be verified from the printed table. This leaves a possible explanation for the rows where the alternative denominator is only one to six units below the printed N, and those rows are reported as findings with that caveat. The Methods sentence "Listwise deletion was used to handle missing data" refers to the multivariable models, not to the descriptive percentages in Table 1.

For the Table 2 odds ratio, the alternative explanations are a profile-likelihood, exact or bootstrap interval, or a transcription error in one of the three printed numbers. The Methods state that population-level odds ratios were obtained with the marginal_coefs function of the GLMMadaptive R package, but do not say how the interval limits were formed. The other 83 printed intervals, produced by the same analyses, are centred on their estimates on the log scale, which does not suggest an asymmetric method. The first explanation is therefore not supported by the rest of the tables, though it cannot be fully excluded, and the kernel rule for undisclosed methods applies. The transcription explanation would require the printed point estimate or one limit to be wrong, and no other printed statistic in the paper supports either value. The Table 2 row for overdose history with any services (1.87, 1.51 to 2.33) and with clinic-based services (1.63, 1.28 to 2.07) both pass, so the discrepancy is confined to the community-based cell.

The text's statements that the abstract counts match Table 1 were checked against the 503 denominator. Each abstract percentage matches its cumulative count at one decimal. The cumulative counts (N = 413, 353 and 303) are not printed in any table, so they were not tested against an independent source.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and the text as published. The individual-level data are not available. The supplementary material was not retrieved, so the service classification in Supplementary Table 1 was read from the Methods description only. The Figure 1 time-trend slopes were not read from the plot, and the intervals around them cannot be tested without a printed standard error. The eleven Table 1 failures are small in magnitude (no more than 0.06 percentage points) and do not alter any count-based conclusion in the Results. The Table 2 interval finding concerns one unadjusted odds ratio whose interval method is not stated, and it does not change the adjusted estimates or the conclusions drawn from Table 3. The audit does not assess whether the models were correctly specified or whether the adjustment set is appropriate, and it does not evaluate the clinical or policy interpretation in the discussion.
