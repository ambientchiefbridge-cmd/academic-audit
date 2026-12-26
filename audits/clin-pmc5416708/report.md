# Audit Report: Biobehavioral effects of baclofen in anxious alcohol-dependent individuals

- Work ID: `clin-pmc5416708`
- Track: `clinical-trials`
- DOI: `10.1038/tp.2017.71`
- PMCID: `PMC5416708`
- Journal: Translational Psychiatry (2017)

## Target Work & Canonical Source Anchors

- `pmc_pmc5416708` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5416708&retmode=xml` (SHA-256: `94a4d41a2fc187b91652ce4fef7f0f02837297af32509bb89b4a7174d1d031c9`)
- `ctgov_nct01751386` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01751386` (SHA-256: `d0299e5184d1e20d09270f9e4db999e9f66bed2fcdce51f6b1e13f7430b3aaac`)

The paper reports a randomized, double-blind, placebo-controlled laboratory study of baclofen (30 mg per day) in 34 adults with alcohol dependence and high trait anxiety, 18 assigned to baclofen and 16 to placebo. The primary outcome is the total alcohol self-administered in one session. The audit used the cached JATS XML for Table 1, the Results text and the abstract. The ClinicalTrials.gov record was cached but its registered outcomes were not compared with the printed primary outcome. Figures 1 to 4 are image panels that were not analysed, and Supplementary Tables S1 to S6 were not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 reports baseline characteristics by group, with a column for the chi-square statistic (X2), one for the t statistic and one for P. Its header reads "Baclofen (n=18)" and "Placebo (n=16)". The percentage rows and the header n were tested as contingency blocks. Each printed t and P pair was tested with a t-test at df 32, which is N minus 2 from the printed N of 34.

The Results text reports F-tests with Kenward-Roger denominator degrees of freedom. The Methods state: "The study outcomes were analyzed using general linear mixed models in the PROC MIXED procedure". The Results state, for example, "F 1,29.8 =4.48 , P= 0.01" for the feeling-high rating in the self-administration phase, and "F 1,27.1 =3.56, P =0.06" for diastolic blood pressure during priming. The abstract repeats the P of 0.06 as a trend-level increase in diastolic blood pressure. The primary outcome is reported as "F 1,26 =0.09, P =0.76".

## Deterministic Forensic Verification

Rows run, by block:

- Table 1 percentages: 18 cells in four blocks (binary demographics, mood disorders, anxiety disorders, substance use disorders). All 18 reproduce on the printed group n. Printed values come from the table. Derived values are the recomputed percentages. Ties at 6.25 are accepted under either half-up or half-even rounding, and the kernel accepts either per cell. Four blocks were sealed as four contingency checks (chk-1 to chk-4), each REPRODUCED_CLEAN.
- Table 1 mean and SD: one two-decimal mean, the placebo heavy drinking days mean of 51.73 (SD 25.02) at n=16. Other means are printed at one decimal and were not tested, because GRIM is not substantive at one decimal.
- Table 1 t statistics: 17 rows. One row fails (heavy drinking days, chk-10). The other 16 were recomputed at df 32, and each printed P falls within the rounding range of its printed t. Two rows sit at the edge of that range: BMI (t 1.39, range 0.1726 to 0.1756, printed P 0.18 needs 0.175 or above) and FTND (t -0.61, range 0.5429 to 0.5494, printed P 0.54). These 16 rows were not sealed as kernel checks.
- Table 1 chi-square column: 9 values (X2 with P). The Methods name an "Independent samples t-test and χ2-test" for baseline comparisons. Recomputed at 1 df, eight of the nine P values reproduce (derived). The race row does not: X2 0.93 with printed P 0.63 gives 0.335 at 1 df and 0.628 at 2 df. A test over three race categories would explain it, but the table prints one race row and states no df, so the row is inconclusive and not sealed.
- Table 1 FTND row: the baclofen mean (3.5) is above the placebo mean (2.7), but the printed t is negative (-0.61). The size of t would fit a comparison of smokers only (about 0.58, derived). The table does not state the subset or the sign convention, so this is reported and not sealed.
- Results F-tests: 11 printed F statistics. Eight were sealed as REPRODUCED_CLEAN (chk-9 and chk-11 to chk-17). Three were sealed as failing (chk-6, chk-7, chk-8).

Failing checks, all sealed as findings:

1. Placebo heavy drinking days mean 51.73 (SD 25.02), n=16 (chk-5, ARITHMETIC_IMPOSSIBILITY). Whole-day counts summed over 16 participants give totals of 827 or 828, which means of 51.6875 (51.69 at two decimals) or 51.75. The printed mean 51.73 requires a total of 827.68, which is not an integer. Among whole-number totals for n from 1 to 59, a mean that prints as 51.73 occurs at n = 11, 15, 22, 26, 30, 33, 37, 40, 41, 44, 45, 48, 49, 51, 52, 55, 56 and 59 (for example 569/11 = 51.727 and 776/15 = 51.733). The printed n of 16 is not on that list. The placebo percentages in the binary blocks reproduce on n = 16, so the printed mean and the printed n disagree.
2. Heavy drinking days t = 0.45 with printed P = 0.64 at df 32 (chk-10, MINOR_NHST_DRIFT). Recomputed P = 0.656, with range 0.652 to 0.659 over the half-unit of t. Welch's test on the printed means and SDs gives t 0.462, df 31.40, P 0.647. Student's test on the printed means and SDs gives t 0.455 and P 0.652. Under each form, the printed P of 0.64 is not reproduced.
3. Feeling high in the self-administration phase, F(1,29.8) = 4.48, printed P = 0.01 (chk-6, MINOR_NHST_DRIFT). Recomputed P = 0.0428, range 0.0426 to 0.0429. Significance at 0.05 is unchanged.
4. Diastolic BP time by medication interaction, F(1,81.9) = 4.08, printed P = 0.009 (chk-7, MINOR_NHST_DRIFT). Recomputed P = 0.0467, range 0.0465 to 0.0468. Significance at 0.05 is unchanged.
5. Diastolic BP medication effect during priming, F(1,27.1) = 3.56, printed P = 0.06 (chk-8, MINOR_NHST_DRIFT). Recomputed P = 0.0699, range 0.0698 to 0.0701, which rounds to 0.07. The non-significant call is unchanged.

Near-threshold passing rows: the primary-outcome F-test, F(1,26) = 0.09 with printed P 0.76, has recomputed range 0.7604 to 0.7729, so the printed value lies at the lower edge of the range. The contingency and F results otherwise sit well inside their ranges.

Totals: 17 kernel checks were sealed. 12 reproduce (chk-1 to chk-4, chk-9 and chk-11 to chk-17). 5 fail (chk-5, chk-6, chk-7, chk-8, chk-10).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram lists the five failing values with their printed and recomputed P values.

Sensitivity for the heavy-drinking t-test. A P of 0.64 at df 32 corresponds to t = 0.472, not the printed 0.45. The printed t and P cannot both be right under the paper's df. If the printed t were computed on square-root-transformed scores (the Methods say a square-root transform was applied when data were not normally distributed, without naming the variables), the printed t would not match the raw means and SDs. The paper does not state which variables were transformed, so the cause of the discrepancy cannot be confirmed from the paper. The printed P is inconsistent with the printed t under df 32 and under Welch's df, which is what the sealed check tests.

Sensitivity for the placebo mean. Under the paper's stated design (integer day counts, n=16), no value of the mean at two decimals is possible. If the placebo mean used 15 or 11 participants, the printed value would fit (776/15 = 51.733; 569/11 = 51.727). The paper does not report a missing-data count for this variable, so those n values are only implied counts and are not confirmed ones.

Sensitivity for the three F-tests. The mapping from F, numerator df and denominator df to P is fixed. The covariates and the model used for each outcome are not fully reported (the Methods say covariates were evaluated in an initial run), but those choices change the F value itself, not the P that a printed F with printed df implies. The printed P values therefore disagree with the printed F statistics regardless of model. The three discrepancies do not change the significance call the paper makes for each test.

## Falsification Checks & Alternative Explanations

For the heavy-drinking t-test, two alternatives were rerun: Welch's test (df 31.40, P 0.647) and Student's test on the printed means and SDs (t 0.455, P 0.652). Both give P of about 0.65, not 0.64, so the choice of t-test form does not explain the printed value. A square-root transform of the scores would change the t statistic itself and is the one alternative not tested here, because the paper does not state which variables were transformed.

For the F-tests, the alternative that the printed P is one-tailed was considered. A one-tailed P is not defined for an F statistic, which is the square of a t, so the two-tailed value is the only one that applies. The Methods state that significance was set at P < 0.05 (two-tailed) for all analyses. The alternative that the Kenward-Roger df differ from the printed values is excluded for the same reason: the printed df are the ones the paper reports, and the P is computed from them.

For the placebo mean, the alternative that the mean was computed on fewer participants (missing data) was considered. The paper prints n = 16 for the placebo group in the header and does not disclose missing values for this variable, so the alternative is not stated and was not treated as a benign explanation. The footnote on heavy drinking days describes a day-level criterion (four or five drinks on a day), which makes the variable a whole-day count and confirms the integer assumption behind the GRIM test.

For the chi-square column, a Yates correction or a Fisher test was not needed: the uncorrected P values at 1 df match print in eight rows. The race row is the exception described above, and a 2-df test is an unstated but plausible explanation.

## Limitations & Scope of Verdict

The verdict covers Table 1, the Results F-tests and the abstract values that repeat them. It does not cover Figures 1 to 4, which are image panels that were not analysed, or Supplementary Tables S1 to S6, which were not retrieved. The registered outcomes in the ClinicalTrials.gov record were not compared with the printed primary outcome in this audit. The 9 chi-square values in Table 1 are unsealed because the table prints no df, and the race row depends on it. The 16 Table 1 t-tests that reproduce were recomputed by script and are not sealed. All five failing values are arithmetic discrepancies between printed numbers: none changes the significance call the paper makes for any test. The abstract repeats the trend-level diastolic blood pressure P value of 0.06, so the discrepancy in that value also appears in the abstract.
