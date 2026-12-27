# Audit Report: Short-term costs of integrating whole-genome sequencing into primary care and cardiology settings: a pilot randomized trial.

- Work ID: `appl-pmc6151171`
- Track: `applied-econ`
- DOI: `10.1038/gim.2018.35`
- PMCID: `PMC6151171`
- Journal: Genetics in medicine : official journal of the American College of Medical Genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc6151171` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6151171&retmode=xml` (SHA-256: `9e449cc9b451dbf720ac7565e52db30ee7f352ab24b9bab71d73b49dea248886`)
- `ctgov_nct01736566` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01736566` (SHA-256: `1782de8f1dfb7590018ba1547b6ded97c97ff766d0dc0ae5b7d85f09bae86beb`)

The target is a pilot randomized trial (MedSeq Project) with two cohorts: 100 cardiology patients with cardiomyopathy and 100 primary care patients, each randomized to a family history report alone (control) or a family history report plus whole genome sequencing (WGS). The analysed Table 1 counts are 51 and 49 (cardiology control and WGS) and 50 and 50 (primary care). The paper reports six-month cost differences, a micro-costing of WGS, and scenario analyses. Costs are in 2015 US dollars. The article was published in 2018. The supplementary appendices were not retrieved, and the ClinicalTrials.gov record for NCT01736566 was read as cached.

## Audited Claims & Verbatim Quotes

The audit covered the five printed tables (Tables 1 to 5), the abstract, and the Results text that restates table values. Quoted table text is the flattened JATS form. Key quotations are these. Table 1, primary care: "Did not graduate from college 9 (17.6%) 13 (26.5%) 11 (22.0%) 3 (6.0%)" and the footnote "p=0.021 in within-cohort analyses". Table 2, primary care block: "Risk allele † 1 (3%) 0.0 (0.1) 0-1 0 (0%) 0 (0.0) 0". Table 5, primary care block: "Total cost of integrating WGS (base: $5,136)". Table 5, cardiology block: "No secondary findings 9941 13307 3366 (-1042 to 7774) 0.134". The abstract gives the incremental cost as "$5,098 in cardiology settings and $5,073 in primary care settings".

Three claims could not be reconciled with their own table. The Table 2 primary care risk-allele row prints 1 (3%) on a denominator of 50. The Table 5 primary care label prints a base WGS integration cost of $5,136, while the Table 3 primary care WGS total prints 5,222. The Table 5 cardiology row "No secondary findings" prints a control-arm cost of 9,941, while the other eleven cardiology rows that print a control cost show 9,841.

## Deterministic Forensic Verification

Thirteen checks were sealed. Ten reproduce (REPRODUCED_CLEAN) and three fail. Seven checks are contingency checks and six are claim_consistency checks. The 13 entries in the verifier's checks list are 6 REPRODUCED_CLEAN and 1 CONTINGENCY_MARGIN_IMPOSSIBILITY among the contingency checks, and 4 REPRODUCED_CLEAN and 2 CLAIM_CONSISTENCY_MISMATCH among the claim checks.

Percentage checks (contingency). Each printed percentage was tested as the printed count over the column n, using the exact value rounded to the printed decimals. The 94 percentage cells in the sealed contingency checks were run. Table 1 cardiology (17 categorical rows, 34 cells) and primary care (15 rows, 30 cells) reproduce. Table 2 cardiology (five finding rows, 15 cells, plus the VUS* row) and primary care (four rows, 8 cells) reproduce, except for the risk-allele row below. The Table 1 primary care education footnote p = 0.021 was tested against the 2 x 2 counts 11/50 and 39/50 versus 3/50 and 47/50 (derived). The paper does not name the test. The uncorrected Pearson chi-square gives p = 0.0211 (derived), which matches the printed value. Yates (0.0437), Fisher (0.0407) and likelihood-ratio (0.0179) versions do not match. The check therefore records the uncorrected test as the only form that reproduces the printed p.

Matched-value checks (claim_consistency). Six pairs of printed values were tested for equality in the same endpoint, arm, population, adjustment, scale and unit. Four pass: the Table 5 cardiology base integration cost $5,268 against the Table 3 cardiology WGS total 5,268; the abstract $5,098 against the Table 3 cardiology difference 5098; the abstract $5,073 against the Table 3 primary care difference 5073; and the abstract primary care downstream difference $681 against the Table 4 primary care total difference 681. Two fail, as described above: $5,136 against 5,222, and 9,841 against 9,941.

Sealed discrepancies. (1) Table 2, primary care, risk allele: printed 1 (3%), exact 1/50 = 2.00% (derived). (2) Table 5, primary care: printed label $5,136 against 5,222 in Table 3, a gap of 86 (derived). (3) Table 5, cardiology, "No secondary findings": control arm 9,941 against 9,841 in the base case, a gap of 100 (derived).

Not sealed. Each item below is listed with its reason. (a) Table 3 and Table 4 confidence intervals and p values are bootstrap percentiles from a regression with imputation (Statistical Approach). Several intervals are asymmetric about the printed difference, for example cardiology total 5,098 with (5,022 to 5,182). The resamples are not in the bundle, so no deterministic recomputation was possible. (b) Table 3 "Disclosure of results" time (14 and 24 minutes cardiology; 17 and 35 primary care) does not match the text's session lengths (4.6 and 15.3; 11.4 and 30.1 minutes). The table has no unit or footnote definition, so the two may measure different things and were not sealed. (c) The text's "overall time demands decreased by ... 158 minutes per patient per study year" has a different unit and no printed table value. Table 3 prints larger WGS-arm time totals. (d) The randomized total is stated as 200 in the abstract and as 204 by implication from "Two hundred participants attended" plus "Four randomized individuals ... were omitted". These numbers are printed partly as words, so they cannot be bound. (e) The Table 4 visit cost of 1,347 appears in both control arms, with 7.2 and 6.9 visits, and no kernel mode tests it. (f) Three appendix-dependent statements (pre-post changes, subgroup costs, immediately attributable services) could not be checked. (g) The registry lists health care utilization as a primary outcome and does not list costs; registry enrollment is 213 (actual), against 204 randomized implied by the text. No registry_diff check was run.

Explained by rounding. Table 3 component sums differ from printed totals by one unit (cardiology WGS time 427 vs 428; primary care WGS time 369 vs 368; cardiology WGS cost 5,269 vs 5,268). Table 4 rows differ by one unit (cardiology WGS total 8,108 vs 8,109; primary care control 2,988 vs 2,989). Table 5 scenario rows imply a cardiology WGS integration base of 5,266 to 5,267 (derived), within rounding of 5,268. The Sanger confirmation mean "$613" lies between the simple mean (613.5) and the size-weighted mean (613.6) of the printed 603 and 624 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Risk-allele row. A printed 3% of a denominator of 50 would require 1.5 patients (derived). The printed count of 1 gives 2.00%, and a count of 2 gives 4.00% (derived). Under a denominator of 49, the cardiology n, the same count gives 2.04% (derived), so the printed value still fails. A denominator between 29 and 40 would print 3% for one patient (derived), but the paper prints no such denominator for this block; the same block prints 13 (26%) on 50 and 50 (100%) on 50. The dagger footnote confirms the single patient.

Primary care base cost label. If the label read the Table 3 total of 5,222, the gap of 86 would close (derived). The Table 5 scenario rows are internally consistent with a base near 5,225 (derived). That value is 3 above 5,222 and far from 5,136, so the printed label is the value that does not agree with its rows. The primary care scenario results and the Table 3 difference of 5,073 do not use this label.

Cardiology control arm. If the control arm read 9,841, as in the other eleven rows, the printed row difference would be 3,466 (13,307 minus 9,841, derived) rather than 3,366. The bootstrap interval and p = 0.134 were not recomputed. The paper's statement that omitting secondary findings reduced WGS-arm costs by $69 (13,376 minus 13,307, derived) uses the WGS arm only and is unaffected.

## Falsification Checks & Alternative Explanations

Benign alternatives for the percentage failure were tested as described above (denominators 49 and 50, and the range 29 to 40). None removes the mismatch for the printed denominators. For the cost-label failure, no single component of the primary care WGS column (14, 4,000, 624, 204, 116, 75, 6, 183) equals the 86 gap, and the components sum exactly to 5,222 (derived). For the control-arm failure, the printed row difference 3,366 is consistent with its own 9,941 control value. The inconsistency lies between rows. The table footnote states that WGS report costs apply "if applicable", which the paper does not tie to any control-arm cost, so a reporting-dependent control cost is not supported by the paper.

The education p-value was tested under four forms, and only the uncorrected Pearson form reproduces the printed 0.021. The paper's Statistical Approach names regression for costs and Wilcoxon tests for utilization. Neither names a test for this footnote. The match is therefore reported as a match to one form, not as a confirmed test.

The Table 2 primary care leads output paired the "Pathogenic 45 (90)" value with the cardiology denominator 49. The primary care carrier column is on n=50, and 45/50 = 90.0% (derived), so that lead is not a discrepancy.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED for three printed values. Each is a count, percentage or label error with a direct arithmetic conflict inside the paper. None affects the headline conclusions, which concern the cost differences and the downstream differences. Those differences reproduce against the printed tables, but the audit does not verify the underlying cost data, the microcosting inputs, or the regression and bootstrap estimates, since the resamples and the appendices were not retrieved. Intervals and p values for the cost and utilization comparisons are outside the deterministic scope of this audit. The audit covers the main text and the printed tables only. Appendices 6 to 13, the pre-post analyses in the Results text, and the study's statistical code and dataset (described as available on request) were not examined. The verdict does not address the clinical findings, the trial's power, or the generalizability of the cost estimates.
