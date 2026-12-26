# Audit Report: Quemliclustat and chemotherapy with or without zimberelimab in metastatic pancreatic adenocarcinoma: a randomized phase 1 trial.

- Work ID: `appl-pmc13099643`
- Track: `applied-econ`
- DOI: `10.1038/s41591-026-04283-z`
- PMCID: `PMC13099643`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13099643` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13099643&retmode=xml` (SHA-256: `1f4065a694b43fd94dfa0843fcb99287885e0304eeaeeea9243a5a6169462d31`)
- `ctgov_nct04104672` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04104672`

The target is a randomized phase 1 trial of quemliclustat with gemcitabine and nab-paclitaxel, with or without zimberelimab, in metastatic pancreatic adenocarcinoma (registry NCT04104672). The dose-escalation phase reports an overall column of N = 22 across five dose cohorts. The dose-expansion phase has three columns: Q + G/nP (N = 29), Q + G/nP + Z (N = 61) and a pooled column (N = 93). The audited scope is Tables 1, 2 and 3 of the main text and the response-rate and disease-control percentages quoted in the results paragraph.

## Audited Claims & Verbatim Quotes

Table 1 prints, for each dose-expansion column, the number of patients in each ECOG category, with percentages printed as whole numbers. The ECOG 0 row reads "0 | 9 (31) | 19 (31) | 33 (36)". The governing statement in the Methods is that "Analyses were based on the safety-evaluable population, defined as all patients who received at least one dose of any study treatment." Table 3 prints the confirmed and unconfirmed objective response rates (ORR) and disease control rates (DCR) with 95% confidence intervals, and the results paragraph states the ORR and DCR figures for the two arms as 38% and 25% (ORR) and 86% and 72% (DCR). Those four text values match the Table 3 confirmed-response and disease-control cells on the arm denominators of 29 and 61.

Every count and percentage pair in Tables 1 and 2 was recomputed from its printed denominator, which is the column N in each case. Each check in proof.json lists the printed count, the denominator, the printed percentage and the decimal precision, and binds each printed number to the verbatim table row it came from. Twenty contingency checks were submitted: thirteen reproduce and seven do not.

## Deterministic Forensic Verification

The automated lead scan returned eleven count and percentage leads. Seven are the failing cells above. The other four are not findings. Three concern dose-escalation columns: the Table 1 ECOG 0 row of the 75 mg column (3 of 3, 100%, with the ECOG block summing to 3), and the TEAE rows of the 25 mg and 75 mg columns of Table 2. The Table 2 rows were flagged against a block sum, but the TEAE "Any" row is not a subset of the "Grade 3 or higher" row, so a block sum is not the right denominator. Each of these printed cells reproduces on the printed column N (4 of 4 is 100%, 1 of 4 is 25%, and 2 of 3 is 67%). The fourth lead, on the 125 mg column of Table 1, flagged no row when its six rows were compared with their own block sums. The rows of these columns are sealed as passing checks.

The thirteen passing checks cover the sex, race and ECOG rows of the dose-escalation and dose-expansion columns, the characteristics rows of the dose-expansion columns (liver metastasis, prior surgery, prior systemic therapy, prior radiotherapy, ongoing and discontinued treatment, and ongoing or discontinued study), most of the adverse-event rows in the dose-escalation columns, the adverse-event rows of the dose-expansion columns, and the grade 3 or higher study drug-related rows. Each of these checks reproduces every printed percentage at its printed precision.

The seven failing checks are each a single printed cell that does not reproduce. The dose-expansion ECOG 0 cell in the pooled column prints 33 (36%) on N = 93; 33 / 93 is 35.48%, which rounds to 35. The discontinued-study cell for Q + G/nP + Z prints 43 (71%) on N = 61; 43 / 61 is 70.49%, which rounds to 70. The overall dose-escalation grade 3 or higher SAE cell prints 10 (46%) on N = 22; 10 / 22 is 45.45%, which rounds to 45. The Q + G/nP study drug-related SAE cell prints 10 (35%) on N = 29; 10 / 29 is 34.48%, which rounds to 34. The Q + G/nP + Z gemcitabine-related and nab-paclitaxel-related grade 3 or higher cells each print 43 (71%) on N = 61, and the Q + G/nP decreased neutrophil count cell prints 10 (35%) on N = 29. Each of these seven gaps lies outside the half-unit tolerance of 0.5 points at zero decimals, and no integer count reproduces the printed value on the printed denominator.

![Mechanism diagram](diagrams/mechanism.svg)

The pooled dose-expansion denominator of 93 was checked before it was used. The footnote defines the column as all patients treated with quemliclustat 100 mg and G/nP with Z. That covers the randomized arm (61), the non-randomized expansion cohort (116 enrolled minus 29 and 61, which is 26) and the 100 mg dose-escalation cohort (6). These add to 93, and 93 plus the 29 patients without zimberelimab gives the paper's Quemli100 cohort of 122. The pooled column is therefore not meant to equal the sum of the two printed arms.

One interval limit is listed as unsealed. An exact (Clopper-Pearson) interval for 15 of 61 has a lower limit of 14.46%, which rounds to 14, and the paper prints 15. The paper does not name its interval method, so this is not a deterministic mismatch.

## Counterfactual Mechanism & Sensitivity Analysis

For each failing cell the counterfactual is the printed count that would reproduce the printed percentage. For the ECOG 0 pooled cell, a percentage that rounds to 36 on N = 93 requires a count between 33.02 and 33.94, so no integer count reproduces it. The discontinued-study cell requires a count between 43.01 and 43.61 on N = 61, and the overall SAE cell requires a count between 10.01 and 10.23 on N = 22. For the Q + G/nP study drug-related SAE cell, the printed 35% needs a count between 10.01 and 10.29 on N = 29. No alternative denominator printed in the article reproduces the seven values.

The sensitivity of the verdict to rounding is small. All seven gaps lie between 0.51 and 0.55 points, so each one is just outside the half-unit tolerance. A rounding convention that rounded half away from zero instead of to the nearest integer would not change any of the seven results. All seven printed values do result from rounding twice, first to one decimal and then to a whole number (for example 35.48 to 35.5 to 36). The paper does not describe this, and other cells do not follow it: 10 of 22 is printed as 45 in the Female row and 46 in the SAE row.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation is a typographical error in the printed count or percentage. Each failing cell has a neighbour in the same row or column that reproduces, which argues against a systematic error in the row and makes a single transcription slip the simplest explanation. A second alternative is that a different denominator was used, such as the safety-evaluable population for adverse events. The Methods state that safety analyses use all patients who received at least one dose, and the adverse-event column totals already match the arm N values. A third alternative is that the percentage was computed on a subset not printed in the table. The article prints no such subset, and no footnote states one for the failing cells. The only table footnote quoted in the falsification fields is the Table 1 note defining derived data ("a Derived from baseline tumor assessment data. b Derived from prior procedure data."); it explains no missing or altered denominator, so it does not account for any of the seven cells.

The denominator of 93 for the ECOG 0 pooled cell is confirmed by the cohort counts described above, so a wrong pooled denominator does not explain that cell.

## Limitations & Scope of Verdict

The verdict covers the count and percentage pairs of Tables 1 and 2 as printed in the main text. Table 3 was checked only for its text values and for the consistency of its confidence intervals with the printed arm sizes. The supplementary tables and figures referenced by the article were not retrieved for this audit, and the checks do not use them. Median ages and ranges, the median duration of response, and the planning assumptions in the sample-size paragraph were not recomputed, because the printed values do not contain the event or patient-level data needed to do so. The registry record was not compared with the printed arm sizes.

The verdict is therefore narrow. Seven printed cells in the adverse-event and characteristics tables do not reproduce from their own printed denominators, which is a finding of table arithmetic. The efficacy figures quoted in the text reproduce against Table 3, and nothing in this audit suggests that the trial's headline conclusions change. The headline impact is recorded as does not affect headline, and the severity tier is recorded as table arithmetic only.
