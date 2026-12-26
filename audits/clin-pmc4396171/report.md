# Audit Report: A phase Ib multiple ascending dose study of the safety, tolerability, and central nervous system availability of AZD0530 (saracatinib) in Alzheimer's disease.

- Work ID: `clin-pmc4396171`
- Track: `clinical`
- Journal: Alzheimer's research & therapy (published 2015-04-14)
- Trial registration cited in the text: NCT01864655

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC4396171, cached with the source snapshot. The article reports a four-group, randomized, double-blind, placebo-controlled phase Ib trial of 24 participants (placebo, 50 mg, 100 mg and 125 mg of AZD0530, six per group, four weeks of dosing). The XML carries two tables, Table 1 (subject characteristics and efficacy assessments) and Table 2 (participants with adverse events by group), and three figures. The figures and the supplementary material were not downloaded. The cached registry record for NCT01864655 was used only for the date comparison noted below. The source anchors are the PMC XML and the table-wrap elements for Table 1 and Table 2.

## Audited Claims & Verbatim Quotes

1. Baseline paragraph: "Of the 24 subjects, 61% were female, with age ranging from 55 to 86 years (mean ± SD, 73 ± 7) (Table 1); 96% of subjects were Caucasian." Sealed as chk-1 (61%) and chk-2 (96%), and the overall age mean and SD as chk-3.
2. Baseline paragraph: "Mean score on the MMSE at baseline was 22.2 (±3)." Sealed as chk-4, with the Table 1 MMSE baseline row as the group values.
3. Table 1, Age row: "Age 72.6 ± 9.5 72.6 ± 4.4 71.5 ± 4.9 4.6 ± 7.9 0.57 † 0.19". The F and P pair is recomputed in the unsealed list below.
4. Table 1 footnote: "F and P values are for analysis of covariance, controlling for baseline score."
5. Table 2 adverse-event counts, including "Any adverse event* | 3 | 4 | 5 | 4 | 16".
6. Participant flow: "Thirty-one subjects were screened, with 24 meeting eligibility criteria. Seven subjects were excluded as follows."

## Deterministic Forensic Verification

Rows run: four sealed checks (chk-1 to chk-4). Rows sealed: four. Findings sealed: three (chk-1, chk-3 and chk-4). Passing rows sealed: one (chk-2). The age F and P pair and the other Table 1 F and P rows were recomputed by hand but could not be sealed, as explained below.

Percentage findings. The baseline paragraph gives 61% female for 24 subjects. No whole count out of 24 gives 61%: 14/24 is 58.3% and 15/24 is 62.5% (derived). The percentage is therefore arithmetically impossible at this denominator (chk-1, GRIM). The sex row of Table 1 sums to 13 female participants (3 + 5 + 2 + 3, derived), which is 54.2%. The statement "96% of subjects were Caucasian" is consistent with 23 of 24, which is 95.8% (chk-2, GRIM pass).

Subgroup findings. The overall baseline age of 73 years with SD 7 does not agree with the four printed group means, which are unadjusted and have n = 6 each. Their mean is 55.3 years (derived), a gap of 17.7 years against a rounding allowance of 1.0 year (chk-3). The printed SD of 7 also falls outside the feasible range for these group values, about 30.1 to 31.2 (kernel output). The overall baseline MMSE of 22.2 does not agree with the printed group means, whose mean is 21.8 (derived), a gap of 0.4 against an allowance of 0.1 (chk-4). The printed overall SD of 3 is consistent with the group values.

Sibling variables. The conservation test needs a printed overall value. Age and MMSE have one in the text, and sex has a percentage (chk-1). Education, weight, ADAS-cog, ADCS-ADL, CDR-SOB and NPI have no printed overall value, so the test was not applicable to them.

Unsealed rows, with reasons. The Table 1 F and P pairs were recomputed by hand, but the F test needs numerator and denominator degrees of freedom bound to printed values, and the paper prints no degrees of freedom. The derived values cannot be bound to a printed token, so these rows are not sealed. Recomputed results: the age pair (F = 0.57, printed P = 0.19) gives P = 0.641 on F(3, 20), with an interval of 0.638 to 0.644 over the printed F rounding. That is a discrepancy, and it is not explained by the other degrees of freedom: F(3, 19) gives 0.642. The six other baseline rows reproduce on F(3, 20) at printed precision (education 0.488, weight 0.281, MMSE 0.604, ADAS-cog 0.193, ADCS-ADL 0.580, CDR-SOB 0.881). The change rows reproduce: MMSE 0.128 and ADAS-cog 0.300 on F(3, 19), and ADCS-ADL 0.115 and CDR-SOB 0.084 on F(3, 18). The footnote values for excluding AZD026 reproduce: MMSE F = 2.07 gives 0.1401 on F(3, 18), and ADAS-cog F = 1.05 gives 0.3946 on F(3, 18), which overlaps the printed 0.393 through F rounding. The NPI rows carry only Kruskal-Wallis P values (0.37 and 0.09), and the H statistics are not printed, so they were not tested.

Table 1 also allows a one-way analysis of variance to be rebuilt from the printed group means and SDs (n = 6 each). This was done by hand and is not sealed, because no kernel check takes these inputs. Education gives F = 0.83 (printed 0.84), MMSE 0.62 (0.63), ADAS-cog 1.75 (1.73), ADCS-ADL 0.72 (0.67) and CDR-SOB 0.21 (0.22). Two rows fail by a wide margin. Weight gives F = 39.9 against the printed 1.37, because the placebo mean is printed as 6.88 kg next to means of 65.4 to 79.6 kg; with 68.8 kg the result is F = 1.37 and P = 0.28, exactly as printed, so the decimal point appears to be misplaced. Age gives F = 140 with the printed 4.6. Replacing 4.6 with 74.6 gives F = 0.20 and P = 0.89, which matches neither the printed F of 0.57 nor the printed P of 0.19.

Count sums that reconcile, recorded but not treated as substantive checks: the Table 2 row totals equal the sum of the four group columns in all 23 rows; 31 screened equals 24 eligible plus 7 excluded; 24 randomized equals 18 plus 6; each Table 1 group has six participants.

Not tested, with reasons. The Fisher exact comparisons behind the abstract's no-difference claim were not recomputed, because the kernel computes Fisher P only for 2 x 2 tables. The integer-valued GRIM scan of the n = 6 means depends on item scoring that the paper does not state. Under integer scoring, the ADAS-cog means 20.6, 21.6, -1.6, -1.4 and 1.4, and the age means 72.6 and 4.6, have no integer sum, so they are not treated as findings. The 125 mg ADCS-ADL values of 66.4 and 1.6 are consistent with n = 5, as the footnote states for AZD026.

Other observations, not numeric checks: the randomization sentence names the study drug "AZD0350", and the Table 2 header reads "AZD0539". The registry record for NCT01864655 shows a first submission date of 2013-05-08, while the Methods state "Registered 12 June 2014". A date comparison has no kernel mode in this audit, so it was recorded and not run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity of the percentage. A printed 61% with n = 24 would need 14.6 to 14.8 participants, and no whole number lies in that range. The nearest whole counts give 58.3% (14) and 62.5% (15), so rounding cannot reach the printed value.

Sensitivity of the subgroup means. The overall age mean would reproduce from the printed group means only if the 125 mg mean lay between about 73.3 and 77.3 (derived: the total of 24 × 73, allowing 0.5 either way, less the other three group totals, divided by six). A value such as 74.6 falls in that range. The paper does not state such a value, and the printed 4.6 is inconsistent with the stated age range of 55 to 86 years. The overall MMSE mean would reproduce if it were 21.8 instead of 22.2. The printed overall value equals the 100 mg group mean, and the paper does not state how the overall value was computed.

Sensitivity of the unsealed F row. The age pair would reproduce P = 0.19 only at an F value of about 1.75 on F(3, 20). The printed F of 0.57 is far from that value, so the mismatch does not depend on rounding.

## Falsification Checks & Alternative Explanations

For chk-1 (61% female), the alternatives were a different denominator, a subset count, and missing sex data. The paper states 24 subjects, six per group, and no missing sex data. A denominator of 23 gives 13/23 = 56.5%, which does not match. A denominator of 28 would give 17/28 = 60.7%, but the paper states 24 subjects, so that is not a benign alternative.

For chk-3 and chk-4 (subgroup means), the alternatives were a different subgroup n, missing data, and an unstated covariate adjustment. The paper states n = 6 per group and gives no missing data or adjustment for the baseline summaries. The printed Table 1 group values were used as printed. The rounding allowances are 1.0 year for age and 0.1 point for MMSE, both derived from the printed decimals.

For the unsealed age F and P pair, the alternatives were the covariate-adjusted and completer degrees of freedom (F(3, 19) and F(3, 18)), which give 0.642 and 0.65 and do not reproduce 0.19, and a chi-square or Kruskal-Wallis reading of the same statistic, which gives 0.90. No printed exclusion applies to baseline age, because the footnote exclusion concerns week-4 values only.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on three sealed findings, each a deterministic mismatch between printed baseline values in the Results text and Table 1. None of them is used in the printed efficacy or adverse-event statements. The audit did not recompute the safety comparisons, which need Fisher tests on 2 x 2 tables that are not printed as statistics, and it did not examine the pharmacokinetic, PET, sCTX or Abl kinase assay data. The figures, the supplementary material and the individual-participant data were not downloaded. The F and P rows are recorded as unsealed because the degrees of freedom cannot be bound to printed values, so the verdict does not cover them as sealed checks. The verdict covers the printed numbers in the cached XML and the stated registry identifier only.
