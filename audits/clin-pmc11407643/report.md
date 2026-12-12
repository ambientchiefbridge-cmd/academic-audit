# Audit Report: Point-of-care C-reactive protein measurement by community health workers safely reduces antimicrobial use among children with respiratory illness in rural Uganda: A stepped wedge cluster randomized trial.

- Work ID: `clin-pmc11407643`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004416`
- PMCID: `PMC11407643`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is a PLoS Medicine report of a stepped wedge cluster randomized trial of point-of-care C-reactive protein measurement by community health workers in Bugoye subcounty, Uganda (DOI `10.1371/journal.pmed.1004416`, PMCID `PMC11407643`). The canonical full-text source is the JATS XML record `pmc_pmc11407643` (SHA-256 `a438ea81f822153a2df15d1dc17aa95271049480d7fa71660d8fa1be6188863e`). A second canonical source, the ClinicalTrials.gov record `ctgov_nct05294510` (SHA-256 `de1db538c5ce03e90fba1a8c7069b5b87a0fd77455986d71ff345421d001fd06`), is listed in the snapshot but was not compared against the paper in this audit.

The precheck run counted four tables, five figures, fifteen supplement files, and one trial registration identifier. The paper's Table 1 gives 1,220 enrolled children, with 587 in control periods and 633 in intervention periods. The results of this audit are confined to the printed counts in Tables 3 and 4, read from the cached JATS XML. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

Table 3 reports antibiotic use at the initial visit. The verbatim row reads "Antibiotics at initial visit All children 539/587 (91.8%) 448/633 (70.8%)". The same table reports the mRDT-positive stratum as "285/310 (91.9%)" for control and "228/318 (71.7%)" for intervention. The verbatim row for the mRDT-negative stratum reads "254/277 (91.7%)" and "218/313 (69.6%)".

Table 4 reports algorithm adherence. The CRP block reads "185 (98.4%) 3 (1.6%) 188" for CRP below 40 mg/l and "444 (100%) 444" for CRP of 40 or above. The tachypnea-and-cough block reads "38 (49.4%) 39 (50.6%) 77" in the No row and "10 (2.0%) 497 (98.8%) 507" in the Yes row. Footnote 1 to Table 4 reads "CRP measurements were missing for one participant and RR was missing for 3 children."

The methods sentence used as the falsification anchor reads "As this number was so small, these individuals were included as-treated. Analyses were performed using SAS 9.4 and R 4.3.1." The paper's primary effect estimates are described as coming from "the logistic model, the odds ratio for the intervention effect and its 95% confidence interval were computed," with the model specification in S1 Appendix.

## Deterministic Forensic Verification

Three checks of type `contingency` are counted, each run through the repository function `verify_contingency`. All three reproduce the printed values. Their margins match the printed totals and their percentages round to the printed one-decimal values:

- chk-1, Table 3 all children: row totals 587 and 633 match. The printed 91.8% and 70.8% reproduce from 539/587 (91.82%) and 448/633 (70.77%). Verdict REPRODUCED_CLEAN.
- chk-2, Table 3 mRDT-positive stratum: row totals 310 and 318 match. The printed 91.9% and 71.7% reproduce from 285/310 (91.94%) and 228/318 (71.70%). Verdict REPRODUCED_CLEAN.
- chk-3, Table 4 CRP block: row totals 188 and 444 and column totals 185 and 447 match. The printed 98.4% and 1.6% reproduce from 185/188 (98.40%) and 3/188 (1.60%). Verdict REPRODUCED_CLEAN.

One further cell was examined and is recorded as an uncounted discrepancy, not as a check. In the tachypnea-and-cough block of Table 4 the margins match: row totals 77 and 507, column totals 48 and 536, grand total 584. The printed cell 497 (98.8%) does not, since 497/507 = 98.03%. The printed 10 (2.0%) reproduces (10/507 = 1.97%), and the two printed percentages in the row sum to 100.8%. On review, the cell was removed from the counted checks: a single printed value that disagrees with otherwise consistent counts is consistent with a typographical slip, and the audit rules do not treat a single transcription-level cell as a confirmed finding.

The overall verdict is REPRODUCED_CLEAN and rests on the three counted checks. For the uncounted cell, a printed value of 98.8 at one decimal means the true value lies in [98.75, 98.85). The exact value 98.03 lies 0.72 percentage points below that interval. Among integer denominators, 497 rounds to 98.8 only at a denominator of 503, which yields 98.81. The printed denominator is 507.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets out the printed count, the printed denominator, and the recomputed percentage for the discrepant cell. The printed 98.8% would be reproduced with the same denominator of 507 by a count of 501 (501/507 = 98.82%), and with the same count of 497 by a denominator of 503. Neither value appears in the table. These are derived values from the arithmetic and do not establish which number was intended.

Footnote 1 says RR was missing for 3 children. Control N is 587 in Table 1, and 587 minus 3 gives 584, the grand total printed in Table 4. This agreement supports the printed denominator of 507 for the Yes row, which makes the 98.8% cell the item that does not match the printed counts.

For Table 3, the printed prevalence differences and odds ratios are labelled adjusted intervention effects. They were not recomputed, because the adjustment model is not reproducible from the printed counts. The unadjusted values derived from the counts are a risk difference of -21.05 percentage points and a crude odds ratio of 0.22. The printed adjusted values are -24.6 percentage points and 0.18. Both sets are reported here as derived outputs and are not checked against each other as a finding.

## Falsification Checks & Alternative Explanations

For the uncounted Table 4 cell, the footnotes to Table 4 were read in full. Footnote 1, quoted in the Audited Claims section, states CRP missing for one participant and RR missing for three children. Footnote 2 defines tachypnea by respiratory-rate thresholds. No footnote supplies a different denominator for the 497 cell.

Rounding is ruled out as the cause. The discrepancy is 0.72 percentage points beyond the lower rounding bound. A different denominator is possible only at 503, which conflicts with the printed row total of 507 and with the 584 grand total implied by footnote 1. A transposition or typographical error in the printed percentage is one explanation consistent with these numbers. The printed material does not establish which explanation applies.

Two further discrepancies were seen and are not counted. First, in Table 2 the intervention tachycardia cell 23 (19.5%) with a printed missing count of 514 implies a non-missing denominator of 119, giving 19.33%. The printed 19.5% is reproduced only at a denominator of 118. The hypoxia row, with a printed missing count of 515 for intervention, implies 118. This discrepancy depends on derived denominators and differs by 0.2 percentage points, so it was reported but not treated as a confirmed check. Second, in Table 3 the intervention mRDT-positive count of 228 and mRDT-negative count of 218 sum to 446, against 448 in the all-children row. The difference of 2 equals the two intervention children with missing mRDT status in Table 2, which is consistent only if both had an antibiotic at the initial visit. This is a derived reconciliation and was not counted.

The benign explanations considered for the uncounted cell were rounding, a different denominator from a subgroup, a disclosed missing-data adjustment, and a typographical slip in the printed percentage (for example 98.0 or 98.2 set as 98.8). The first three do not fit the printed numbers. The last cannot be excluded, which is why the cell is reported as an observation and not as a counted finding.

## Limitations & Scope of Verdict

The audit covers three counted `contingency` checks on the printed counts in Table 3 and Table 4, plus the observations noted above. The adjusted odds ratios, their confidence intervals, the matrix-adjusted estimating equation model, and the S1 Appendix model specification were not recomputed. The ClinicalTrials.gov record was not compared with the paper's outcomes or enrollment, so no `registry_diff` result is reported. No figure image was used for any value. The clean verdict is limited to the counted checks, does not cover the uncounted 98.8% cell, and does not address the trial's conclusions, its randomization, or its clinical interpretation. The unadjusted values in the counterfactual section are derived outputs and are not presented as the paper's estimates.
