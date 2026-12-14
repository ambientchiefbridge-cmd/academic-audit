# Audit Report: A randomized controlled cross-over trial and cost analysis comparing endoscopic ultrasound fine needle aspiration and fine needle biopsy.

- Work ID: `appl-pmc4874800`
- Track: `applied-econ`
- DOI: `10.1055/s-0042-106958`
- PMCID: `PMC4874800`
- Journal: Endoscopy international open

## Target Work & Canonical Source Anchors

- `pmc_pmc4874800` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4874800&retmode=xml` (cached as `PMC4874800_fullText.xml`)

The target is a multicenter trial of endoscopic ultrasound tissue acquisition for solid pancreatic and non-pancreatic masses. The Methods describe a prospective, randomized, cross-over design at four tertiary centers. The sample-size statement sets 70 patients per arm, and Table 2 prints 70 patients for each of EUS-FNA and EUS-FNB. Table 3 reports diagnostic yield and specimen adequacy by arm and by lesion type, together with the crossover salvage counts (28 patients crossed from FNA to FNB and 12 from FNB to FNA). Supplementary Table 1 lists final diagnoses for 73 pancreatic and 67 non-pancreatic lesions. Table 4 and a decision-analysis tree with Monte Carlo output provide the cost analysis.

The audit used only the cached JATS XML and the table and text content extracted from it. No figure image was read. The tornado diagram and the two-way sensitivity figures in the supplement were not read, so no value from them is used. The statistical test named for the crossover counts is not stated, so those p-values are not recomputed here.

## Audited Claims & Verbatim Quotes

The checkable claims are the overall and pancreatic diagnostic-yield comparisons in Table 3 (printed p = 0.002 and p = 0.19), and the reconciliation of lesion totals between Table 2 and Supplementary Table 1 (pancreatic 73 and non-pancreatic 67). The Table 3 row reads as follows in the source: Diagnostic yield (n, %) 47/70 (67.1) and 63/70 (90) with p = 0.002, and Pancreatic 29/37 (78.4) against 33/36 (91.7) with p = 0.19. The Supplementary Table 1 headings read Pancreatic lesions (n = 73) and Non-pancreatic lesions (n = 67). Each quoted string was located with the desk quote tool and is stored verbatim in the proof bundle.

## Deterministic Forensic Verification

Four checks were counted. Two use the contingency kernel on the printed 2x2 counts from Table 3, and two use the supplement-conservation kernel to reconcile printed lesion totals with the mutually exclusive categories in the supplement.

- Check chk-1, overall diagnostic yield, 47/70 against 63/70. The printed p = 0.002. The derived p is 0.0020 with the continuity-corrected chi-square statistic and 0.0017 with Fisher's exact test. The uncorrected chi-square gives 0.0010. Consistent with the printed value at the three-decimal level under the corrected and exact tests.
- Check chk-2, pancreatic diagnostic yield, 29/37 against 33/36. The printed p = 0.19. The derived p is 0.190 with Fisher's exact test, which matches. The continuity-corrected chi-square gives 0.208 and the uncorrected gives 0.113.
- Check chk-3, pancreatic categories in Supplementary Table 1. The eight printed categories (42, 9, 9, 6, 1, 1, 1, 4) sum to 73. The main-text pancreatic total is 37 plus 36 from Table 2, which is also 73. The sums agree, and zero exclusions are declared.
- Check chk-4, non-pancreatic categories in Supplementary Table 1. The sixteen leaf categories sum to 67. The main-text non-pancreatic total is 33 plus 34 from Table 2, which is also 67. The sums agree, and zero exclusions are declared. The category headed Adenocarcinoma carries no count of its own and was not added.

Derived values were computed with SciPy. Printed values are the counts, percentages and p-values in the tables.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counted checks do not require a counterfactual value because each printed statistic reproduces from its printed inputs. For chk-1 the printed p-value would be reproduced by the corrected or exact test. For chk-3 and chk-4 the printed totals are reproduced exactly by the category sums.

Several printed values were not counted. Each of the following is a discrepancy that does not change a significance decision, or falls within the tolerance that the rules allow.

- Overall specimen adequacy, 42/70 against 58/70, printed p = 0.006. The derived p is 0.0050 with the corrected chi-square, 0.0047 with Fisher's exact test, and 0.0028 uncorrected. The printed value lies above all three derived values, and the decision (below 0.05) is unchanged.
- Non-pancreatic diagnostic yield, 18/33 against 30/34, printed p = 0.006. The derived p is 0.0053 with the corrected chi-square and 0.0029 with Fisher's exact test. The difference from the printed value is about 0.02 percentage points, within the 0.2-point tolerance.
- Non-pancreatic specimen adequacy, 17/33 against 28/34, printed p = 0.019. The derived p is 0.0152 with the corrected chi-square, 0.0096 with Fisher's exact test, and 0.0072 uncorrected. The decision is unchanged.
- Pancreatic specimen adequacy, 25/37 against 30/36, printed p = 0.19. The derived p is 0.197 with the corrected chi-square and 0.175 with Fisher's exact test. The decision is unchanged.
- Sex by arm, 34/70 against 40/70, printed p = 0.24. The derived p is 0.310 uncorrected and 0.397 corrected. The decision is unchanged.
- Caucasian by arm, 43/70 against 44/70, printed p = 0.13. The derived p is 0.862 uncorrected and 1.000 corrected. The printed value is much smaller than any derived value, but both sides are non-significant, so the decision is unchanged. This is recorded as a discrepancy and is not counted.
- Printed percentages 82.8 (for 58/70, derived 82.86) and 67.5 (for 25/37, derived 67.57) match a truncation pattern and were not counted. The printed 10.5 percent for 7/67 derives to 10.45 percent, a difference of about 0.05 points, within tolerance.
- The crossover p-values (27/28 with printed p = 0.0003, and 5/12 with printed p = 0.99) name no test. A two-sided binomial test against 0.5 gives derived p values of 2.2e-07 and 0.77, which do not reproduce the printed values, but the methods section names McNemar's test for paired data without giving the discordant counts, so these values were not counted.

Table 4 prints incremental costs of $612 (pancreatic) and $995 (non-pancreatic). These equal the printed differences between $2538 and $1926, and between $2926 and $1931, so they are arithmetically consistent. They are derived arithmetic and are not kernel checks.

## Falsification Checks & Alternative Explanations

The first alternative for the contingency checks is that a different test was used. The Methods name a chi-square test for categorical variables, and the overall p-value reproduces under the continuity-corrected and exact tests. The pancreatic p-value reproduces under Fisher's exact test but not under the other two, so it is compatible with an exact test on a small cell. Because the pancreatic result is not significant under any of the three, the choice does not change the conclusion.

The second alternative is that subgroup denominators were altered. Table 2 prints 37 pancreatic and 36 pancreatic participants by arm, and 33 and 34 non-pancreatic. These match the Supplementary Table 1 totals of 73 and 67 exactly, which argues against a missing or extra subgroup denominator.

The third alternative concerns the Monte Carlo cost and outcome outputs, which report mean costs with confidence intervals and counts of confirmed diagnoses (for example 988 and 921 patients for pancreatic masses under the two strategies). These depend on model inputs and random seeds that are not fully printed, so they were not recomputed and no check is asserted for them.

The fourth alternative concerns the decision model's probability inputs in Table 1. Those values are printed and could be combined into an expected-cost calculation, but the tree structure, the pass-count rules, and the cytology-technician cost allocation are described only in the figure and Methods text, so a deterministic recomputation of Table 4 was not attempted.

## Limitations & Scope of Verdict

The verdict covers four counted checks. Two are contingency checks on printed 2x2 counts from Table 3 and two are count-sum reconciliations of printed lesion totals with the supplement categories. It does not assess the trial's randomization, its blinding, the cross-over washout, the decision model, or the cost inputs. Those components depend on the model inputs and on figure-based sensitivity analyses that were not recomputed.

The crossover p-values and the Monte Carlo outputs were not counted because the test or the model is not fully specified in the printed text. The track label from the scaffold is applied-econ, while the paper is primarily a clinical trial with a decision-analytic cost component; the verdict is scoped to the printed counts and the printed p-values for those counts.

Several printed p-values in Table 2 (sex, race, and lesion-type distributions by arm) and in Table 3 (specimen adequacy) differ from recomputed values, but none changes a significance decision and none is counted. They are listed above so that a reader can check them against the original.
