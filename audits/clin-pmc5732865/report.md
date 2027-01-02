# Audit Report: Baseline prevalence and longitudinal evolution of non-motor symptoms in early Parkinson's disease: the PPMI cohort.

- Work ID: `clin-pmc5732865`
- Track: `clinical-trials`
- DOI: `10.1136/jnnp-2017-316213`
- PMCID: `PMC5732865`
- Journal: Journal of neurology, neurosurgery, and psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc5732865` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5732865&retmode=xml` (SHA-256: `9f9db9f1eba27e04f1716e0ae6e650563072418660d2fb96904c1cecb059411b`)
- `ctgov_nct01141023` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01141023` (SHA-256: `4cb00da21b5f0f44c75f8609ae0e136e8d1187adeddf3bedff7d3d9bf0f47520`)

The study is a prospective observational cohort of 423 newly diagnosed Parkinson's disease (PD) participants and 196 healthy controls (HC), with follow-up at year 1 and year 2 for non-motor symptoms (NMS) measured with MDS-UPDRS Part I and other scales. The audit covers the five printed tables: Table 1 (baseline characteristics), Table 2 (MDS-UPDRS Part I items and subdomains), Table 3 (non-motor scales), Table 4 and Table 5 (regression predictors). The ClinicalTrials.gov record NCT01141023 was cached and was used only to confirm the registration identifier. Every number and quotation in this bundle comes from the cached JATS XML of the article. The registry's outcome list was not compared with the paper.

## Audited Claims & Verbatim Quotes

The central quotations are the Table 1 race row, quoted as "Race White 391 (92.4%) 182 (92.7%) 0.85", and the Table 1 header, quoted as "Variable PD subjects (n=423) Healthy controls (HC) (n=196)". The sealed check uses both quotations. The regression rows of the abstract are quoted from Table 4 ("Gender (male) -0.952 (-1.659 to 0.245) 0.0084") and Table 5 ("A-Beta -0.005 (-0.008 to 0.002) 0.0046"). The Results text states that sleep dysfunction and daytime sleepiness "were the only NMS symptoms with the score of 2 or more in more than 10% of PD participants at baseline."

The abstract values were compared by hand with the tables at printed precision. MDS-UPDRS Part I means of 5.6 (4.1) and 7.7 (5.0) in PD, and 2.9 (3.0) to 3.2 (3.0) in HC, agree with Table 2. The HC change p of 0.38 agrees with the printed 0.3817. The PIGD association (p 0.007) agrees with the printed 0.0071, and the age association (p 0.008) with the printed 0.0078. No kernel mode compares text means with table means, so these agreements are not sealed checks.

## Deterministic Forensic Verification

Percentage and count checks. All count-and-percentage blocks in Tables 1 to 3 were recomputed. There are 533 percentage cells: 47 in Table 1, 444 in Table 2 (390 in the 13 item blocks and 54 in the three subdomain threshold blocks) and 42 in Table 3. Each percentage was tested against its block's own category sum, or against the printed column n where the block's denominator is printed, and rounded half-up to the printed decimal. 532 of the 533 cells reproduce. One cell fails. The healthy-control race count of 182 of 196 is 92.857 percent, which rounds to 92.9 at one decimal, while the table prints 92.7. This is sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY (check chk-01, tier 2). The other counts in the same column (9, 1 and 4, with percentages 4.6, 0.5 and 2.0) reproduce on the column total of 196. The PD race column also reproduces on its total of 423 (391, 6, 8 and 18 with no missing).

Sealed checks. One check is sealed. It is a contingency check on the HC race column with the column total 196, its four counts and its four printed percentages. The kernel verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY. The required falsification fields (table footnotes checked and the missing-data footnote quotation) were completed in proof.json.

Regression checks. Tables 4 and 5 contain 62 estimate-interval-p rows (32 in Table 4, 30 in Table 5). The repository kernel needs a standard error or a t statistic to test a CI against a p value, and neither is printed. The binding gate also requires every numeric input to match a printed token, so a standard error derived from the interval cannot be bound. No regression check could therefore be sealed. For transparency, all 62 rows were also tested outside the kernel in two ways: whether the estimate is the midpoint of its interval, and whether the printed p fits the estimate and interval when each value is moved by half a unit in its last printed place. Eight rows fail both tests, or fail the midpoint test with a p far below what the interval allows. They are listed below as unsealed discrepancies.

- Table 4, univariate gender (male): -0.828 (-1.644 to 0.013), p 0.0465. Midpoint -0.8155.
- Table 4, multivariable gender (male): -0.952 (-1.659 to 0.245), p 0.0084. Midpoint -0.7070.
- Table 4, univariate Hoehn and Yahr (stage 1): -1.002 (-1.780 to 0.223), p 0.0118. Midpoint -0.7785.
- Table 4, univariate TD/non-TD classification: -1.382 (-2.228 to 0.536), p 0.0014. Midpoint -0.8460.
- Table 4, univariate modified Schwab and England scale: -0.209 (-0.273 to 0.146), p below 0.0001. Midpoint -0.0635.
- Table 5, univariate ipsilateral putamen: -1.298 (-2.381 to 0.215), p 0.0189. Midpoint -1.0830.
- Table 5, univariate A-Beta 1-42: -0.005 (-0.009 to 0.002), p 0.0024. Midpoint -0.0035.
- Table 5, multivariable A-Beta 1-42: -0.005 (-0.008 to 0.002), p 0.0046. Midpoint -0.0030.

In all eight, the printed interval includes zero while the printed p is below 0.05. The other 54 rows show no discrepancy. Seven of them (Table 4 ethnicity, race and multivariable PIGD; Table 5 education, ethnicity, PIGD and contralateral putamen) miss by less than 0.001 in p if the intervals are assumed to use the normal value 1.96, but all seven fit a t distribution with about 400 residual degrees of freedom, which suits a sample of 423. The paper does not print the degrees of freedom, so these are not discrepancies.

Count-sum and text items, not sealed. In Table 2, the PD year-2 dopamine dysregulation block sums to 375 while its sibling blocks sum to 376. In the HC year-1 column, the pain block and the urinary block each sum to 184 against a header of 185. The paper does not state how unanswered items enter these totals, so the shortfalls are not deterministic. Each block's printed percentages reproduce on its own sum. At PD year 1, the Part I missing count is 3, while the cognitive, sleep and autonomic subdomains each print 7 missing. The PD year-1 Part I mean of 6.78 cannot be reproduced from the item distributions, which give 2657 over 391 respondents, or 6.80. The Results sentence on the 10 percent threshold is contradicted by Table 2: at baseline, pain and other sensations (53 of 422, 12.6 percent), urinary problems (50, 11.8 percent) and fatigue (47, 11.1 percent) also exceed 10 percent. No kernel mode tests this type of statement, so it is reported here without a sealed check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed race check, the counterfactual uses only printed numbers. The count 182 over the column total 196 gives 92.857 percent, which rounds to 92.9 at one decimal. For the printed 92.7 to hold, the denominator would have to be about 196.3 or the count about 181.7. Neither is an integer that fits the column, so the printed percentage cannot come from this column at any whole-number count. The column total of 196 is printed in the header and equals the sum of its four printed counts (182, 9, 1 and 4), with no missing entries in that column.

For the unsealed regression rows, the diagram shows the computation. The printed two-sided p gives a z value, the printed estimate divided by that z gives an implied standard error, and the implied symmetric interval is the estimate plus or minus 1.96 of that error. For Table 4 multivariable gender, the implied standard error is 0.3612 and the implied symmetric interval is -1.660 to -0.244, against the printed -1.659 to 0.245. The printed lower limit and the magnitude of the printed upper limit agree with this interval only if the upper limit carries a minus sign. For Table 5 A-Beta (multivariable), the implied standard error is 0.0018 and the implied symmetric interval is -0.008 to -0.002, against the printed -0.008 to 0.002. These implied values are derived by calculation and were not read from a figure. They are shown as the likely explanation of the pattern, but they are not sealed as a finding.

## Falsification Checks & Alternative Explanations

For the sealed race check, the alternative explanations were a different denominator, a missing-data exclusion, and a transcription error in the count. No integer denominator between 182 and 200 produces 92.7 within half a unit at one decimal. The control column sums to 196 with no missing entries, and the Table 1 footnote (report generated on data submitted as of 4 January 2016) states no race-specific exclusion. The alternatives that remain are a transcription error in the printed percentage or in the count, and the paper itself does not say which. The paper does not state a missing-data rule for race, so the finding is deterministic only at the level of the printed numbers.

For the regression rows, the methods quotation ("Linear models were used to examine the univariate and multivariable relationships between baseline demographic, clinical and biological predictors and either baseline NMS score or 2 year change in NMS score.") describes ordinary linear models, whose intervals are symmetric about the estimate. An asymmetric printed interval is therefore not explained by the stated method. The table footnotes do not describe a different interval method or a rounding convention. The alternative that the interval is correct and the p value is misprinted is not excluded, and neither is the alternative that the estimate is misprinted. The abstract relies on the printed p values for its headline associations, so either reading would require a correction to the abstract or to the table.

## Limitations & Scope of Verdict

The audit is limited to the printed tables, the abstract and Results text in the cached JATS XML. The supplementary statistical methods, the LEDD table and the full PPMI dataset were not retrieved. The regression kernel could not test the eight discrepancies listed above because the paper prints no standard error or t statistic. Those discrepancies are therefore unsealed, and the sealed verdict does not cover them. The abstract associations for female sex (p 0.008) and lower Abeta 1-42 (p 0.005) rest on rows that are among the unsealed discrepancies. The sealed finding does not affect any headline claim, so the headline impact is recorded as does_not_affect_headline.

The verdict is FINDING_CONFIRMED with one sealed finding. Severity tier 2 (table arithmetic) is assigned because the sealed error is a single percentage that does not match its count and column total. The report makes no statement about the biology, the clinical relevance of the associations, or the conduct of the study.
