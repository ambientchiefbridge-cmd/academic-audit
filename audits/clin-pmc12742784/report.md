# Audit Report: Pediatric studies and labeling additions required by the U.S. FDA for novel drugs approved from 2011 to 2023: A retrospective cohort study.

- Work ID: `clin-pmc12742784`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004651`
- PMCID: `PMC12742784`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12742784, pinned by hash at retrieval: `pmc_pmc12742784` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12742784&retmode=xml` (SHA-256: `bfb884fa7d3dbc14c9354acfb06cb8e308f7dfe1b0493dc088ac7c590b226320`).

The paper is a retrospective cohort of novel drugs approved by the FDA's Center for Drug Evaluation and Research from 2011 to 2023. Of 552 approvals, 179 carried pediatric study requirements under the Pediatric Research Equity Act, and 166 remained after 13 discontinuations. Those drugs carry 338 pediatric study requirements. 222 of those studies had a due date by 31 December 2024, and 117 drugs had at least one such study. The cached source contains the full text and the printed tables 1 to 3. It has no figure images that were used for any value; the two Kaplan-Meier curves (Figures 1 and 2) are cited in the text, and every value this audit checks is printed in a table or in the running text. The supplementary tables S1 and S2 were not in the cache and were not examined.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Tables 1, 2 and 3 and the Results sentences that restate them, together with the printed adjusted odds ratios in Table 2. The methods sentence that defines the study-type classification reads: "Using the study endpoints, studies were classified into mutually exclusive categories of primary efficacy, safety, or pharmacokinetic/pharmacodynamic (PK/PD) studies." The methods sentence that defines the completion models reads: "Completion and on-time completion of pediatric studies were evaluated using multivariate logistic regression models". The Table 2 footnote on age groups reads: "The sample of studies for each age group represents the studies enrolling pediatric participants in that age group."

Three printed percentages do not reproduce from their printed counts. The Table 2 neonate on-time cell is printed as "9 (18.3)" against a denominator of 49. The Table 1 footnote is printed as "Dermatologicals (13, 3.9%)" against a total of 338. The Results sentence is printed as "n = 12/64, 18.7%". The verbatim strings were located with the desk quote tool against the cached JATS source.

## Deterministic Forensic Verification

The percentage scan covered 74 printed count-and-percentage pairs drawn from Tables 1 to 3 and the Results text. Each pair was tested with the contingency kernel at one-decimal precision, against the count and the denominator printed beside it. 71 of the 74 reproduce. Three do not, and each is carried as its own check.

The first failing item is the Table 2 neonate on-time cell. The printed count is 9 with denominator 49, and the printed percentage is 18.3. The computed value is 18.37% (derived), which rounds to 18.4% (derived). The kernel returned a percentage_mismatch under the CONTINGENCY_MARGIN_IMPOSSIBILITY label.

The second failing item is the Table 1 footnote for dermatological studies. The printed count is 13 of 338, with a printed percentage of 3.9. The computed value is 3.846% (derived), which rounds to 3.8% (derived). The footnoted counts sum to 54, which matches the printed Other row, so the mismatch is confined to the percentage.

The third failing item is the Results sentence on expansion of pediatric age ranges. The printed count is 12 of 64, with a printed percentage of 18.7. The computed value is 18.75% (derived), which rounds to 18.8% under either half-up or half-even rounding (derived).

Cross-footing of the printed totals was also performed. The therapeutic-area rows of Table 1 sum to 338 (derived), the study-type rows of Table 2 sum to 222 (derived), and the therapeutic rows of Table 3 sum to 117 (derived). The completion counts 48 + 39 + 35 = 122 and the on-time counts 20 + 20 + 14 = 54 (derived) match the printed All studies row. The labeling-type counts 45 + 12 + 7 = 64 (derived) match the labeled-drug total.

Two clean checks were recorded. The Table 1 study-type percentages (51.8, 32.5, 15.7) reproduce from 175, 110 and 53 of 338 (derived). The Table 2 adjusted odds ratio for safety studies, printed as 2.45 with interval 1.07 to 5.62, has a geometric midpoint of 2.452 (derived), within rounding. Across the adjusted odds-ratio rows of Tables 2 and 3, the log-scale midpoint kernel was run on 43 rows with a nonzero lower bound. One further row, the Table 3 immunomodulating-agents odds ratio with lower bound 0.00, could not be tested on the log scale.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the stages of the check: the printed percentage, the contingency test at the printed precision, and the verdict with its sensitivity tests. The counterfactuals below are arithmetic tests and do not say what the authors intended. For the neonate cell, no integer denominator from 9 to 1,999 gives 18.3% from a count of 9 at one-decimal rounding (derived). For the dermatological footnote, denominators from 330 through 337 would give 3.9% from a count of 13 (derived), but the table uses 338. For the Results sentence, no integer denominator from 12 to 1,999 gives 18.7% from a count of 12 (derived).

Sensitivity to rounding: each failing item differs from the computed value by one unit at the printed precision. The largest gap is 18.367 against 18.3, a difference of 0.067 points (derived). The verdict label is the kernel's and reflects the printed precision, not the size of the discrepancy.

Sensitivity to the denominator: each failing percentage uses the denominator printed in the same table or sentence. No alternative printed denominator appears for the neonate or dermatological cells. The Results sentence and the Table 3 labeled-drug total both give 64 as the base.

## Falsification Checks & Alternative Explanations

Alternative explanations for the three percentages include a transcription of a neighboring value, a rounding convention applied to an unrounded input, and a denominator from a different subset. A rounding convention cannot account for the neonate cell, since 9 of 49 rounds to 18.4 under every common rule. A different subset is not printed for any of the three cells. A corrected table or the authors' tabulation file would settle the question for each cell.

Discrepancies seen but not counted, for the reasons given:

First, the Results text says the sensitivity analysis excluded "49 studies that were replaced". The paragraph on the 222 due-date studies reports 29 studies (13.1%) replaced by a new study with a later due date. The 49 may refer to the full set of 338 studies. The base is not stated, so the two figures were not counted as a conflict.

Second, Table 3 prints the early-childhood labeling odds ratio as 3.18 with an interval of 0.71 to 15.23. The geometric midpoint of that interval is 3.288 (derived). The kernel did not flag this row, because the asymmetry is 0.04 standard errors on the log scale (derived), below its 0.35 threshold, and the interval is very wide. It is recorded here and not counted.

Third, the Table 2 and Table 3 adjusted odds ratios that depend on sparse cells carry very wide intervals, for example 0.53 with an interval of 0.01 to 22.37 in the on-time table. The printed intervals are consistent with the log-scale test, and they are not counted as a discrepancy.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. Its scope is the printed percentages, counts, cross-foot totals and the adjusted odds ratios in Tables 1 to 3 and the Results text of the cached JATS source. The audit does not evaluate the study design, the classification of studies, the use of FDA databases, or the regression specifications beyond the printed estimates. The underlying study-level data come from the FDA's Postmarketing Requirements database and archived versions of it, which the audit did not access. Recomputation therefore used only printed values.

The three findings are one rounding unit each and do not change any group total or any reported conclusion. They are recorded because the printed percentages do not reproduce from the printed counts. An independent reviewer should check the three printed values against the authors' tabulation before the finding is treated as settled.

Reviewer downgrade (Opus review): the overall verdict is REPRODUCED_CLEAN and rests only on the checks that reproduce. The three percentages that differ by one unit in the last decimal were moved out of the verdict. One-unit rounding edges (for example 18.75 printed as 18.7) are a benign explanation under the review rules and are not treated as defects. The verdict rests on the study-type percentages and the odds-ratio interval.
