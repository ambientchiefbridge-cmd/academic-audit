# Audit Report: Biomarker-concordant Steroid use in Hospitalized Patients with Community-acquired Pneumonia: A Prospective Cohort Study.

- Work ID: `nutr-pmc13458474`
- Track: `nutrition-epi`
- DOI: `10.2174/0118743064482683260618204843`
- PMCID: `PMC13458474`
- Journal: The open respiratory medicine journal

## Target Work & Canonical Source Anchors

The target paper reports a single-center prospective cohort of 465 adults hospitalized with community-acquired pneumonia. Patients were enrolled in a registry at Mayo Clinic Rochester between December 10, 2023 and March 11, 2025. Patients were split into a biomarker-discordant group (n = 222) and a biomarker-concordant group (n = 243) according to a neutrophil-to-lymphocyte ratio (NLR) threshold of 12 and whether systemic corticosteroids were given within 24 hours of admission. The paper contains two tables (Table 1, demographics and clinical characteristics; Table 2, outcomes) and three figures. The figures were not read for this audit.

The canonical source is the PMC JATS XML retrieved from the NCBI efetch endpoint, recorded as `pmc_pmc13458474` with SHA-256 `7c4bc18297107f058c4aa430aa65b9e3e2be86e1b286c1cb3df15f4863b30d98` in `source_snapshot.json`. The JATS record gives received 2026-02-20, accepted 2026-04-22, and published 2026-06-29. The cached XML contains no trial registration identifiers (`nct_ids` is empty). The table footnotes are present in the cached XML. They define the concordance groups, state that the race and ethnicity p-values were not calculated because of the sparse distribution, and state the regression adjustment. They do not explain the `***` marker on the ICU and vasopressor rows of Table 2. The explanation for the reduced outcome denominators therefore comes from the Methods text, not from a printed footnote.

## Audited Claims & Verbatim Quotes

The audit covered the printed counts, percentages and p-values in Table 1 and Table 2, and the count and percentage statements in the Results text. The following passages were checked against the source.

Methods, on the test used for categorical comparisons: "For unadjusted comparisons, the chi-square test was used for categorical data, and the Mann-Whitney U test for continuous variables."

Methods, on survival: "Survival was assessed at 30 days using Kaplan–Meier curves with log-rank testing."

Methods, on exclusions for outcome analyses: "To ensure that all exposures clearly preceded the outcomes measurement, patients who were admitted to the ICU or were receiving vasopressor support during the first 24 hours were excluded from the corresponding analyses."

Table 1, steroid row, as printed: "Received systemic steroids within 24 hours of admission, no. (%) 204 (43.9) 127 (57.2) 77 (31.7) <0.001"

Table 2, 30-day row, as printed: "30-day mortality, no. (%) 40 (8.6) 15 (6.8) 25 (10.3) 0.173 1.42 (0.75, 2.71) 0.283"

Results, on 30-day mortality: "the 30-day mortality rate was numerically higher in the concordant group, though this difference was not statistically significant (10.3% vs. 6.8%, p=0.173)".

Results, on steroid use: "Out of the concordant group, 77 patients received corticosteroids, and 166 did not, while in the discordant group, 127 received corticosteroids and 95 did not (31.7% vs. 57.2%, p<0.001)."

The Results counts were added up by hand against Table 1 and matched: 77 + 166 = 243, 127 + 95 = 222, and 222 / 465 = 47.7% and 243 / 465 = 52.3%. These sums were not run as kernel checks.

## Deterministic Forensic Verification

Kernel check used: `contingency`, which recomputes row and column totals, printed percentages from counts, and Pearson chi-square p-values on the printed 2 x 2 or R x C counts. Labels used below: "printed" means a value in the paper; "derived" means a value computed from printed values (see the derivation note); "computed" means a value produced by the kernel or by a calculation in this audit.

Run count: 12 `contingency` runs and 4 `table_ratio_and_subgroup` log-ratio CI midpoint runs. Sealed: 9 `contingency` checks, all verdicts REPRODUCED_CLEAN (chk-1 through chk-9 in `proof.json`, in the order of the table below). Not sealed: 3 `contingency` runs and the 4 midpoint runs. Of the three, the 30-day p-value is explained below; the ICU and vasopressor univariable rows in Table 2 recomputed cleanly but could not be sealed (see the binding note).

Chi-square variant. For every printed p-value the kernel could test, only the uncorrected Pearson chi-square reproduces the printed value. The Yates-corrected and Fisher exact values do not. The sex row shows this: computed uncorrected 0.27227, Yates 0.31521, Fisher 0.30386, against printed 0.272. The `test_method` parameter was therefore set to `chi2_uncorrected` for the p-value checks. The Methods name "the chi-square test" without a continuity correction, so this is an assumption that the audit made from the match, and it is stated here.

| Row (table) | Printed p | Computed p (uncorrected chi-square) | Status |
|---|---|---|---|
| Sex, male (Table 1) | 0.272 | 0.27227 | Sealed, chk-1 |
| Systemic steroids within 24 h (Table 1) | <0.001 | 3.0e-08 | Sealed, chk-2 |
| ICU admission within 24 h (Table 1) | 0.450 | 0.44962 | Sealed, chk-3 |
| Vasopressors within 24 h (Table 1) | 0.159 | 0.15911 | Sealed, chk-4 |
| PSI risk class, 2 x 5 (Table 1) | 0.269 | 0.26946 | Sealed, chk-5 |
| Hospital mortality, univariable (Table 2) | 0.426 | 0.42563 | Sealed, chk-8 |
| ICU admission, univariable, n = 357 (Table 2) | 0.294 | 0.29440 | Not sealed (binding, see below) |
| Vasopressor, univariable, n = 420 (Table 2) | 0.909 | 0.90864 | Not sealed (binding, see below) |
| 30-day mortality, univariable (Table 2) | 0.173 | 0.17494 | Not sealed (see below) |

Rounding bounds. A p-value printed to three decimals is consistent when the computed value lies within plus or minus 0.0005 of the printed value. Every sealed p-value lies inside its band. The closest cases are: PSI risk class, 0.26946 against an upper bound of 0.2695 (margin 0.00004); ICU admission, n = 357, 0.29440 against an upper bound of 0.2945 (margin 0.00010); hospital mortality, 0.42563 against a lower bound of 0.4255 (margin 0.00013); vasopressor, n = 420, 0.90864 against a lower bound of 0.9085 (margin 0.00014); ICU admission within 24 h, 0.44962 against a lower bound of 0.4495 (margin 0.00012). These margins are narrow, so a different rounding or test variant would move them across the band. The uncorrected chi-square was the only variant that landed inside the band in each case.

Percentages. Every printed percentage in the sealed checks reproduces from its printed count and denominator to the printed decimal. The closest to a rounding edge are: 1/222 = 0.4505 percent, printed as 0.5 (margin 0.0005 above 0.45); 3/222 = 1.3514 percent, printed as 1.4 (margin 0.0014); 143/465 = 30.7527 percent, printed as 30.8 (margin 0.0027). All three reproduce.

Count sums. Each categorical block of Table 1 and each outcome row of Table 2 was run as a sibling set. Table 1 blocks: sex, race (four categories), ethnicity (three categories), systemic steroids, ICU admission within 24 h, vasopressors within 24 h, and PSI risk class (five categories). Each block's category counts add to the printed Total column and to the discordant and concordant group sizes (222 and 243). No sibling split failed, so there are no failures to list. Table 2 outcome rows: hospital mortality (10 + 15 = 25), ICU admission (9 + 6 = 15), vasopressor (11 + 11 = 22), and 30-day mortality (15 + 25 = 40) all sum to the printed totals.

Derived denominators. The ICU and vasopressor outcome rows in Table 2 print their totals as n = 357 and n = 420. Those totals equal 465 minus the printed Table 1 counts (465 - 108 = 357; 465 - 45 = 420). The group-level denominators were derived the same way: discordant 222 - 55 = 167 and concordant 243 - 53 = 190 for ICU admission; discordant 222 - 17 = 205 and concordant 243 - 28 = 215 for vasopressors. These derived values are consistent with the printed group percentages (9/167 = 5.4 percent; 6/190 = 3.2 percent; 11/205 = 5.4 percent; 11/215 = 5.1 percent). The Methods exclusion sentence quoted above supports the derivation.

Binding note for the ICU and vasopressor univariable rows. The checks for these two rows recomputed to the printed p-values (0.29440 and 0.90864) and the printed percentages reproduce. They were not sealed because each 2 x 2 cell is a two-step derivation: the discordant non-ICU cell 158 equals 222 minus 55 minus 9, and the concordant cell 184 equals 243 minus 53 minus 6; the vasopressor cells 194 and 204 follow the same pattern. The bindings in `proof.json` accept one subtraction per value, so these cells could not be bound to printed tokens. The result is therefore recorded as inconclusive in the examination inventory rather than as a verdict. The same derivations are used by the sealed checks where one subtraction is enough (for example, 92 equals 222 minus 130 in the sex row).

Ratio CI midpoints (run, not sealed). The printed multivariable ratios were checked for log-scale midpoint symmetry. Under rounding bounds on the printed CI endpoints, the midpoint ranges are: OR 1.12 (0.46, 2.71), midpoint range 1.1094 to 1.1236, consistent with 1.12; HR 1.42 (0.75, 2.71), midpoint range 1.4196 to 1.4317, consistent with 1.42; OR 0.59 (0.2, 1.7), midpoint range 0.4975 to 0.6614 (the CI endpoints are printed to one decimal, so the range is wide), consistent with 0.59; OR 0.95 (0.4, 2.25), midpoint range 0.9417 to 0.9557, consistent with 0.95. These checks are containment-level at the printed precision and do not add a substantive check, so they are reported and not sealed.

30-day mortality p-value: not recomputable. Table 2 prints a univariable p-value of 0.173 for 30-day mortality, in the hazard-ratio block of the table. The Methods state that 30-day survival was analyzed with Kaplan-Meier curves and log-rank testing. The log-rank statistic depends on event times, which the paper does not print, so the stated test cannot be recomputed from the counts. For reference, the uncorrected chi-square on the printed counts (15 of 222 and 25 of 243) is 0.17494, the Yates value is 0.23368, and the Fisher exact value is 0.18887. These are different tests from the stated one, so their distance from 0.173 does not test the printed value. A log-rank p-value close to the chi-square value is expected when few patients are censored. The printed percentages for the same row were sealed as chk-9.

Not tested. Median (IQR) rows (age, Charlson Comorbidity Index, NLR, PSI raw score, and the three Table 2 free-day rows) have Mann-Whitney p-values that cannot be recomputed from a median and an interquartile range. The multivariable p-values and odds or hazard ratios cannot be recomputed without the model covariates and coefficients. The race and ethnicity p-values are printed as NA, and the Results text says comparisons could not be performed. For reference only, an uncorrected chi-square on the race counts gives 0.0648; this value is computed here, is not printed in the paper, and is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the sealed checks is direct. Each printed count was combined with the printed or derived group sizes to produce a 2 x 2 or R x C table; each printed percentage was recomputed from its count and denominator; and each printed p-value was computed from the same table. The sealed p-values all reproduced under the uncorrected Pearson chi-square, so the printed values behave as ordinary chi-square tests on those counts.

Sensitivity to counts. For the 30-day row, changing the concordant count by one moves the uncorrected p-value to 0.2254 (24 deaths) or 0.1342 (26 deaths). Neither value is 0.173, and the printed 25 deaths is the count that matches the printed 10.3 percent (25 / 243 = 10.29 percent). For the ICU and vasopressor outcome rows, using the full denominator of 465 instead of the derived 357 and 420 would give 15 / 465 = 3.2 percent and 22 / 465 = 4.7 percent, neither of which matches the printed 4.2 and 5.2 percent. The printed percentages therefore support the reduced denominators.

Sensitivity to rounding. The bounds reported in the deterministic section are the only rounding sensitivity this audit computed. The narrowest margin among the sealed p-values is 0.00004 (PSI risk class), so a small change in a count or a rounding convention would change whether that row reproduces.

## Falsification Checks & Alternative Explanations

Benign alternative for the chi-square test: a Yates continuity correction or a Fisher exact test. Each sealed p-value was rerun under both. Only the uncorrected Pearson chi-square reproduces the printed value, so the sealed checks state that variant explicitly. For the Table 1 sex row, the Yates value (0.31521) and the Fisher value (0.30386) each differ from the uncorrected value by about 0.03 to 0.04. For the Table 1 ICU row, the Yates value (0.51820) and the Fisher value (0.50966) differ from the uncorrected value by about 0.06 to 0.07. The printed values match only the uncorrected value.

Benign alternative for the 30-day row: the log-rank test named in the Methods. It cannot be run on the printed counts, so it cannot be tested here. This is the reason the row is not sealed.

Benign alternative for the outcome denominators: the full cohort of 465. The printed percentages for ICU admission and vasopressor treatment do not match a denominator of 465, as shown above. The printed denominators of 357 and 420 match the Table 1 counts with the Methods exclusion applied.

Benign alternative for the ICU and vasopressor group-level denominators: the derivation from Table 1 counts. The derived group sizes give percentages that match the printed values (9/167 = 5.4 percent, 6/190 = 3.2 percent, 11/205 = 5.4 percent, 11/215 = 5.1 percent). No other split of 357 and 420 was tested.

Methods quote supporting the sealed checks: "For unadjusted comparisons, the chi-square test was used for categorical data, and the Mann-Whitney U test for continuous variables." This quote is recorded as `methods_quote` in each sealed check.

The Crossref update check returned no updates, and no retraction or expression of concern was flagged. The reference-retraction check did not run: the citation lookup returned HTTP 429 (Too Many Requests) and checked 0 of 33 references, so reference retraction status is unverified. The JATS conflict-of-interest statement reports that one author is an associate editorial board member of the journal. No check was run on that statement, which is recorded here for completeness.

## Limitations & Scope of Verdict

The verdict covers 9 sealed `contingency` checks on the printed counts, percentages and chi-square p-values of Table 1 and Table 2. It does not assess the design, the choice of NLR threshold, the causal interpretation of the steroid comparison, or any claim in the Discussion.

The three figures were not read. The Kaplan-Meier figure for 30-day survival (Fig. 3) and the flow diagram (Fig. 2) were not used for any check. Median-based and multivariable statistics were not tested because the paper does not print the underlying data. The log-rank test named for the 30-day outcome cannot be recomputed from printed counts.

The printed table footnotes do not define the `***` marker, so the explanation for the reduced ICU and vasopressor denominators rests on the Methods exclusion sentence. The denominators were derived from printed values and are stated as derived above.

The audit ran on the cached JATS XML of the published version (no newer version was linked). The published DOI and the PMCID both point to the same article.

Rows run: 12 `contingency` and 4 midpoint checks. Rows sealed: 9 `contingency` checks, verdict REPRODUCED_CLEAN. Left unsealed: the 30-day p-value (reason given above), and the ICU and vasopressor univariable rows of Table 2, which recomputed cleanly but whose 2 x 2 cells are two-step derivations that the binding schema cannot express.
