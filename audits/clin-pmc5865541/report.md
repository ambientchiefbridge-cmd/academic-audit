# Audit Report: Twelve-month outcomes of a randomized trial of a moderate-carbohydrate versus very low-carbohydrate diet in overweight adults with type 2 diabetes mellitus or prediabetes.

- Work ID: `clin-pmc5865541`
- Track: `nutrition-epi`
- DOI: `10.1038/s41387-017-0006-9`
- PMCID: `PMC5865541`
- Journal: Nutrition & diabetes

## Target Work & Canonical Source Anchors

- `pmc_pmc5865541` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5865541&retmode=xml`

The source is a Brief Communication reporting 12-month outcomes of a randomized trial. The text states that 34 participants were randomized to the LCK group (very low-carbohydrate arm, n = 16) or the MCCR group (moderate-carbohydrate arm, n = 18). The cached full text contains one table (Table 1, estimated marginal means with 95% confidence intervals from linear mixed-effects models), one figure (Fig. 1, HbA1c by individual), three supplementary files (listed in the cache, not examined here), and one registry identifier (NCT01713764, not checked in this audit).

## Audited Claims & Verbatim Quotes

The Methods state: "For all results involving dichotomous outcomes, we used a two-tailed Fisher exact test to assess significance."

The Results report three dichotomous comparisons, each with a printed p-value. The printed wording and values are:

- Sulfonylurea or DPP-4 inhibitor discontinuation: "all six participants assigned to the LCK group discontinued these medications ... compared with none of the four participants in the MCCR group (p = .005, Fischer's exact test)."
- Metformin discontinuation: "3/10 in the in the LCK group discontinued the medication, compared with 0/12 in the MCCR group (p = .08, Fisher's exact test)."
- Retention: "12-month retention for the LCK group was 14/16 (87.5%) and 15/18 (83.3%) for the MCCR group (p = 1.000)."

The Results also state: "Retention did not differ by intervention group." The Discussion states that the LCK group showed greater reductions in HbA1c and weight at 12 months.

## Deterministic Forensic Verification

Rows run: 3 (`contingency`, each with a two-sided Fisher exact test as stated in the Methods). Rows sealed: 3, once `verify` returns ok. Each row takes the 2x2 counts as printed in the Results text. No values were read off the figure.

Printed values are the counts, percentages, sample size and p-values quoted above. Derived values were computed by the audit script with SciPy's two-sided Fisher exact test:

| Check | 2x2 table (rows: LCK, MCCR) | Printed p | Derived two-sided Fisher p | Agreement |
|---|---|---|---|---|
| Sulfonylurea or DPP-4 discontinuation | [6 discontinued, 0 continued], [0 discontinued, 4 continued] | .005 | 0.0048 | Rounds to printed value |
| Metformin discontinuation | [3 discontinued, 7 continued], [0 discontinued, 12 continued] | .08 | 0.0779 | Rounds to printed value |
| Retention | [14 retained, 2 lost], [15 retained, 3 lost] | 1.000 | 1.0000 | Matches |

Additional derived values, all computed from printed counts: 14/16 = 87.5% and 15/18 = 83.3%, matching the printed percentages to one decimal. The pooled retention (29 of 34) is 85.3%, matching the Results sentence that reports an average of 85.3 percent retained. The group sizes 16 and 18 sum to the printed 34. The medication subgroups also reconcile: 6 + 4 = 10 participants on sulfonylureas or DPP-4 inhibitors, and 10 + 12 = 22 participants on metformin.

All three rows were run and all three match. Each is a separate printed statistic, so none of the three duplicates another. The two-sided test is the one the Methods name; a one-sided test gives different values and was not used.

Table 1 linear mixed-effects estimates were not run as checks. Each estimate-and-interval pair is symmetric around its mean, which is a containment-only property and is not counted. The interaction p-values depend on the covariance of repeated measures and the model's degrees of freedom, neither of which is printed, so they cannot be recomputed from the table. Those p-values are recorded as not reproduced and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The three checks test whether the printed counts yield the printed p-values under the stated test. Under the two-sided Fisher test, the sulfonylurea or DPP-4 table gives 0.0048, which is the only table outcome at or below its observed probability; the printed .005 is the same value rounded. The metformin table gives 0.0779, which rounds to the printed .08. The retention table gives 1.0000, the value printed.

No sensitivity threshold was computed, because all three printed p-values already reproduce from the printed counts. The counterfactual reported here is therefore limited to the printed counts.

The Table 1 mixed-model estimates would require the covariance structure to reproduce their p-values. A counterfactual with a different covariance structure cannot be computed from the printed table.

## Falsification Checks & Alternative Explanations

Alternative explanation for the metformin row: the text says "3/10 in the in the LCK group", which repeats a phrase. The repetition is a wording error and does not change the counts used in the check.

Weight change: the text says the LCK group lost "8.3% of body weight" and the MCCR group lost "3.8%" at 12 months. The Table 1 estimated marginal means give 99.9 kg to 92.0 kg for LCK (7.9% derived) and 97.5 kg to 95.8 kg for MCCR (1.7% derived). The text values may be averages of individual percentage changes, which can differ from percentage changes of group means. Person-level data are needed to resolve this, and the difference is not counted.

Repeated table cell: in Table 1 the MCCR body-weight row shows the identical tuple "95.8 (84.9, 106.6)" at both 6 months and 12 months. The rest of that row and the other rows differ, so this is a repeated cell pair within one row rather than a duplicated whole row. The MCCR body mass index row also prints the same estimate, 36.0, at 6 and 12 months, which is consistent with a plateau in that group. The repeated weight cell is noted for a reviewer to check against the source data, and it is not counted as a finding.

Missing outcomes: the Results describe 14 of 16 and 15 of 18 retained participants. The retention 2x2 table uses those counts directly, so no missing-data adjustment was applied in the checks above.

Medication table: the text reports 6 of 6 LCK and 0 of 4 MCCR discontinuing sulfonylurea or DPP-4 inhibitors, and these counts sum to the 10 participants described. The Abstract states the same comparison differently, as 6/10 in the LCK group against 0/6 in the MCCR group with p = .005. Those Abstract counts give a derived two-sided Fisher p of 0.0338, not .005, while the Results counts (6 of 6 against 0 of 4) give 0.0048. The Results text is explicit about the group sizes and reproduces the printed p, so the check uses the Results counts. The Abstract wording is recorded as a text-level discrepancy contradicted by the Results, and it is not counted.

Table 1 interaction p-values: the text states that LDL cholesterol increased more in LCK at 6 months and that the triglyceride-to-HDL ratio differed at 12 months. Table 1 prints p = .003 for LDL at 6 months and p = .022 for the ratio at 12 months, consistent with the text. Those statements were not counted as checks.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three dichotomous comparisons in the Results text, each with a printed Fisher exact p-value, plus the retention percentages and sample size. It confirms that the printed counts reproduce the printed p-values under the two-sided Fisher test that the Methods name. It does not verify the randomization, the mixed-model estimates in Table 1, the weight-change percentages, the supplementary tables, or the registry entry. The three supplementary files were not examined.

Values printed in the source were used as given. Derived values (Fisher p-values, percentages, pooled retention, and percentage changes from the estimated marginal means) were computed by the audit script from printed values. No values were read off the figure.
