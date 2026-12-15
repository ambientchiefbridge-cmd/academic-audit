# Audit Report: Global, regional, and national trends in under-5 mortality between 1990 and 2019 with scenario-based projections until 2030: a systematic analysis by the UN Inter-agency Group for Child Mortality Estimation.

- Work ID: `psyc-pmc8789561`
- Track: `psych-behavior`
- DOI: `10.1016/s2214-109x(21)00515-5`
- PMCID: `PMC8789561`
- Journal: The Lancet. Global health

## Target Work & Canonical Source Anchors

- `pmc_pmc8789561` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8789561&retmode=xml` (SHA-256: `d852bb7464e3f40e3ec44d800409522abd7212a85aa8f9783ec96c8f3c74a891`)

The target is a systematic analysis by the UN Inter-agency Group for Child Mortality Estimation (UN IGME) of under-5 and neonatal mortality from 1990 to 2019, with scenario projections to 2030. The audit uses one canonical source, the PMC JATS XML anchored above. Precheck found three tables and three figures, with one supplement reference. The paper reports modelled rates with 90% uncertainty intervals, and counts of deaths in thousands, for the world, seven regions, and four income groups. Table 1 covers under-5 mortality, Table 2 covers neonatal mortality, and Table 3 covers projected deaths under four scenarios. The figures were not used for any value in this audit, so no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claim is structural. The printed regional and income-group death counts in Tables 1 and 2 are presented as parts of the printed world totals. The paper states how the aggregates are produced: "The country-level estimates are used to produce other indicators, such as rates of change, and global and regional aggregates." Two checks test whether the printed regional counts reconcile to the printed world counts for 1990, one for under-5 deaths in Table 1 and one for neonatal deaths in Table 2. The source locators for both checks are the table rows that carry the printed world totals and the regional values, as extracted by `desk.py quote`.

Overlapping groups were excluded from the partitions. Western Europe and Eastern Europe and central Asia are subsets of Europe and central Asia, and the two African subregions are subsets of Sub-Saharan Africa. Only the seven mutually exclusive regions were summed. The income-group rows form a second partition of the same world total and are reported in the discrepancy section below rather than as a separate check.

## Deterministic Forensic Verification

Check 1 (`supplement_conservation`, `denominator_conservation`) uses Table 1, 1990 under-5 deaths in thousands. The printed world total is 12494. The printed regional counts are 3826 (Sub-Saharan Africa), 545 (Middle East and North Africa), 4748 (South Asia), 2301 (East Asia and Pacific), 641 (Latin America and the Caribbean), 386 (Europe and central Asia), and 47 (North America). Their sum is 12494, so the gap is 0 and the verdict is REPRODUCED_CLEAN.

Check 2 (`supplement_conservation`, `denominator_conservation`) uses Table 2, 1990 neonatal deaths in thousands. The printed world total is 5014. The printed regional counts are 1016, 235, 2193, 1106, 266, 174, and 24, in the same region order. Their sum is 5014, so the gap is 0 and the verdict is REPRODUCED_CLEAN.

Derived values, not counted as checks, are as follows. Rounding bounds assume each printed count is rounded to the nearest thousand, so each count has a true value within 0.5 of the printed value. For the seven 2019 under-5 regional counts (2844, 219, 1406, 435, 169, 88, 27), the printed values sum to 5188 against a printed world total of 5189. The true regional sum lies in the range 5184.5 to 5191.5, and the true world total lies in the range 5188.5 to 5189.5, so the two ranges overlap and the difference is within printed rounding. The same pattern holds for the 2019 neonatal regional counts, which sum to 2439 against a printed world total of 2440, with overlapping rounding ranges.

The 2019 share-of-global-deaths column reproduces from the printed 2019 counts and the printed world total of 5189. Derived shares are 54.8% for Sub-Saharan Africa (printed 55%), 4.2% for Middle East and North Africa (printed 4%), 27.1% for South Asia (printed 27%), 8.4% for East Asia and Pacific (printed 8%), 3.3% for Latin America and the Caribbean (printed 3%), 1.7% for Europe and central Asia (printed 2%), and 0.5% for North America (printed 1%). Within Sub-Saharan Africa, the derived shares are 35.4% for West and central Africa (printed 35%) and 19.4% for Eastern and southern Africa (printed 19%). These shares are consistent with the counts but were not counted as separate checks.

The 1990 to 2019 decrease percentages were recomputed from the printed values. For world under-5 deaths, (12494 - 5189) / 12494 is 58.47%, with a rounding range of 58.46% to 58.48%, consistent with the printed 58%. For world under-5 mortality rate, (93.0 - 37.7) / 93.0 is 59.46%, with a rounding range of 59.39% to 59.54%, consistent with the printed 59%. For Sub-Saharan Africa under-5 deaths, (3826 - 2844) / 3826 is 25.67%, consistent with the printed 26%. For Sub-Saharan Africa neonatal deaths, (1016 - 1059) / 1016 is -4.23%, consistent with the printed -4%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is a sum of printed regional counts against a printed total. For the two 1990 checks the sum equals the total exactly, so no counterfactual value is needed to reproduce the printed figure. For the 2019 under-5 partition, the printed regional sum is one thousand below the printed world total. A single regional count of one thousand higher would close that gap. The printed Sub-Saharan Africa total of 2844 is one thousand below the sum of its two printed subregions, 1836 and 1009, which sum to 2845. That subregion sum is within the rounding range of the printed 2844, so the 2019 gap is consistent with rounding in the Sub-Saharan Africa row.

Sensitivity to rounding is stated as a range rather than a single value. For the 1990 partitions, the rounding range for the regional sum is 12490.5 to 12497.5 for under-5 deaths, which contains the printed total of 12494. The rounding range for the printed Sub-Saharan Africa rate decrease is 57.50% to 57.57%. The printed value of 57% implies a true value below 57.5, so the derived range lies 0.00 to 0.08 points above the upper rounding edge of the printed figure. This is well within the 0.2-point threshold the audit treats as rounding, and it was not counted.

Table 3 implies a births denominator for each scenario, computed as projected deaths divided by projected rate. For 2025 the four scenarios share an intersection of implied births of 135.7 to 137.4 million, and for 2030 the intersection is 136.8 to 139.0 million. The high-income scenario at 2030 has a wide range (136.8 to 161.3 million) because its printed counts carry one significant digit. Under those bounds the scenarios are mutually consistent, and no count was made from this observation.

## Falsification Checks & Alternative Explanations

Three benign explanations were considered for the 2019 gaps. The first is rounding of the printed thousands, which is supported because the true-value ranges overlap for both 2019 partitions. The second is double counting of subregions, which was avoided by summing only the seven mutually exclusive regions. The third is an undisclosed exclusion, which the paper does not report: the declared exclusion count was set to 0 for both checks, and the paper states that regional aggregates are calculated from projected country-level estimates, with no excluded group named.

The sum-to-total checks could also fail under an alternative denominator. The printed world total is itself a model output, so a regional sum of model outputs need not equal the world model output exactly, and the paper does not describe its aggregation rounding. Under that explanation the 2019 gaps of one thousand are expected, and the 1990 exact matches are consistent with the same procedure.

Whole-row duplication was checked before any cloned-tuple reading. The row values in Table 1 and Table 2 differ across regions and years, and no whole row is repeated across rows or tables. Precheck reported no cloned-tuple leads and no terminal-digit or variance uniformity leads. No retracted references were found in the precheck, although the reference lookup returned an HTTP 429 response and so was not completed.

## Limitations & Scope of Verdict

The verdict covers two arithmetic reconciliations: the 1990 under-5 regional partition in Table 1 and the 1990 neonatal regional partition in Table 2. Both sum exactly to their printed world totals. The verdict does not assess the UN IGME estimation model, its uncertainty intervals, its covariate choices, or its handling of data sources. It does not assess the scenario projections beyond the implied births observation, and that observation was not counted.

The supplement, which precheck lists as one file, was not parsed, so no supplement value was used. The three figures were not used. The reference-integrity lookup returned an HTTP 429 response, so no citation check was completed. Two 2019 partitions and one rate-decrease percentage were recorded as discrepancies within printed rounding and were left out of the checks. The verdict is about whether the printed tables are internally consistent at the level of their rounding, not about whether the underlying estimates are correct.
