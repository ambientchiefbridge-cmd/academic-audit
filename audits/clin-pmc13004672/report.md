# Audit Report: Bimagrumab plus semaglutide alone or in combination for the treatment of obesity: a randomized phase 2 trial.

- Work ID: `clin-pmc13004672`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04204-0`
- PMCID: `PMC13004672`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13004672` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13004672&retmode=xml` (SHA-256: `e66391f853d19e5dc7e84f5b9908d8c3e434ee2165bb3a8d922563851c0baa9e`)
- `ctgov_nct05616013` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05616013` (SHA-256: `db3ba54fcfdf3324c943cc3b120bf55a488936f67270aa66c24b54fb24f0305d`)
- `ctgov_nct06643728` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06643728` (SHA-256: `900b3ac16c0621bfe584390694c08b0c2f84abc8fa5f0d3c87164285516dff0e`). Not used in any check; it registers a separate bimagrumab and tirzepatide trial.

The paper reports a double-blind, placebo-controlled phase 2 trial of 507 adults with obesity randomized 1:1:1:1:1:1:1:1:1 to placebo, two bimagrumab doses (10 mg/kg or 30 mg/kg intravenously every 12 weeks), two semaglutide doses (1.0 mg or 2.4 mg weekly), and four combinations. The primary period ran to week 48 and an open-label extension ran to week 72. The registry record NCT05616013 lists body weight change from baseline at week 48 as its only primary outcome and an actual enrollment of 507.

The full text was read from the cached JATS XML. Figure 1 and Figure 2 are images and were not read as data. Extended Data Table 1 is supplied as an image in the cached file, and its rows were not retrieved as text.

## Audited Claims & Verbatim Quotes

The abstract states: "The least squares mean absolute changes in body weight at week 48 were −9.3 kg (bimagrumab 30 mg kg−1), −14.2 kg (semaglutide 2.4 mg) and −17.8 kg (bimagrumab 30 mg kg−1 plus semaglutide 2.4 mg ...) versus −3.3 kg (placebo)." Each value equals the printed body weight row of Table 2 (placebo −3.3 ± 1.4; 30 mg/kg −9.3 ± 1.3; 2.4 mg −14.2 ± 1.2; 30 mg/kg plus 2.4 mg −17.8 ± 1.3). These four matches were made by hand and were not sealed, because the abstract does not state the analysis population or adjustment and the matched mode needs both sides to carry the same fields.

The Results opening paragraph states: "Treatment discontinuations due to adverse events were higher in the bimagrumab groups (14.0–21.4%) than in the semaglutide (3.6–8.8%), combination (5.3–12.5%) and placebo (3.6%) groups." The bimagrumab range matches Table 3 (12/56 = 21.4%, 8/57 = 14.0%). The placebo value matches (2/55 = 3.6%). The semaglutide upper bound is printed as 8.8%, while the 2.4 mg cell is printed as 8.9% (5/56 = 8.93%). The combination lower bound is printed as 5.3%, while the combination cells are 10.7%, 5.5%, 5.5% and 12.5%.

The same opening paragraph also states: "During the extension period, 25 (7.1%) participants discontinued treatment." With 377 completers at week 48 (377/507 = 74.4%, which matches the text), 25/377 is 6.6%. The value 7.1% would require a denominator of about 352, which the paper does not print.

The normoglycemia sentence in the Results states that normoglycemia at week 48 was achieved in "19 of 29 participants (66%, bimagrumab groups), in 23 of 27 participants (85%, semaglutide groups) and in 44 of 45 participants (98%, combination groups), compared to six of 15 participants (40%) in the placebo group." These sums were recomputed from the prediabetes row of Table 2 (7/11 + 12/18 = 19/29; 10/13 + 13/14 = 23/27; 10/11 + 14/14 + 11/11 + 9/9 = 44/45) and match.

## Deterministic Forensic Verification

Precheck reported five tables and no scanned test statistics (nhst_scanned = 0), so the tables were read directly. No retraction or scrutiny notice was flagged. The lead pass reported zero count or percentage leads and zero estimate-against-interval leads.

Nine substantive checks were sealed: eight are contingency checks on count and percentage rows, and one is a registry comparison. The contingency checks cover 46 table rows and 336 printed percentage cells (counted from the sealed proof). Every sealed cell reproduced at its printed precision on its denominator:

- chk-01: Table 1 female sex row, nine arm denominators (56, 56, 57, 56, 57, 56, 56, 56, 57).
- chk-02: Table 1 race rows (four rows, a partition of each arm's n).
- chk-03: Table 1 Hispanic or Latino row.

The Table 1 BMI category rows are not sealed. Every printed percentage reproduces on the column sums of the four rows (55, 56, 57, 55, 56, 56, 55, 56, 55), which also equal the Table 3 safety-set denominators. Percentages computed on the full randomized n (56 or 57) do not reproduce for 19 of the 36 cells. The denominator is a four-term sum that the binding rules cannot express, and the footnote states that N varies because of missing values, so the pattern is explained by the block sums, a footnote-explained denominator.
- chk-05: Table 2 prediabetes normoglycemia row, n/N and percentages (nine cells).
- chk-06: Table 3 top rows (any adverse event, serious adverse event, discontinuation), denominators 55, 56, 57, 55, 56, 56, 55, 56, 55 from the safety-set footnote.
- chk-07: Table 3 primary-reason discontinuation rows (six rows).
- chk-08: Table 3 adverse events in at least 10% of any group (25 rows).
- chk-09: Table 3 adverse events of special interest (five rows).

- chk-10 (registry comparison) for the primary outcome and enrollment. The published primary outcome is body weight change from baseline at week 48, which matches the registry measure. The analyzed n of 507 matches the registry enrollment count.

Recomputed by hand and not sealed: the eight differences from placebo in the body weight row of Table 2 (for example, 30 mg/kg: −9.3 − (−3.3) = −6.0 against the printed −5.9, inside the rounding bound of the two printed values). All eight agree with the printed differences to within 0.1. The fat loss index in Table 2 was recomputed from the printed fat and lean changes. All nine printed values lie within the rounding bounds, and the three values of 100 are the printed cap.

Not sealed, with reasons:

- The confidence intervals and p values in Table 2 (for example, body weight 10 mg/kg: −2.7 (−6.2 to 0.8), p = 0.133). The footnote says two-sided t-tests after multiple imputation, but no t statistic and no degrees of freedom are printed, so nhst cannot be bound. The half-widths of the intervals imply standard errors of the difference that are smaller than the root-sum-of-squares of the printed standard errors (for example, about 1.8 against 2.0 for 10 mg/kg). Whether the two are inconsistent depends on the covariance between arms, which is not printed.
- Table 1 continuous rows. The footnote states that N varies across variables because of missing values and prints no n for each row, so the weighted-mean conservation check is switched off for these rows.
- The semaglutide upper bound of 8.8% in the Results opening paragraph lies within the half-unit sum of the 8.9% cell, so it passes the kernel's half-unit tolerance, and the sentence is listed here for transparency.
- The combination lower bound of 5.3%. The value equals 3/57, with a denominator the table does not use for that arm (3/55 = 5.5%). The sentence names no arm, so no matched check could be set up.
- The extension discontinuation of 7.1% described above.
- The Results sentence on total hip BMD reports that decreases were significantly greater "(P < 0.05)". Table 2 prints no p value for the BMD rows, so the statement cannot be checked.
- The week 72 values in the text are drawn from Extended Data Table 1, which is not retrievable as text.

Counts: contingency rows run 46 (plus the 4 BMI rows, not sealed, reproduced by hand); contingency rows passed 46; contingency checks sealed 8; registry comparison run 1, passed 1, sealed 1. Total sealed checks: 9, all REPRODUCED_CLEAN. No row or check failed a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks reproduce the printed percentages from their printed counts, so no counterfactual value is proposed for them. For the unsealed statements, the values that would have reproduced them are: 5.3% equals 3/57 (the table uses 3/55 = 5.5% for that arm); 8.8% lies within half a unit of 5/56 = 8.93% (printed 8.9%); 7.1% equals 25/352 = 7.10%, and the paper prints no denominator of 352.

Rounding bounds. For a percentage printed to one decimal, the acceptable interval is the exact value plus or minus 0.05. For the fat loss index, the bounds come from the printed means plus or minus 0.05 on each input, capped at 100. The ranges for each arm are: placebo 77.08 to 81.25 (printed 79.2); 1.0 mg 71.51 to 72.58 (printed 72.0); 2.4 mg 70.74 to 71.48 (printed 71.1); 10 mg plus 1.0 mg 90.65 to 91.46 (printed 91.1); 10 mg plus 2.4 mg 90.46 to 91.22 (printed 90.8); 30 mg plus 1.0 mg 94.92 to 95.70 (printed 95.3); 30 mg plus 2.4 mg 92.01 to 92.60 (printed 92.3). For the 10 mg and 30 mg arms, lean mass rose while fat mass fell, so the ratio exceeds 100 and the printed value is the cap of 100.

Sensitivity to denominators. Table 1 percentages on the randomized n (56 or 57 per arm) do not reproduce for the BMI category rows. They do reproduce on the column sums of those rows (55, 56, 57, 55, 56, 56, 55, 56, 55), which also equal the Table 3 safety-set denominators. The paper does not state this denominator explicitly, so the check records the sums as the denominators used.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for every printed percentage that failed on the randomized n. The safety-set n (Table 3 footnote: participants who received at least one dose) explains the Table 3 rows and the BMI rows. The intention-to-treat n explains the Table 1 and Table 2 rows. The block-sum denominator explains the BMI rows. No printed percentage failed on all of these.

For the Table 2 body weight differences, an alternative reading (differences computed from unrounded values) lies within the printed rounding bound; all eight differences were within 0.1 of the printed value.

For the registry comparison, the registry measure is the body weight change at week 48, and the registry enrollment of 507 is an actual count. The paper discloses the same primary endpoint. No alternative registration or outcome switch is indicated by the cached record; the cached file contains only the current record and no historical versions.

The unsealed discontinuation ranges could be explained by a different safety population or a different arm denominator. Neither is stated in the sentence, so the sentence cannot be tested against the table and is listed as unsealed.

## Limitations & Scope of Verdict

This verdict covers the printed tables, the text statements listed above, and the registry primary outcome and enrollment. It does not cover the figures, Extended Data Table 1 (an image in the cached file), the source data files (not downloaded), or the analyses that were not printed (model covariates, the imputation procedure, and the covariance of the arm estimates). Confidence intervals and p values in Table 2 could not be tested for lack of degrees of freedom. The verdict does not assess whether the trial's conclusions are supported, and it does not cover the data collection or the safety analyses beyond the printed counts. Text values that depend on an unprinted denominator are listed as inconclusive, not as discrepancies.
