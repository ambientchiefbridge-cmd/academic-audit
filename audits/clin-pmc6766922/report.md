# Audit Report: An Acute Randomized Controlled Trial of Noninvasive Peripheral Nerve Stimulation in Essential Tremor.

- Work ID: `clin-pmc6766922`
- Track: `clinical-trials`
- DOI: `10.1111/ner.12930`
- PMCID: `PMC6766922`
- Journal: Neuromodulation : journal of the International Neuromodulation Society

## Target Work & Canonical Source Anchors

- `pmc_pmc6766922` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6766922&retmode=xml` (SHA-256: `092f060373765bcfd03eec5f226d34ae62c6335dc8deb66d4fbe4b6bc72815e8`)
- `ctgov_nct02629614` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02629614` (SHA-256: `4f081172b2abbf79c89c536d9997b25ac22cf5da7012e32b42aec6c38432e738`)

The target is a multisite, single-session, sham-controlled randomized trial of a wrist-worn noninvasive peripheral nerve stimulation device in adults with essential tremor. The text reports 111 screened subjects and 93 randomized, 48 to treatment and 45 to sham. The primary endpoint was the change in the TETRAS Archimedes spiral score, analysed by ANCOVA. Secondary endpoints, including the Bain and Findley ADL tasks, were analysed with two-sample two-tailed t-tests on change scores. The published text describes the primary endpoint as not met. The registry record NCT02629614 was retrieved into the cache, but no registry comparison was run in this audit.

## Audited Claims & Verbatim Quotes

The audit covered the printed baseline table (Table 1), the ADL item table (Table 2) and the ADL secondary-endpoint p values in the Results text. The baseline claim checked is that the overall age is 70.2 plus or minus 10.6 years and that the overall TETRAS total score is 25.3 plus or minus 6.0, with group values of 70.5 (SD 11.2, n = 48) and 69.8 (SD 10.1, n = 45) for age, and 25.8 and 24.8 (SD 6.0 each) for the TETRAS total. The sample sentence used as a methods and sample anchor reads: "Of the 111 subjects who were screened, 93 subjects (mean age 70.2 ± 10.6 years, 45 males) were randomized to receive either treatment". The secondary-endpoint analysis is described as "two-sample, two-tailed t-tests for each individual TETRAS and ADL task".

The text reports that holding a cup of tea improved by 1.03 in treatment versus 0.57 in sham (p = 0.011), and that picking up change improved by 0.53 versus 0.05 (p = 0.002). Table 2 prints these as change means of -1.03 (SEM 0.12) and -0.57 (SEM 0.13) for holding a cup of tea, and -0.53 (SEM 0.11) and -0.05 (SEM 0.10) for picking up change, with 48 treatment and 45 sham subjects.

## Deterministic Forensic Verification

Four checks are recorded. Two are subgroup conservation checks on Table 1 (age and total TETRAS score), using the group means, SDs and sizes and the overall mean and SD, all printed to one decimal. Two are two-tailed t-test p-value recomputations at 91 degrees of freedom (48 plus 45 minus 2) for the ADL tasks holding a cup of tea and picking up change.

Printed values are the Table 1 and Table 2 means, SDs, SEMs, group sizes and the text p values. Derived values are the N-weighted overall means (age 70.161, TETRAS total 25.316), the feasible pooled SD ranges (age 10.579 to 10.681, TETRAS total 5.934 to 6.042), the within-group SDs obtained as SEM multiplied by the square root of n, and the t statistics (holding a cup of tea -2.604, picking up change -3.215) from the pooled standard error of the change difference. Both recomputed p values are 0.0108 and 0.0018, which agree with the printed 0.011 and 0.002 at three decimals. All four checks returned REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two consistency paths. Group means and sizes in Table 1 should reproduce the overall mean, and the pooled SD should fall within the feasible range implied by the group SDs. For the ADL tasks, the two-sample t statistic built from the printed change means and SEMs should reproduce the printed p value. No counterfactual value is asserted, because no defect check was recorded.

Rounding allowance: the one-decimal means and SDs in Table 1 carry a half-unit bound of 0.05, so the weighted mean allowance is 0.1 and the SD tolerance is set by the kernel. Age gives an implied mean of 70.161 against a printed 70.2, a gap of 0.039 within the allowance. TETRAS total gives 25.316 against 25.3, a gap of 0.016, also within the allowance. The t statistics are sensitive to SEM rounding of 0.005 on each SEM; the reported p values are reproduced at the printed precision, so no sensitivity bound changes the verdict.

## Falsification Checks & Alternative Explanations

The alternative that the baseline subgroup values come from different populations is not supported, because the two arms sum to the overall count (48 plus 45 equals 93) and the overall male count (23 plus 22 equals 45). The alternative that the ADL p values come from ANCOVA rather than the stated t-tests is not supported by the text, which states that secondary endpoints used two-sample t-tests on change scores. A single-cell typo cannot explain the age or TETRAS result, since both subgroup means and the overall mean reconcile.

Discrepancies recorded but not counted. The race counts in Table 1 sum to 92 in the overall column (88, 1, 0 and 3, against N = 93) and to 44 in the sham column (41, 1, 0 and 2, against N = 45). The treatment column sums to 48. The printed percentages reproduce against the stated denominators, for example 41 of 45 is 91 percent, and no unreported category is named. The Table 2 baseline SEM for pouring milk (1.16) is out of line with the other baseline SEMs (0.12 to 0.15) and looks like a typographical error. The text gives the sham change for unlocking a door as 0.17, while Table 2 prints 0.16, a difference of 0.01. The printed p = 0.015 for dialing a telephone and p = 0.010 for unlocking a door are recomputed as 0.0177 and 0.0107 from the printed SEMs; neither change flips the significance decision at 0.05, so they are not counted. The Table 2 treatment baseline item means sum to 17.23, while the Table 1 hand subset mean for treatment is 16.7 and the Table 2 subset total is 17.20. This is a gap of about 0.5 that no item-level missingness statement explains, and it is recorded as a question for the authors rather than a defect.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 baseline rows (age and TETRAS total) and two ADL p values, recomputed from printed summary statistics. Individual participant data, the ANCOVA primary analysis and the other secondary endpoint p values were not recomputed, so the verdict does not extend to the primary endpoint result. The sign and magnitude of the sham and treatment effects were not re-derived from raw data. The registry record was cached but not compared with the published outcomes. The Table 2 subset discrepancy and the race count shortfall remain open questions. The verdict is limited to the arithmetic checks listed and carries no view on the device or the clinical conclusions.
