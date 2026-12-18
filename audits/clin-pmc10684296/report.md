# Audit Report: Effectiveness of icosapent ethyl on first and total cardiovascular events in patients with metabolic syndrome, but without diabetes: REDUCE-IT MetSyn.

- Work ID: `clin-pmc10684296`
- Track: `clinical-trials`
- DOI: `10.1093/ehjopen/oead114`
- PMCID: `PMC10684296`
- Journal: European heart journal open

## Target Work & Canonical Source Anchors

- `pmc_pmc10684296` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10684296&retmode=xml` (SHA-256: `7542281cdbc1a8a307eb30ecce2f09d4e039fccf7519f752e0ef3b2a00e54d3d`)
- `ctgov_nct01492361` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01492361` (SHA-256: `f3a90cb09d82887f31776b06e3be42f1f78a7acf6ab6baaffcf69dd84a28ffd6`)

The target is a secondary analysis of the REDUCE-IT trial restricted to 2,866 randomized patients with metabolic syndrome and no diabetes (icosapent ethyl n = 1,453; placebo n = 1,413). The audit uses the JATS full text cached from PMC. Only Table 1 (baseline characteristics) and Table 2 (baseline medications) were examined, because they are the only printed tables that contain counts and percentages. The primary trial record is the ClinicalTrials.gov entry NCT01492361, which was retrieved as a canonical source but was not used for any numeric check in this bundle.

## Audited Claims & Verbatim Quotes

The methods section states the test used for the baseline comparisons: "Baseline characteristics were examined between treatment groups with categorical and continuous variables compared using the χ 2 test and Wilcoxon rank-sum test, respectively." The tables carry the printed counts, percentages, and P-values that the checks below recompute.

Table 1 (`oead114-T1`) prints, for the sex row, "Male 1169 (80.5) 1128 (79.8) 2297 (80.1)" and "Female 284 (19.5) 285 (20.2) 569 (19.9)", with the P-value 0.68 on the header line. Table 1 prints the age-group row as "<65 years 857 (59.0) 813 (57.5) 1670 (58.3)" and "≥65 years 596 (41.0) 600 (42.5) 1196 (41.7)", with P-value 0.43. The cardiovascular risk category prints "Secondary prevention cohort 1449 (99.7) 1411 (99.9) 2860 (99.8)" and "Primary prevention cohort 4 (0.3) 2 (0.1) 6 (0.2)", with P-value 0.43. The hypertension row prints "Yes 1174 (80.8) 1177 (83.3) 2351 (82.0)" and "No 279 (19.2) 236 (16.7) 515 (18.0)", with P-value 0.08.

Table 2 (`oead114-T2`) prints "1 antiplatelet 900 (61.9) 876 (62.0) 1776 (62.0)" and "≥2 antiplatelets 415 (28.6) 391 (27.7) 806 (28.1)", under the antiplatelet line "Antiplatelet 1315 (90.5) 1267 (89.7) 2582 (90.1)". The verbatim quotes for each check are stored in the `source_locator` fields of `proof.json` and were produced with `desk.py quote`.

## Deterministic Forensic Verification

Five contingency checks were sealed as substantive. Each check uses the printed arm counts as the table, the printed row and column totals as reported comparators, and the printed percentages with their arm or overall denominators (1,453 icosapent, 1,413 placebo, 2,866 overall). Where the paper prints a P-value for the row, the chi-square statistic was computed without continuity correction, which the kernel labels `chi2_uncorrected`.

Rows run: 7. Rows sealed: 5. The seven rows run were sex, age group, cardiovascular risk category, hypertension, impaired fasting glucose, race, and the antiplatelet split in Table 2. Impaired fasting glucose and race were run and did not seal (see the list below). Waist circumference and HDL-C were not run as checks because their printed fractions use sex-stratum denominators that are not partitions of the randomized arms. The statin-intensity block in Table 2 was not run as a check because its percentages reproduce only against the full arm denominators, not against the statin-treated subtotal (see below).

Sealed results, with the kernel output for each:

- chk-1 (sex, `contingency`): row totals 2,297 and 569 and column totals 1,453 and 1,413 reconcile; all six printed percentages reproduce; recomputed chi-square P = 0.6754, printed 0.68. Clean.
- chk-2 (age group, `contingency`): row totals 1,670 and 1,196 and column totals reconcile; all six percentages reproduce; recomputed P = 0.4331, printed 0.43. Clean.
- chk-3 (cardiovascular risk category, `contingency`): row totals 2,860 and 6 and column totals reconcile; all six percentages reproduce; recomputed P = 0.4335, printed 0.43. Clean. The expected cell counts in the primary-prevention row are small (about 3 expected under the null), so the uncorrected chi-square is a weak comparator here; the match is recorded as printed and is not a finding.
- chk-4 (hypertension, `contingency`): row totals 2,351 and 515 and column totals reconcile; all six percentages reproduce; recomputed P = 0.0814, printed 0.08. Clean.
- chk-5 (antiplatelet, 1 versus two or more agents, `contingency`): the two rows partition antiplatelet users, with column totals 1,315 and 1,267 matching the printed antiplatelet line; all four reported percentages reproduce against the arm denominators. No P-value is printed for this split, so none was tested.

Rounding bounds. Each printed percentage was recomputed as count divided by denominator. A printed value to one decimal reproduces when the exact quotient lies in the half-open interval from the printed value minus 0.05 to the printed value plus 0.05. The exact quotients were computed for every cell. The closest cells to an interval edge are: sex, icosapent, male 1,169/1,453 = 80.4542 (0.0042 from the 80.45 edge) and female 284/1,453 = 19.5458 (0.0042 from the 19.55 edge); sex, overall, male 2,297/2,866 = 80.1465 (0.0035 from the 80.15 edge) and female 569/2,866 = 19.8535 (0.0035 from the 19.85 edge); cardiovascular risk, placebo, secondary 1,411/1,413 = 99.8585 (0.0085 from the 99.85 edge) and primary 2/1,413 = 0.1415 (0.0085 from the 0.15 edge); and antiplatelet, one agent, icosapent 900/1,453 = 61.9408 (0.0092 from the 61.95 edge). All of these reproduce; none is a discrepancy.

Rows run but not sealed, and the sibling rows of the same tables:

- Impaired fasting glucose (Table 1): the icosapent column sums to 819 + 633 = 1,452, one below the printed denominator of 1,453. The placebo column sums to 1,413 and the overall column to 1,658 + 1,207 = 2,865, one below 2,866. The printed percentages reproduce against denominators of 1,452 and 2,865, so the mismatch disappears under an undisclosed one-participant exclusion. It is recorded here and not counted. The printed P = 0.11 reproduces under uncorrected chi-square on the arm counts (recomputed 0.1072), but that row does not reconcile, so the P-value is not counted either.
- Race (Table 1): White, Black, and Asian rows sum to 1,433 (icosapent), 1,396 (placebo), and 2,829 (overall), against printed denominators of 1,453, 1,413, and 2,866. The table prints no other or unknown category, and the paper does not state that the three categories are exhaustive, so the rows are not treated as a partition. Recorded here and not counted.

Other printed values not counted. In Table 2, the statin-intensity rows (low 39, moderate 889, high 522 for icosapent) sum to 1,450, which equals the printed statin count. The printed percentages (2.7, 61.2, 35.9) reproduce against 1,453 and do not reproduce against the statin-treated subtotal of 1,450 (which would give 61.3 and 36.0). The denominator is not stated in the paper, so this row is not counted. The ACE-inhibitor or ARB row (1,070 icosapent) is smaller than the sum of its two components (752 + 328 = 1,080), which is consistent with patients taking both drug classes and is not a partition, so no conservation check was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the chain from the cached JATS table to the five sealed checks. No counterfactual value is asserted. The only sensitivity analysis is the rounding bound described above: a printed one-decimal percentage is consistent with any count whose exact quotient falls within 0.05 points of it. For the two rows in the impaired-fasting-glucose block, changing the icosapent denominator from 1,453 to 1,452 would make the printed percentages reproduce, but no value was asserted for the true denominator and the paper does not state one.

## Falsification Checks & Alternative Explanations

Each sealed check carries the `methods_quote` required for a REPRODUCED_CLEAN verdict. The alternative explanations considered for the two unsealed rows are an undisclosed one-participant missing value in the impaired-fasting-glucose variable and a race category that is not exhaustive in the printed table. Both explanations are consistent with the printed percentages, so neither was treated as a finding. For the sealed rows, the chi-square P-values reproduce under the uncorrected statistic. The Yates-corrected and Fisher variants were not recorded as the matching value because the paper names only the chi-square test. Because the paper names the test, the uncorrected match is the stated comparison and is reported on that basis.

Prior scrutiny. The JATS related-article list links a correction (PMC10907061, type correction-forward). This is recorded in `proof.json` under `prior_scrutiny` as a published correction. The correction content was not retrieved and was not used in any check.

Retrospective registration. The ClinicalTrials.gov record shows a first-submit date 42 days after the start date and a post-completion update more than 30 days after completion. The 42-day gap is below the 90-day retrospective threshold, so it was not counted. The post-completion update is an administrative record change and was not tested.

## Limitations & Scope of Verdict

The audit covers the cached JATS full text and the ClinicalTrials.gov record for one open-access paper. Only two printed tables were available in full text; the supplement was not fetched, so any supplementary baseline table is outside this scope. The Wilcoxon rank-sum P-values for continuous variables cannot be recomputed from the printed medians and interquartile ranges, so they were not tested. The figures were not read, and no value was taken from a figure image. Every number in this report is either printed in the paper or derived from printed values by the arithmetic stated above. The verdict REPRODUCED_CLEAN applies only to the five sealed checks and does not extend to the efficacy analyses, the event counts, or the time-to-event methods, none of which were recomputed. The rows listed as unsealed are recorded for transparency and are not findings.
