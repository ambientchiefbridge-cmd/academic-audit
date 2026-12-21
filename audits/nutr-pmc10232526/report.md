# Audit Report: Host-diet-gut microbiome interactions influence human energy balance: a randomized clinical trial.

- Work ID: `nutr-pmc10232526`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-023-38778-x`
- PMCID: `PMC10232526`
- Registration: `NCT02939703`

## Target Work & Canonical Source Anchors

- `pmc_pmc10232526` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10232526&retmode=xml` (cached as `PMC10232526_fullText.xml`)

The target study is a randomized crossover feeding trial comparing a Western Diet (WD) with a Microbiome Enhancer Diet (MBD) in young, weight-stable adults, run in a metabolic ward. The paper states 17 participants per diet for the primary analyses. Table 1 is the only table in the JATS source; it reports baseline characteristics for a total N of 17. The registration record cached by precheck (NCT02939703) lists a study first submission on 2016-09-16, a start date of 2017-06-14, and a primary completion date of 2019-07-20, so the registration precedes the first enrolment. No retraction or correction was flagged by precheck. Precheck found nine supplementary files, which were not read in this run. No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The auditable numerical statements are the categorical counts and percentages in Table 1, and the stated allocation counts in the Methods. The Results report P values from linear mixed models and mean ± SEM endpoints, which cannot be recomputed from the printed summaries alone.

Verbatim table quotes used as source locators, extracted with the desk quote tool:

- Table 1, stool-type rows: "Type 3 3 (17.65) Type 4 14 (82.35)"
- Table 1, total and categorical rows: "Table 1 Baseline characteristics Total N 17 ... Female Sex 8 (47.1) Race Black 11 (64.7) White 5 (29.4) Unknown 1 (5.9) Hispanic/Latino Ethnicity 6 (35.3)"

The methods anchor used for the checks is the Methods sentence "categorical variables are shown as counts and percentages." The partition basis for the stool-type check is the Results sentence "All participants reported normal stool patterns based on the Bristol Stool Scale."

## Deterministic Forensic Verification

Substantive checks run and sealed: 3. Each check reproduces printed counts or percentages from printed counts and the printed total N of 17. The checks are a claim-consistency flow check on the Bristol stool-type counts, and two contingency denominator checks on the race, sex and ethnicity percentages. Derived values are computed from printed numbers; printed values are the paper's.

Check 1, Bristol stool-type counts. The printed counts 3 (Type 3) and 14 (Type 4) sum to 17, which equals the printed Total N. The categories are stated as the normal stool patterns of all participants, so the two categories form a partition of the sample. The printed percentages 17.65 and 82.35 reproduce as 3/17 = 17.647 and 14/17 = 82.353. The count-weighted mean of the scores 3 and 4 is 65/17 = 3.8235, which rounds to the printed 3.8. The sample SEM of the 17 integer scores is 0.0953 under the n-1 convention, which rounds to the printed 0.10; under an n-denominator SD the value would be 0.0925, so the n-1 convention is the one that reproduces the printed SEM.

Check 2, race percentages. The printed counts 11, 5 and 1 over the denominator 17 give 64.706, 29.412 and 5.882 percent, which round to the printed 64.7, 29.4 and 5.9. This check does not sum the race counts, because the paper does not state that the race categories are mutually exclusive.

Check 3, female and Hispanic/Latino percentages. The printed female count 8 over 17 gives 47.059 percent, which rounds to the printed 47.1. The printed Hispanic/Latino count 6 over 17 gives 35.294 percent, which rounds to the printed 35.3. The male count is not printed, so no sex partition is assumed.

Rows that were run but not counted: the race counts sum to 17 (11 + 5 + 1), which equals N. The sum is not used as a conservation check, because the paper does not state that the race categories are mutually exclusive. The Bristol percentages were verified in check 1 and are not re-counted as a separate check. The Methods randomization counts (eight to sequence 1 and nine to sequence 2) sum to 17, but the counts are written as words, so the kernel cannot bind them; this is consistent by hand and is not counted as a check.

Rows that cannot be recomputed deterministically: every P value in the Results (for example the host metabolizable energy comparison, P = 2.73 × 10^-7; fecal COD, P = 2.96 × 10^-7; microbial SCFA, P = 7.25 × 10^-9; sleep metabolic rate, P = 0.16; CTT, P = 0.14; weight change, P = 0.04; fat mass change, P = 0.06). These come from linear mixed models with a participant random effect. A paired-difference standard error depends on the within-participant correlation, and the paper does not print that correlation. The continuous rows of Table 1 (age, BMI, weight, biomarkers, sleep, macronutrient and fiber intake) are mean ± SEM or median summaries that cannot be recomputed from printed summaries.

Discrepancies seen but not counted:

1. The Abstract states "an additional 116 ± 56 kcals (P < 0.0001)". The ± form (SD or SEM) is not stated, and the kcal figure is derived from the percentage endpoint. The printed P < 0.0001 attaches to the percentage endpoint (P = 2.73 × 10^-7). Under an SEM reading, a t of about 2.07 with 16 degrees of freedom would give p of about 0.05 for the kcal quantity itself, but that quantity has no printed test, so no mismatch is counted.
2. The Methods describe block randomization as "3 blocks to each sex" with "n = 6" per block. Three blocks of six for each sex describe more allocation slots than the 17 analysed. The text does not explain the difference.
3. Sample sizes differ across figure panels: n = 16 for weight, fat and lean mass changes, n = 15 for enteroendocrine hormones, and n = 16 for SCFA panel b. The Methods state that no data were excluded unless the data were missing not at random, and no reason for the reduced counts is given.
4. The macronutrient means (carbohydrate 51, fat 34, protein 16) sum to 101. Their rounding bounds [99.5, 102.5) include 100, so this is consistent with the means of macronutrient shares that sum to 100 per participant. Not counted.
5. The Table 1 race row shows "Unknown 1 (5.9)" but the Methods do not describe the race coding. No count was tested beyond the percentage check.

Near-threshold rows: the Bristol SEM sits at 0.0953, which rounds to 0.10 only under the n-1 convention. The race percentage 5.9 rests on 5.882 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the arithmetic from printed counts and the printed denominator to percentages and means. No printed count or percentage required a counterfactual adjustment, because each printed value reproduces within half-unit rounding. The Bristol mean and SEM are the only derived statistics beyond the counts, and they depend on the sample SD convention. Under the population convention the SEM would round to 0.09 rather than the printed 0.10. This is a convention difference, and the report treats the n-1 convention as the reading the paper uses, because it is the standard SEM definition. No value was altered for any sensitivity run.

## Falsification Checks & Alternative Explanations

The benign alternatives considered are as follows. First, the race categories may not be mutually exclusive; this is why the race counts are not summed and only the percentages are checked. Second, the Bristol SEM convention may be n or n-1; the n-1 reading reproduces the printed value and is stated in the check summary. Third, the Table 1 percentages could use a denominator other than 17 (for example, a different analysed sample); the printed percentages reproduce exactly from 17, so no alternative denominator is needed. Fourth, the Methods block description could explain a larger allocation pool; the text does not do so, and the discrepancy is reported and not counted.

The P values reported in the Results are not falsified here. They depend on mixed-model inputs that the paper does not print, so no benign alternative can be tested without the data. The nine supplementary files found by precheck were not read, so the supplementary tables are not evaluated.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN here means that three printed Table 1 or Methods count-and-percentage reconciliations reproduce from the printed counts and N = 17 within half-unit rounding. It does not verify the trial, the randomization, the mixed-model P values, the energy or microbiome measurements, or the supplementary data. The P values in the Results are reported as untested, not as verified or refuted.

Counts for this bundle: 3 substantive checks run through the kernel and sealed; 1 race-sum reconciliation not counted; 5 discrepancy or ambiguity items not counted; the continuous and P-value rows listed as untested. No value was read from a figure image. Derived values were computed from printed numbers only.
