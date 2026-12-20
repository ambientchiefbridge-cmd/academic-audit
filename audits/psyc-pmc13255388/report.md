# Audit Report: Associational pathway analyses of depression and impulsivity in the relationship between internet addiction and non-suicidal self-injury among adolescents: a cross-sectional case-control study.

- Work ID: `psyc-pmc13255388`
- Track: `psych-behavior`
- DOI: `10.1186/s12991-026-00646-5`
- PMCID: `PMC13255388`
- Journal: Annals of general psychiatry

## Target Work & Canonical Source Anchors

The source is the PMC JATS XML for PMC13255388, retrieved by the desk tooling and pinned in `source_snapshot.json` (SHA-256 `c3804290288e47411c2abd8d95adb3c4be73d26aae109b6f731e35feb6cdd923`). The study is a cross-sectional case-control design at one outpatient clinic in Egypt, recruited January 2022 to June 2023. It enrolled 55 adolescents with major depressive disorder (cases) and 55 controls, and the Methods give an Epi Info target of 110 participants (55 per group). The Results and Tables 1 to 4 print group sizes, counts, percentages, and test statistics. Tables 5 to 8 and the three figures are rendered as images or are not present in the cached JATS text, so no cell values from them were used. The supplementary files (Tables S1 to S5) were not in the cached source.

Printed statistics used in this audit were: Table 1 (sociodemographic counts, percentages, chi-square and Fisher p values), Table 2 to Table 4 (CDI-group counts and percentages, FET, H and chi-square p values), and the Results text (means, SDs, correlations, odds ratios, Hosmer-Lemeshow).

## Audited Claims & Verbatim Quotes

The primary result is the claim that internet addiction is associated with non-suicidal self-injury through depression and impulsivity in four pathway models. Those coefficients appear only in Tables 7 and 8 (images) and in the Results text, and no covariance matrix is printed, so the pathway models were not re-estimated. The examination inventory records this as untested.

The sealed checks audit the group comparisons that print a chi-square or Fisher p value. Representative quotes from the source are: "A significantly higher proportion of females was observed in the case group (72.7%) compared to the control group (50.9%) (p = 0.019)" (Results, Descriptive statistics), and the Table 1 gender row, which reads Male 15 27.3 27 49.1 with chi-square 5.546 and p 0.019. The exact locators are in `proof.json`.

Table 4 reports that 49 of 55 cases (89.1%) had at least one lifetime NSSI episode, matching the Discussion. The Results text states that 29.1% of cases received treatment or hospitalization for NSSI, which matches Table 4 (16 of 55).

## Deterministic Forensic Verification

Seven contingency rows were run and all seven were sealed as substantive checks with REPRODUCED_CLEAN verdicts: chk-1 (Table 1 sex, chi-square uncorrected), chk-2 (Table 1 residence, Fisher exact), chk-3 (father education), chk-4 (mother education), chk-5 (family income), chk-6 (monthly income), and chk-7 (Table 4 treatment or hospitalization by CDI group). Each check reconciles printed counts to printed group sizes and reproduces every printed percentage to one decimal, and then reproduces the printed p value.

Computed values (all derived by the kernel or by scipy from the printed counts): chk-1 chi-square 5.5462, p 0.018521 (printed 0.019; the printed value is consistent because 0.018521 lies within half a unit of 0.001 of 0.019). chk-2 Fisher p 0.161381 (printed 0.161); the uncorrected chi-square p is 0.081975, which does not match, so the Fisher label is the one that reproduces. chk-3 chi-square 2.7478, p 0.432171 (printed 2.748 and 0.432). chk-4 chi-square 0.18887, p 0.979366 (printed 0.189 and 0.979). chk-5 chi-square 3.85193, p 0.145735 (printed 3.852 and 0.146). chk-6 chi-square 3.05665, p 0.382973 (printed 3.057 and 0.383). chk-7 chi-square 4.17847, p 0.123782 (printed 4.178 and 0.124).

Sibling sweep. Because the contingency checks are count-sum reconciliations, the same count-sum and percentage check was run on every variable of Table 1 (eleven variables, 55 per group) and on the CDI-group blocks of Tables 2 to 4. No failures were found in any sibling variable.

Rows that sit near a threshold: chk-1 is near the lower bound of the rounding interval (0.018521 against a lower bound of 0.0185). The printed percentages fix every cell count for the 55-per-group denominators, so no alternative table that reproduces the printed percentages changes this margin. Rows run: 7 contingency rows, 7 sealed. Rows in the examination inventory: 26.

Rows not sealed and why. The Fisher and Freeman-Halton exact tests on tables larger than 2 x 2 (Table 1 education, marital status, occupations, family size; Table 2 IAT level; Table 3 impulsivity level; Table 4 lifetime frequency and yes/no) cannot be reproduced by the kernel, and the Pearson values computed for comparison differ from the printed exact values (for example 0.050 against 0.101 for the NSSI yes/no row), so no inference was drawn. The Table 4 last-time-of-NSSI block lists three statistics and three p values without a row assignment in the cached text.

Correlation and odds-ratio rows. Using the printed r values with df 53, treating each rho as an r with the t approximation and assuming n = 55 per group from the printed group sizes, each printed correlation p agrees within rounding except one: age at first NSSI against CDI in the cases (printed r = -0.424, p = 0.003; recomputed p = 0.00126, bounds 0.00124 to 0.00127). This gap has a benign denominator explanation: age at first NSSI exists only for cases who reported NSSI, and Table 4 prints 49 such cases (16, 13 and 20), not 55. With n = 49 the same approximation gives p = 0.0024, and a few further missing ages or an exact Spearman p would reach the printed 0.003. The analysed n is not printed, so this row is treated as consistent with an unstated smaller denominator rather than as a mismatch, and no kernel check was sealed for it. The printed odds ratios in the text (female gender, depression, internet addiction, impulsivity, and the adjusted female gender term) have log-scale CI midpoints that match the log odds ratios, and their Wald p values match the printed p values (0.0003, 0.0003, 0.0150, 0.0012, 0.0186).

Discrepancies recorded for review, with reasons. (a) Text percentage 47.3% for cases with moderate to severe internet addiction. The Table 2 counts for the Moderate (50-79) and Severe (80 or more) IAT rows sum to 35 of 55 cases (63.6%). The text value implies 26 of 55. The derived count cannot be bound to a printed literal for the kernel, and the text sentence cites Fig. 1 rather than Table 2, so the figure may use a different classification; the figure values were not read and the supplementary tables were not available, so this is listed for review rather than sealed. (b) Table 2 rows for Normal (0-30) and Mild (31-49) print identical counts and percentages (5, 23.8; 2, 15.4; 3, 14.3). These rows carry no test statistic, so they do not meet the whole-row duplication pattern, and the block's totals reconcile either way. (c) Table 3 Barratt score is labelled FET but matches a one-way ANOVA recomputed from summary statistics (F(2,52) = 5.304, p = 0.008). (d) The weighted means of the CDI-group summaries reproduce the printed case means within rounding (IAT 54.87; Barratt 70.85, with a feasible interval of 70.8525 to 70.8625; NSSI frequency 6.76 within 6.7605 to 6.7705).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the pathway structure that the Results text describes: internet addiction to depressive symptoms and to impulsivity, both paths to NSSI, and a described association between depression and impulsivity. The coefficients are not recomputed, and the diagram makes no claim about their magnitude.

For the sealed contingency rows, the rounding sensitivity is the half-unit interval of each printed p value at the printed number of decimals. For chk-1 the interval for the printed 0.019 is [0.0185, 0.0195), and the recomputed value 0.018521 is 0.000021 above the lower edge. Because the printed percentages fix each cell, the recomputed value is the only one consistent with the printed table. For chk-7 the interval for 0.124 is [0.1235, 0.1245), and the recomputed 0.123782 lies 0.000282 above the lower edge, so it is inside the interval.

For the text percentage of 47.3%, the value that would reproduce the printed figure from the cases' 55 is 26 cases in the moderate to severe range. The Table 2 cells give 35. The difference is 9 cases. No single cell change would reconcile both the percentage and the printed row totals, so the discrepancy is not a single-cell transcription slip under the counts shown.

## Falsification Checks & Alternative Explanations

The methods quote required for REPRODUCED_CLEAN is "Chi-square tests and Fisher's exact test or Monte Carlo correction when more than 20% of cells had expected counts less", from the Statistical analysis section. For each sealed row, the alternative tests were tried. For the 2 x 2 sex table the Yates-corrected p is 0.030867 and the Fisher p is 0.030294; neither matches 0.019, so the uncorrected chi-square is the only variant that reproduces the printed value. For the 2 x 2 residence table the Yates-corrected p is 0.164082 and the Fisher p is 0.161381; the Fisher value matches the printed 0.161, and the paper labels that cell FEp.

The printed label for the Monte Carlo correction is named in the Methods, but no Monte Carlo p value is printed, so that alternative cannot be tested. Other benign alternatives considered were a different denominator (all rows use the printed group size of 55, and the subgroup denominators of 21, 13 and 21 in Table 4), and a different df. For the chi-square rows the df is (rows minus one) times (columns minus one), which is the value the printed p values reproduce; no other df was needed to reach a printed value.

The Table 2 and Table 3 exact-test values could not be matched by the kernel, and the Pearson alternatives do not reproduce them, so the paper's exact-test values stay unverified rather than contradicted. The age-at-first-NSSI correlation gap, which an unstated smaller denominator explains, and the FET/ANOVA label mismatch are recorded above for review.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the seven contingency rows sealed in this bundle. It does not cover the pathway models, the correlation matrix (Table 5, an image in the cached text), the odds ratio table (Table 6, an image), or the supplementary tables, none of which were available as text. Raw data were not printed, so means, SDs, t values, and H values could be checked only for internal arithmetic and rounding bounds. The derived 47.3% discrepancy is unresolved and needs the supplementary tables or the authors' data before any verdict on it is made. The sex imbalance in Table 1 (p = 0.019) is printed as significant, while the Methods describe the control group as matched on age, educational and socioeconomic status; this bundle does not assess the matching procedure. Findings are limited to the printed numbers and do not address causal direction, which the authors themselves state the cross-sectional design cannot establish.
