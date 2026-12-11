# Audit Report: Listening to mom in the neonatal intensive care unit: a randomized trial of increased maternal speech exposure on white matter connectivity in infants born preterm.

- Work ID: `clin-pmc12558918`
- Track: `clinical-trials`
- DOI: `10.3389/fnhum.2025.1673471`
- PMCID: `PMC12558918`
- Journal: Frontiers in human neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc12558918` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12558918&retmode=xml` (SHA-256: `02b427eae8e6ba27db048b62cd251a3485e8f151946c948edb9f00f351544c6e`)
- `ctgov_nct02847689` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02847689` (SHA-256: `849032b57f12ce0dbdb691f529320a568f6cdfb6790db8fec74e26398ad7f0fc`)

The target is a single-site, parallel-group randomized trial in a neonatal intensive care unit. Infants born preterm were randomized to overnight recordings of maternal speech (treatment) or to a sham setup with no playback (control). The primary outcome is white matter mean diffusivity (MD) in the left and right arcuate fasciculus at near-term-equivalent age. The registry record NCT02847689 lists the same primary outcome, a registry enrollment of 46 with status ACTUAL, and a start in July 2016. The article reports two tables and three figures. No figure image was read in this audit; the three figures were not used as a source of values.

## Audited Claims & Verbatim Quotes

The Results state that "Between September 2016 and May 2019, a total of 46 neonates born very preterm were consented and randomized to either the treatment group ( n = 21) or control (n = 25) groups". Table 1 reports the initial randomized sample with a header of "n = 20" for treatment and "n = 23" for control. Table 1 also prints the male count as "Male (%) 12 (60.0%) 11 (47.8%) 0.03", antenatal corticosteroids as "Antenatal corticosteroids (%) 18 (90.0%) 20 (87.0%) 0.01", voice recording as "Voice recording in English (%) 16 (80.0%) 17 (73.9%) 0.22", and pre-discharge MRI as "Pre-discharge MRI collected (%) 19 (95.0%) 20 (87.0%) 0.82".

The Results further state that "Table 1 reports clinical safety monitoring metrics, revealing no significant differences" between groups, and the Results report 33 neonates with diffusion MRI (19 treatment, 14 control). The text also states that a sensitivity analysis excluded "three infants (2 controls, 1 treatment)" with mild punctate white matter injury.

The primary mixed-model result is printed in Table 2 as a left arcuate scan 1 coefficient of "-0.11 (0.04)" with "t -3.11**", and the Methods state a planned power of 0.94 for 21 per group and d = 1.0.

## Deterministic Forensic Verification

Four contingency checks on Table 1 reproduced their printed percentages and margins. For the male row, 12 of 20 is 60.0% and 11 of 23 is 47.83%, matching the printed values at one decimal. For antenatal corticosteroids, 18 of 20 is 90.0% and 20 of 23 is 86.96%, matching 90.0% and 87.0%. For English voice recording, 16 of 20 is 80.0% and 17 of 23 is 73.91%, matching 80.0% and 73.9%. For pre-discharge MRI, 19 of 20 is 95.0% and 20 of 23 is 86.96%, matching 95.0% and 87.0%. Each check uses the printed group sizes 20 and 23 as row totals. Counts are integers, so the percentages carry no rounding bound beyond the one-decimal print. The complementary counts in each table are derived as group size minus the printed count.

The Table 1 X2 column was also recomputed. Uncorrected chi-square statistics are 0.222 for voice recording and 0.820 for pre-discharge MRI, matching the printed 0.22 and 0.82. The printed values for male (0.03) and antenatal corticosteroids (0.01) do not match the uncorrected chi-square values of 0.637 and 0.096. The white matter injury row, with 1 of 19 scans and 3 of 20 scans, gives chi-square 1.004 against a printed 0.82; the printed 0.82 is identical to the pre-discharge MRI value. These three mismatches are not counted as checks.

The Table 1 t column was recomputed from printed means, standard deviations and group sizes with Welch t-tests. The magnitudes of all thirteen continuous rows lie within their rounding bounds, computed by varying each printed mean and standard deviation by half a unit in its last printed place. The printed signs run opposite to the treatment-minus-control difference, so the column appears to use control-minus-treatment ordering; the article does not state this.

The registered primary outcome in NCT02847689 is "White matter mean diffusivity", which matches the article's primary outcome. The registry enrollment of 46 matches the randomized total in the Results text, not the Table 1 total of 43.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four percentage checks: printed group counts and sizes give the computed percentage, which is compared with the printed value at one decimal. Under the printed sizes 20 and 23, the Table 1 counts 21 and 25 from the Results text would give different percentages; for example, 12 of 21 is 57.1%, not 60.0%, so the printed male percentage is consistent with the group size 20 and not with 21.

Planning power was recomputed for a two-sample t-test with 21 per group and d = 1.0. Under two-sided alpha 0.05 the power is 0.885 (0.8853 at four decimals); the printed 0.94 is reproduced only under a one-sided test (0.9382). The analyzed sample of 19 and 14 gives 0.785 under two-sided alpha 0.05, which rounds to the printed 0.8 at one decimal.

The sensitivity analysis excluded three infants with punctate white matter injury, described as two controls and one treatment infant. Table 1 prints three control infants with injury out of 20 control scans and one treatment infant out of 19 treatment scans, a percentage that computes to 5.3% rather than the printed 5.2% at one decimal.

Table 2 cannot be fully recomputed because degrees of freedom and standard errors are not printed consistently. The parenthetical values in the coefficient column include negative numbers in several rows, which cannot be standard errors. For the scan 2 left arcuate row, the coefficient -0.12 divided by the printed t of -3.04 gives a standard error of about 0.039, consistent with the printed 0.04 apart from its sign. The treatment and control means in Table 2 differ by the printed coefficient in every row, within the rounding of the printed means.

## Falsification Checks & Alternative Explanations

The primary-outcome registry match and the registry enrollment of 46 support the stated design. The Table 1 counts of 20 and 23 are the only printed group sizes that sum to 43. The results text and registry use 46. The most direct explanation is that Table 1 describes a subset of the randomized sample, but the text describes Table 1 as the initial randomized sample, and no exclusion between randomization and Table 1 is reported. This discrepancy is not counted as a defect because the cause cannot be determined from the article.

The X2 column mismatches (male, antenatal corticosteroids, and white matter injury) and the duplicated 0.82 value are not counted. Their cause could be a transcription error, a different denominator, or a different test; none can be confirmed from the article. The white matter injury percentage of 5.2% and the sensitivity exclusion of two control infants rather than three are recorded as unresolved.

The planning power of 0.94 matches a one-sided test, while the article does not state whether its analyses are one- or two-sided. This is recorded as an unresolved description, not a defect in the reported results.

Figure 1 (the CONSORT diagram) was not examined, so the flow of participants from 46 to 33 was checked only against the text and Table 1.

## Limitations & Scope of Verdict

The verdict covers four contingency checks on Table 1 percentages and margins. It does not reproduce the mixed-model results in Table 2, because degrees of freedom and standard errors are not consistently printed. The verdict does not cover the figures, the supplementary tables, or the MRI processing described as supplementary material, none of which were available in the cache. The raw data are not public. The sample sizes in Table 1 are inconsistent with the Results text and the registry, and this is the main unresolved item. The X2 column mismatches and the planning-power description are reported for review. Under the criteria applied, the Table 1 percentage checks are substantive and verified; the discrepancies listed above are reported for review and are not treated as defects in the primary outcome.
