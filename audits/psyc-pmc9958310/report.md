# Audit Report: Comorbidities in autism spectrum disorder and their etiologies.

- Work ID: `psyc-pmc9958310`
- Track: `psych-behavior`
- DOI: `10.1038/s41398-023-02374-w`
- PMCID: `PMC9958310`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc9958310` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9958310&retmode=xml` (SHA-256: `03d62d881f31d3ab1a4c5b5c3fd7bd55e61361c1ce57213806e1d6214bf8434f`)

The study uses the SPARK database to describe comorbidities in individuals with autism spectrum disorder (ASD) and their non-ASD siblings. The printed analytical sample is N = 51,971: 40,582 with ASD and 11,389 siblings, born 1999 to 2019. The design is cross-sectional, with binary logistic regression models for pre- and postnatal exposures and 28 comorbidity outcomes. The only table in the cached full text is Table 1, which gives birth-year and sex counts with percentages and mean parental ages. Supplementary Tables 2S to 9S, Table S1, and the flow diagram Fig. S1 were not retrieved for this audit and were not analyzed.

## Audited Claims & Verbatim Quotes

The audited claims are the count and percentage cells of Table 1. The table, as printed in the JATS XML, reads in part: "5579 (13.7%) 1638 (14.4%) 2005-2009, n (%) 11,823 (29.1%) 3481 (30.6%) 2010-2014, n (%) 15,883 (39.1%) 3985 (35.0%) 2015-2019, n (%) 7297 (18.0%) 2285 (20.1%) Gender Female, n (%) 8430 (20.8%) 5805 (51.0%)". The gender rows continue: "Male, n (%) 32,152 (79.2%) 5584 (49.0%)". The table caption and the Results text give the group sizes: "Table 1 Demographic characteristics of the analytical sample by ASD status ( N = 51,971). ASD ( N = 40,582) Control ( N = 11,389)".

The Results text also states the sex percentages in prose: "Seventy-nine percent of children with ASD, and 49% non-ASD siblings were male." These agree with the table cells 79.2% and 49.0%.

The Methods state the covariate rule used for the sibling and ASD samples: "Missing data for the covariates were imputed using mice R package, applying multivariate imputation by chained equation [ 28 ]. The sample was restricted to the individuals with medical history data; hence for the exposure and outcome variables, no missing data imputation was required."

## Deterministic Forensic Verification

Four rows were run, all with the supplement_conservation check in denominator_conservation mode. Each row tests whether the printed subgroup counts sum to the printed group total. Rows sealed: 4 of 4 run.

- chk-1, ASD by birth year: 5,579 + 11,823 + 15,883 + 7,297 = 40,582 (printed N). Pass.
- chk-2, sibling by birth year: 1,638 + 3,481 + 3,985 + 2,285 = 11,389 (printed N). Pass.
- chk-3, ASD by sex: 8,430 + 32,152 = 40,582 (printed N). Pass.
- chk-4, sibling by sex: 5,805 + 5,584 = 11,389 (printed N). Pass.

The percentage cells also reproduce. Each derived value is 100 times the count divided by N, compared with the printed value at one decimal. All 12 cells round to the printed value. Derived values, to three decimals: ASD 1999-2004 13.747 (printed 13.7); ASD 2005-2009 29.134 (29.1); ASD 2010-2014 39.138 (39.1); ASD 2015-2019 17.981 (18.0); sibling 1999-2004 14.382 (14.4); sibling 2005-2009 30.565 (30.6); sibling 2010-2014 34.990 (35.0); sibling 2015-2019 20.063 (20.1); ASD female 20.773 (20.8); ASD male 79.227 (79.2); sibling female 50.970 (51.0); sibling male 49.030 (49.0).

Sibling-variable rule. Table 1 has two count splits, birth year and sex, each run for both columns. No split failed, so there are no sibling failures to list. The maternal and paternal age rows are means with SDs, not count splits, and were not run through a conservation check. GRIM was not run on those means, since GRIM on n of at least 10 at one decimal is not a substantive check at these sample sizes.

Rows near a rounding edge. The ASD 1999-2004 cell sits 0.003 below the 13.75 upper edge of its printed rounding interval. The ASD 2010-2014 cell sits 0.012 below the 39.15 upper edge. The sibling 2015-2019 cell sits 0.013 above the 20.05 lower edge. All three still round to the printed value.

Discrepancies recorded in this report and not scored in proof.json:

1. Abstract and Results disagree on the ASD count. The abstract gives 42,569 individuals with ASD and the Results give 42,564. The sibling counts also differ: the abstract gives 11,389 and the Results give 11,390.
2. Exclusion arithmetic. The Results state 47 exclusions for parental age and 1,936 exclusions for age 18 or older. Taking the Results totals, 42,564 minus 1,936 minus 47 gives 40,581 ASD, against the printed analytical 40,582. The sibling total of 11,390 minus 11,389 leaves 1. The grand total reconciles: 42,564 + 11,390 - 1,983 = 51,971. The paper does not print a group-level split of the exclusions, so this residual cannot be tested and no check uses an exclusion count inferred from the sum.
3. Phrasing against printed values. The text says "1 in every 3 children with ASD (35.3%)", but 1 in 3 is 33.3%. It also says "1 in 6 (16.8%)" for siblings, where 1 in 6 is 16.7%. The printed percentages were used.
4. Weighted and standardized prevalences. The Figure 1 and Figure 2 prevalences and the text values such as hypoxia at birth 6.9% versus 4.6%, preterm birth 13.2% versus 10.0%, and ADHD 35.3% versus 16.8% are standardized to the ASD sample distribution. They cannot be recomputed from printed counts and were not checked.
5. Figure-based counts. The text says the significant associations fell from 100 to 55 after adjustment. These counts depend on the figure tiles. No figure image was read, and no value in this report is read off a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation chain: printed subgroup counts are summed, the sum is compared with the printed group N, and each printed percentage is compared with its count divided by N.

Sensitivity to a single count. A change of one count in any printed cell would break the corresponding sum by exactly one, and the check would then report a mismatch. The printed sums match exactly, so no single-count change is supported.

Kernel tolerance. Each percentage is printed to one decimal, so the half-unit is 0.05 percentage points. Under the kernel rule, a row flags only when derived and printed values differ by more than 2 times the half-unit, which is 0.10 points. For each cell, a derived value would have to fall outside 13.60 to 13.80 for ASD 1999-2004, 29.00 to 29.20 for ASD 2005-2009, 39.00 to 39.20 for ASD 2010-2014, 17.90 to 18.10 for ASD 2015-2019, 14.30 to 14.50 for sibling 1999-2004, 30.50 to 30.70 for sibling 2005-2009, 34.90 to 35.10 for sibling 2010-2014, 20.00 to 20.20 for sibling 2015-2019, 20.70 to 20.90 for ASD female, 79.10 to 79.30 for ASD male, 50.90 to 51.10 for sibling female, and 48.90 to 49.10 for sibling male. All derived values lie inside these bands.

Count ranges consistent with each printed percentage, given the printed N. ASD 1999-2004 is consistent with 5,540 to 5,580. ASD 2010-2014 is consistent with 15,848 to 15,887. Sibling 2015-2019 is consistent with 2,284 to 2,294. The printed counts lie inside these ranges.

## Falsification Checks & Alternative Explanations

Benign alternative denominators. The four sums test the printed N directly. No plausible alternative denominator reproduces all four sums. The residual of one in the sibling total, or one in the ASD total from the exclusion arithmetic, would have broken the subgroup sums if it had been substituted into the table, so the printed N is the denominator that conserves the splits.

Imputation. The Methods state that covariates were imputed with mice and that exposure and outcome data needed no imputation. The table prints no missing-value row, so the declared missing count is set to 0 from that printed absence, not from the sum. Whether the printed counts are before or after imputation is not stated. Both readings yield the same printed sums.

Duplication. No whole row of Table 1 is duplicated. Each count row carries its own values.

Unrun checks. No regression, p-value, or confidence interval in the paper was recomputed. The paper's p-values for hypoxia at birth and preterm birth need the event counts behind the standardized prevalences, which are not printed, so they could not be tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four Table 1 count-sum checks only. These checks confirm internal arithmetic of the printed demographic counts and percentages. They do not verify the regression models, false discovery rate corrections, standardized prevalences, figure content, or the supplementary tables, none of which were retrieved. The verdict makes no claim about data quality in SPARK or about causal interpretation. The discrepancies in this report are text-to-text or split-level mismatches that the paper does not fully specify, and they are recorded here without being scored.
