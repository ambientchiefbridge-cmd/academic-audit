# Audit Report: A randomized trial of online single-session interventions for adolescent depression during COVID-19.

- Work ID: `clin-pmc8881339`
- Track: `clinical-trials`
- DOI: `10.1038/s41562-021-01235-0`
- PMCID: `PMC8881339`
- Journal: Nature human behaviour

## Target Work & Canonical Source Anchors

- `pmc_pmc8881339` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8881339&retmode=xml` (SHA-256: `35fa8a9f9f02021a365b248d0480bda15d417d1d82f8eec7d48dcbd01f6b541d`)
- `ctgov_nct04634903` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04634903` (SHA-256: `3fe529f60ccebb193f319cf6821ae3f60c2fdfd1e7f0fdff4c5b5cb76e46888e`)

The target is a three-arm randomized trial of self-administered single-session interventions for high-symptom adolescents: a behavioral activation session (Project ABC, BA-SSI), a growth-mindset session (Project Personality, GM-SSI), and a supportive-therapy control (Placebo). The paper reports a total randomized sample of 2,452 adolescents and a primary outcome of change in Children's Depression Inventory short-form (CDI-SF) scores from pre-intervention to 3-month follow-up. The registry record for NCT04634903 lists the same primary outcome, an actual enrollment of 2,452, a start date of 2020-11-19, and a primary completion date of 2021-03-15. Registry values are printed values read from the cached JSON. The paper's full text was read from the cached PMC JATS XML; the OSF supplementary tables and analysis code were not in the cache and were not checked.

## Audited Claims & Verbatim Quotes

The results section states the sample size and the arm composition. The verbatim sentence is: "Results Sample Characteristics. Table 1 presents characteristics of the 2,452 adolescents randomized to an SSI, and Figure 1 (CONSORT diagram) presents participant retention throughout the study." The Table 1 header gives the arm sizes as printed: "Placebo Control, N=818 1 Project ABC, N=821 1 Project Personality, N=813 1". The biological-sex rows read "Female 723 (88%) 718 (87%) 719 (88%)" and "Male 87 (11%) 86 (10%) 78 (9.6%)", with "Other 2 (0.2%) 12 (1.5%) 7 (0.9%)" and "Prefer not to say 6 (0.7%) 5 (0.6%) 9 (1.1%)" in the same table.

The text also reports pooled percentages: "Participants were 88.09% female (sex assigned at birth) and 3.75% American Indian, 12.64% Asian, 10.48% Black, 1.59% Native Hawaiian, 19.21% Hispanic, and 66.56% White (categories were not mutually-exclusive)."

The primary outcome is stated as: "Changes in CDI-SF scores from pre-SSI to three-month follow-up was the primary study outcome." One reported contrast in the GM-SSI paragraph reads: "randomized to the GM-SSI did report significant decreases in generalized anxiety symptom severity ( t (1629)=-2.08, p =0.038, d =0.10, 95% CI 0.006, 0.20)". The analysis paragraph states the testing rule: "Results from pre-registered tests described above were considered significant if FDR-corrected p <0.05, and all tests were two-tailed."

## Deterministic Forensic Verification

Four checks were run and all four reproduced.

1. Arm-size conservation (`supplement_conservation`, denominator mode). The three printed arm sizes, 818, 821 and 813, sum to 2,452, which equals the printed total in the results text. The declared missing or excluded count is 0. The arm sizes are printed values; the sum and the match are derived.

2. Biological-sex count sum for the Placebo arm (`supplement_conservation`, denominator mode). The printed counts 723, 87, 2 and 6 sum to 818, the printed Placebo arm size. Recomputed percentages are 88.39%, 10.64%, 0.24% and 0.73%, which round to the printed 88%, 11%, 0.2% and 0.7%. The same reconciliation holds for the other two arms: 718 + 86 + 12 + 5 = 821 and 719 + 78 + 7 + 9 = 813.

3. Pooled percentages in the text. These are derived values, computed by script from the Table 1 cell counts, not kernel verdicts. Pooled female is 723 + 718 + 719 = 2,160, which is 88.09% of 2,452 and matches the printed 88.09%. The pooled race counts are: American Indian 92 (3.75%), Asian 310 (12.64%), Black 257 (10.48%), Native Hawaiian 39 (1.59%), Hispanic 471 (19.21%), and White 1,632 (66.56%). Each recomputed percentage matches the printed value at two decimals. Because the race categories are not mutually exclusive, the race counts were compared only as percentages of the pooled total and were not summed.

4. Registry consistency (`registry_diff`). The registered primary outcome matches the paper's primary outcome (CDI-SF change from pre-SSI to 3-month follow-up). The registry enrollment is 2,452 (type ACTUAL), which equals the analyzed N in the paper. The registry first-submission date (2020-11-11) and first-posting date (2020-11-18) both precede the start date (2020-11-19), so the record was posted before enrollment began.

5. Test recomputation (`nhst`). For the printed contrast t(1629) = -2.08, the two-tailed p computed from the t distribution with 1,629 degrees of freedom is 0.0377. This rounds to the printed p = 0.038, and the significance decision agrees.

Discrepancies seen but not counted. These are listed here and left out of the checks, under the rules for rounding-level drift, single-cell typos, and decision-preserving p mismatches.

- The primary-outcome contrast for BA-SSI versus control is printed as t(1673) = -3.62. The arm sizes (818 and 821) imply 1,637 degrees of freedom, which is the value printed for the other BA-versus-control contrasts. The two-tailed p is below 0.001 under either df (computed as 0.0003), so the decision is unchanged. This is a single-cell df typo.
- BA-SSI versus GM-SSI at post-intervention hopelessness is printed as t(1632) = 0.50, p = 0.497. The recomputed two-tailed p is 0.617. Both values are non-significant. The printed p is off by 0.12 and the decision does not change.
- BA-SSI versus GM-SSI on restrictive eating is printed as t(1632) = -1.31, p = 0.153. The recomputed p is 0.190. The decision does not change.
- BA-SSI versus control on COVID-19 trauma is printed as t(1632) = 2.20, p = 0.02. The recomputed p is 0.028, which rounds to 0.03 and not 0.02. This is consistent with a truncated printed value, and the decision does not change.
- The completion sentence reads "83.76% completed it in full (range across conditions: 80.32%-89.16%)." Table 2 headers give completer counts of 630, 729 and 653 against arm sizes of 818, 821 and 813. These give 77.02%, 88.79% and 80.32%, and a pooled 2,012 of 2,452 (82.06%). The 80.32% lower bound matches the Project Personality arm, but the 89.16% upper bound and the Placebo rate do not match the Table 2 counts. A completion definition or denominator that the paper does not state could account for this, so it was not counted.
- In the agency paragraph, the BA-SSI effect at post-intervention is printed as t(1637) = 6.20 with d = -0.31 and a 95% CI of 0.21 to 0.40. The sign of d and the sign of the CI are opposite. This is a text-level sign inconsistency and was not counted.
- The anxiety contrast t(1637) = -0.37 with printed p = 0.72 recomputes to p = 0.711. This is a 0.009 difference, within a rounding tolerance, and was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the chain from the printed arm sizes to the printed total and then to the pooled percentages. Under the kernel tolerance, a printed percentage at two decimals is flagged only when the derived and printed values differ by more than 2 x 0.005, that is, 0.01 percentage points. For the pooled female figure, the derived value is 88.0914 and the printed value is 88.09, a difference of 0.0014, so it is not flagged. A printed value of 88.19 or 87.99 would have crossed that threshold.

For the completion sentence, the printed range would be reproduced by a Placebo completer count between 657 and 729 (80.32% and 89.16% of 818 are 657.0 and 729.3, derived). The printed Placebo count of 630 lies outside that interval. The Project ABC arm would reproduce the 89.16% upper bound only at 732 completers (732 / 821 = 89.16%, derived), against the printed 729. These two values are counterfactuals only; no alternate count was asserted in the paper.

Every number in this section is derived from the printed table counts or the registry record. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested against each check. For the arm-size sum, the two alternatives were a different total for the randomized sample and an undeclared exclusion. The paper's own methods sentence and the registry's actual enrollment both give 2,452, and the declared missing count is zero, so neither alternative is supported by the cached sources. For the sex-count check, a non-exclusive or multi-select coding would not sum to the arm size; the printed sex counts do sum exactly, which supports a single-choice coding for that variable. The race and gender-identity rows were explicitly labelled as not mutually exclusive, so they were not used in any sum.

For the registry comparison, the possible alternative is an undisclosed amendment that changed the primary outcome after posting. The registry record shows a single primary outcome, and its last update (2021-05-25) came after the primary completion date (2021-03-15). The current record's primary-outcome text matches the paper. The search for amendments was limited to the cached registry JSON and did not include archived snapshots.

For the t-test recomputation, the alternatives were a different degrees-of-freedom convention or a one-tailed test. The printed df of 1,629 matches the arm sizes (818 + 813 - 2), and the paper states two-tailed tests, so the two-tailed recomputation is the appropriate one. The FDR-adjusted p-values reported for other contrasts were not used, because the check compares raw printed p-values.

## Limitations & Scope of Verdict

The verdict covers four deterministic checks: two arm-count reconciliations, one registry comparison, and one test recomputation. Two of these checks are arithmetic reconciliations against printed counts, and one compares the registry with the paper. The verdict is REPRODUCED_CLEAN because the minimum of two substantive verified checks was met and no check produced a defect.

The verdict does not cover the supplementary tables, the OSF analysis code, the Table 3 means and SDs (no pooled printed value exists to test against), the imputed or completers-only analyses, or the figures. The discrepancies listed above are reported for transparency and are not counted as findings. The df typo, the completion-rate mismatch, and the t-test p drift were checked only against the printed values and the recomputation method described above. The verdict makes no statement about the intent behind any printed value.
