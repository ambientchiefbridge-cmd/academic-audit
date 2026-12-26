# Audit Report: Rates of Medically Attended RSV Among US Adults: A Systematic Review and Meta-analysis.

- Work ID: `nutr-pmc9301578`
- Track: `nutrition-epi`
- DOI: `10.1093/ofid/ofac300`
- PMCID: `PMC9301578`
- Journal: Open forum infectious diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc9301578` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9301578&retmode=xml` (SHA-256: `e5b3dcb864789981deb58e5793d742398e3f04256ed98ff9fa96550d112f8bb3`)

The target is a systematic review and random-effects meta-analysis of population-based rates of medically attended RSV-associated illness among US adults, published in 2022. The paper reports 14 included studies, described as 15 unique estimates, and pools them by care setting (hospitalization, emergency department admission, outpatient visit), by age group (18-49, 50-64, 65 and older) and by study type (active prospective surveillance, model-based). The pooled values appear in Table 4, and the same pooled values are repeated in the Results and Discussion text. The audit used the cached JATS full text. The supplementary files (Supplementary Tables 2 through 6) were not retrieved, and no figure image was read. Values are labelled printed when they are copied from the paper, and derived when they were computed for this audit.

## Audited Claims & Verbatim Quotes

Two printed values disagree and are sealed as discrepancies:

- Abstract: "4 prospective studies: 189" for pooled hospitalizations in adults 65 and older. Table 4: "Active surveillance 187.7" for the same pool. The Results and Discussion print 188.
- Table 1, Zhou et al. 2012 model-based row: "1 13 86" for the three age groups. Table 4 prints 2.1 for the same study at 18-49, and 12.8 and 86.1 for the older groups.

The other audited claims are the pooled point estimates and 95% intervals in Table 4 (nine hospitalization rows, two emergency department rows and three outpatient rows, each pooling two or more studies), and the 27 pooled estimates repeated in the Results and Discussion text. The Table 4 hospitalization row for 18-49 years reads, in the source, "Active surveillance 12.5 (1.9-23.2) Model-based 7.3 (3.5-11.1) Overall 8.4 (5.5-11.2)", with en dashes in the printed intervals. The methods sentence that fixes the model reads "we used random-effects" after "metan command in Stata 14.0". The paper does not state the scale on which pooling is performed or the between-study variance estimator; the methods sentence names the metan command only.

## Deterministic Forensic Verification

Two matched-claim comparisons fail and are sealed (CLAIM_CONSISTENCY_MISMATCH). The abstract rate of 189 differs from 187.7 by 1.3, and the Table 1 rate of 1 differs from 2.1 by 1.1. The combined rounding tolerance for a whole number against a one-decimal value is 0.55 (derived) in both cases. Recomputing the prospective pool from its four printed study rates gives 187.67 (derived), which supports the Table 4 value. The other study rates that appear in both Table 1 and Table 4 agree after rounding.

Fourteen pooled rows of Table 4 were recomputed with the DerSimonian-Laird random-effects estimator on the identity (untransformed) scale, using standard errors derived from each printed 95% interval. All 14 rows were sealed as clinical_psych_algebra meta_analysis_recalculation checks with the verdict REPRODUCED_CLEAN. The largest absolute difference between a recomputed pooled point and its printed value is 0.072 (outpatient visits 50-64, 1148.13 against 1148.2; derived). Every difference is inside the kernel tolerance, which is the larger of 0.05 and 0.15 times the pooled standard error.

The identity scale is the scale that reproduces the printed values. On the log scale the same inputs give 13.23 for 18-49 active surveillance and 66.98 for 50-64 active surveillance (derived), against printed 12.5 and 66.3. The printed weight column matches the age-group overall random-effects weights to within 0.5 percentage point (derived), and does not match subgroup-specific weights. Using the printed weights as subgroup weights would give 10.3 for 18-49 active surveillance (derived), which does not reproduce the printed 12.5, so the weights were not used for the subgroup pools.

Each of the 14 printed pooled rows was also tested for rounding sensitivity with a Monte Carlo over the printed one-decimal study values, each perturbed uniformly within half a unit, using 400,000 draws. The printed point estimate and both bounds were reproduced in 13,689 to 342,540 draws for 13 of the rows (derived). The exception is the lower bound of the 65-and-older emergency department row, discussed below.

The 27 pooled point estimates in the Results and Discussion text were compared with Table 4 at printed precision. All 27 agree with Table 4 after rounding, for example 8 (6-11) against 8.4 (5.5-11.2), and 1519 (1109-1929) against 1518.8 (1109.0-1928.7). The underdetection-adjusted intervals in Table 4 equal 1.5 times the pooled values. They reproduce within 0.16 of the printed values (derived; the largest deviation is in the upper bound for 65-and-older active surveillance), which is consistent with the one-decimal rounding of the inputs.

Table 2 rate ratios (incidence rate ratios, 23 rows) and Table 3 prevalence ratios (9 rows) were checked by hand, not sealed, because no kernel mode tests a ratio of two rounded rates without a printed interval. For each row the printed ratio lies inside the range allowed by the rounding of the printed rates (derived). The median of the nine printed Table 3 prevalence ratios is 1.5, matching the paper's stated median multiplier.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the abstract rate, 187.7 would print as 188. For the Zhou rate, the printed pools use 2.1. Replacing it with 1.0 and keeping the printed interval gives a model-based pool of 6.6 instead of 7.3 and an overall 18-49 pool of 8.1 instead of 8.4 (derived), so the Table 4 value is the one consistent with the pooled results. The overall rate for adults 65 and older (177.8) does not depend on either value.

The pooled values in Table 4 are reproduced by the identity-scale DerSimonian-Laird model, and they are not reproduced by a log-scale model or by a fixed-weight arithmetic average of the printed study values (derived). For example, the arithmetic average of the six printed studies for 18-49 overall, weighted by the printed weights, is 8.335 (derived), which would print as 8.3 or 8.34 rather than the printed 8.4. A different pooling scale would therefore change the pooled values by more than the printed rounding, and the identity scale is the only tested option that reproduces all 14 rows.

The printed interval for the 65-and-older emergency department row reads 0 to 318.6. The recomputed Wald-type interval is -51.95 to 318.57 (derived). The printed lower bound of 0 is consistent with truncation of a negative bound, but the paper does not state that it truncates. The truncation does not change the decision, because the interval includes zero whether the bound is 0 or -51.95. The Monte Carlo over input rounding did not reproduce a lower bound of 0 in any of 400,000 draws (derived), so the printed bound cannot be reproduced without truncation.

Sensitivity to rounding of the printed one-decimal study values is reported in the Deterministic Forensic Verification section. The underdetection adjustment multiplies every pooled value by 1.5. A multiplier of 1.4 or 1.6 instead of 1.5 would change the adjusted 65-and-older hospitalization rate from 266.7 to 248.9 or 284.5 (derived, from the pooled 177.8), which is why the stated median multiplier matters for every adjusted figure.

## Falsification Checks & Alternative Explanations

For the abstract rate, the adjusted value (281.6) and rounding were considered, and neither gives 189. For the Zhou rate, the study also has a claims-based row in Table 1 (1, 1, 1), but that row was excluded from pooling and the compared row is the model-based one. Rounding cannot close either gap.

For the pooled rows, four alternatives were tested. First, the printed weights as subgroup weights: rejected, because the printed weights match the overall random-effects weights and the subgroup pools do not use them. Second, log-scale pooling: rejected, because the values differ from the printed values by more than rounding (for example 13.23 against 12.5, derived). Third, fixed-weight arithmetic averaging of the printed study values: rejected, because the overall 18-49 result is 8.335 against the printed 8.4 (derived), and the subgroup 18-49 active result is 10.3 against 12.5. Fourth, a fixed-effect model: not tested separately, because the methods sentence states that random-effects models were used.

The following items were examined and not sealed, with the reason given for each. (a) The Results text states that "8/14" studies reporting hospitalization rates were included. Table 1 lists 13 hospitalization estimates from 12 studies, and 14 is the total number of included studies. The stated denominator matches neither count. The gap of one between 14 and 13 equals the integer tolerance of the matched comparison, so it is not flagged. (b) The text gives a serology detection multiplier range of 1.4 to 1.6, while Table 3 prints 1.3 for two serology rows (Zhang 18-64 and Falsey 2002) and 1.6 for Korsten. The text pairs the 34% increase with Falsey 2002, whose printed ratio is 1.3, so the lower end of the text range is 0.1 above the table. That gap equals the combined rounding tolerance at one decimal, so the matched comparison does not flag it. (c) The Discussion gives annual counts of 159,000 hospitalizations, 119,000 emergency department admissions, and 1.4 million outpatient visits for adults 65 and older. These imply a population of about 59.5 to 59.6 million for the hospitalization and emergency department figures, and about 61.5 million for the outpatient figure (derived). The population used is not stated, and census figures were not retrieved, so the counts cannot be tested. The 42,000 and 18,000 counts for 50-64 and 18-49 imply populations of about 62.8 million and about 138 to 143 million (derived), with the same limitation. (d) The adjusted emergency department and outpatient rates in Table 4 are reported with a lower bound of 0 for 65 and older, which is discussed above. (e) The age-adjusted values in parentheses in Table 1 depend on the factors in Supplementary Table 2, which were not retrieved, so they were not recomputed.

## Limitations & Scope of Verdict

The verdict covers the recomputable pooled statistics in Table 4, the underdetection-adjusted intervals derived from them, the 27 pooled values repeated in the text, and the rate and prevalence ratios in Tables 2 and 3 checked by hand. It does not cover study selection, the search strategy, the appraisal of individual studies, the age-adjustment factors, the derivation of the detection multiplier from Supplementary Tables 4 and 5, the Supplementary Table 6 counts, the population denominators used in the Discussion, or any figure image. The underlying study data were not retrieved, so the recalculations rely on the printed estimates and printed intervals only. The overall verdict is FINDING_CONFIRMED on the two sealed mismatches, which do not affect the overall pooled rates. The 14 pooled rows are sealed as REPRODUCED_CLEAN. The unsealed items listed above are limits of the verdict and not findings.

Rows run: 14 pooled rows by kernel, 14 sealed; 2 matched comparisons sealed as discrepancies; the study rates shown in both Table 1 and Table 4 and the other abstract rates compared by hand; 23 Table 2 rows and 9 Table 3 rows by hand, none sealed; 27 text pooled values compared with Table 4, none sealed.
