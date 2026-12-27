# Audit Report: Real-World Adherence and Discontinuation of Glucagon-Like Peptide-1 Receptor Agonists Therapy in Type 2 Diabetes Mellitus Patients in the United States.

- Work ID: `nutr-pmc7708309`
- Track: `nutrition-epi`
- DOI: `10.2147/ppa.s277676`
- PMCID: `PMC7708309`
- Journal: Patient preference and adherence

## Target Work & Canonical Source Anchors

The target is a 2020 retrospective cohort study in Patient Preference and Adherence. It uses claims data from the Optum Clinformatics Data Mart, a single closed health insurance plan. The cohort is adults with type 2 diabetes who initiated an injectable GLP-1 receptor agonist during the index period. The Table 1 total is N = 4791. The Results sentence on adherence reports that 3709 patients had at least two prescription claims, while the Abstract reports 3907 patients with two or more claims. The audit used the full-text JATS record as the canonical anchor: `pmc_pmc7708309` (`jats_xml`, retrieved from the NCBI efetch endpoint; SHA-256 `16781af9531daffce36257a0fba7c9dead48f8af3d439c1da0577418fd405c7d`). No supplement was retrieved, and the figures were not digitised.

## Audited Claims & Verbatim Quotes

The audit covered the printed counts and percentages in Table 1, the 12- and 24-month discontinuation percentages by age and dosing, the adherence cohort size, the total cohort size stated in the Discussion, and one laboratory mean reported in the text and in Table 1.

The key quotations, each taken from the retrieved record, were these. The Abstract states that "A total of 4791 T2DM patients had ≥1 and 3907 had ≥2 GLP-1 RA prescription claims." The Results state that "Among these patients, 3709 (81.5%) had at least two prescription claims to assess adherence." The Discussion states that "from the total cohort of 4709 patients in this study, 18.5% did not have a second prescription claim in their records." The Results state that "Overall, 47.7% of the cohort discontinued GLP-1 RA therapy by 12 months of follow-up." For the 24-month figures, the paper states that "After 24 months of follow-up, 70.1% of patients overall discontinued therapy." The laboratory text gives the mean triglyceride as "200 mg/dL, standard deviation [201.2]", while Table 1 prints a triglyceride mean of 200.9 for the 1887 patients with a result. The statistical methods name the chi-square test as the test used for differences between groups.

## Deterministic Forensic Verification

Nine checks were run with the deterministic kernel. Three are discrepancies and six reproduce cleanly.

The Results adherence count was tested first. The printed 3709 with the printed 81.5% and the Table 1 denominator of 4791 gives 77.4%, not 81.5%. The kernel flags this as a percentage mismatch (`chk-res-adherence-n-3709-pct-815`, CONTINGENCY_MARGIN_IMPOSSIBILITY). The Abstract's 3907 gives 81.5% on the same denominator, so the printed percentage matches 3907.

The Discussion's total cohort was tested against Table 1 as a matched claim (`chk-disc-total-cohort-4709-vs-4791`). The Discussion gives 4709, while Table 1, the Results and the figure captions give 4791. The Discussion sentence's 18.5% matches 4791 and 3907 ((4791 - 3907) / 4791 = 18.45%), not 4709.

The Results triglyceride mean was tested as a matched claim (`chk-trig-mean-200-vs-table-200p9`). The text prints 200 and Table 1 prints 200.9 for the same subset of 1887 patients, with the same standard deviation of 201.2. A whole-number value would reproduce the table only if the table value lay between 199.5 and 200.5.

The remaining checks reproduce. The Table 1 age block (`chk-t1-age-block-pct-pass`) sums to 4791 and reproduces 77.2, 18.8 and 4.1 percent at one decimal. The dosing block (`chk-t1-dosage-block-pct-pass`) sums to 4791 and reproduces 66.2 and 33.8 percent. The sixteen comorbidity rows (`chk-t1-comorbidity-rows-pct-pass`) are yes/no items rather than a partition, so they were not summed; each count divided by 4791 reproduces its printed percentage at one decimal.

Three discontinuation checks used age-weighted and dosing-weighted means of the printed subgroup percentages, with the Table 1 subgroup counts as weights. The 12-month age weighting gives 47.66 against a printed 47.7 (`chk-disc12-age-weighted-pass`). The 24-month age weighting gives 70.12 against a printed 70.1 (`chk-disc24-age-weighted-pass`). The 24-month dosing weighting gives 70.09 against a printed 70.1 (`chk-disc24-dosing-weighted-pass`). All three reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows where the two adherence-cohort counts enter the paper. The Abstract and Figure 2 caption use 3907 patients with two or more claims, and the Results sentence uses 3709. The printed 81.5% share is reproduced by 3907 and not by 3709. If the adherence denominator were 3709, the printed 81.5% would require a total cohort of about 4548 to 4554, which Table 1 does not show. The most economical reading is that the Results sentence carries a transcription error in the count, and the percentage and the Abstract agree on 3907.

The Discussion's 4709 behaves in the same way. If the cohort were 4709, the 18.5% share without a second claim would correspond to about 3838 patients with two claims, which matches neither 3907 nor 3709. The 4791 total is the value that reproduces the printed percentage. The triglyceride mean is a smaller discrepancy: a difference of 0.9 mg/dL in a mean of about 200 mg/dL is about half a percent, but it is still outside what rounding of a value printed to one decimal would allow.

The discontinuation subgroup weighting does not change the headline results. Weighting the age-specific 12-month and 24-month figures by the Table 1 counts recovers the overall 47.7% and 70.1%, and weighting the dosing-specific 24-month figures recovers 70.1%. These results mean the discontinuation percentages that carry the paper's conclusions are internally consistent with the printed cohort. The discrepancies sit in the adherence count, the Discussion's cohort total and one laboratory mean, all of which are secondary to the main discontinuation estimates.

## Falsification Checks & Alternative Explanations

For the adherence count, the main alternative is that the Results and Figure 2 describe two different subgroups. The Results sentence and the Figure 2 caption refer to the same adherence population, and the paper states that adherence was assessed only among patients with two or more prescription fills. No table or footnote defines a 3709 group, and the Abstract uses 3907. A different subgroup would need its own printed denominator, and none is given.

For the Discussion's 4709, the alternative is that a second analysis population was used for the limitations paragraph. No such population is described in the Methods or Results, and the Table 1 and figure captions consistently use 4791. The Discussion's own 18.5% fits 4791, which points to a typographical error in the total rather than a different cohort.

For the triglyceride mean, the alternative is that the text reports a truncated or differently rounded value of the same mean. The standard deviation and the subset size match between text and table, so a different subset is unlikely. Truncating 200.9 would print 200, but the table's other means are printed to one decimal, so truncation would be a different convention from the rest of the table and the explanation is weak.

The passing contingency checks cite the chi-square sentence in the Methods as their methods quote. That sentence names the test family but not the proportion calculation, so the Table 1 percentages are read as ordinary proportions of the printed denominator, which is the only reading that the figures support.

## Limitations & Scope of Verdict

The audit is limited to the text, tables and abstract of the retrieved full-text record. The figures were not digitised, so the Kaplan-Meier curve, the bar charts of adherence by subgroup and the Figure 2 and Figure 4 percentages were not checked. No supplement was retrieved. The subgroup adherence and discontinuation values that depend on denominators not printed in the text were marked inconclusive rather than sealed. The sensitivity analysis with a 120-day gap prints 44.6% at 12 months and 67.4% at 24 months without counts, so it could not be recomputed.

One p value difference is unsealed. For age at 24 months the Abstract gives p<0.001, while the Results give p=0.01 after the three age-group percentages. A chi-square on counts derived from the printed percentages and Table 1 sizes gives a p far below 0.001, which agrees with the Abstract. The Results do not say whether p=0.01 is the overall test or one pair of age groups, and the adherence paragraph attaches p values to single pairs, so the two values are not clearly the same quantity. Both are below 0.05.

The subgroup weighting checks assume that each printed subgroup percentage applies to the Table 1 subgroup count. The paper does not state this directly, and the Results text describes discontinuation with a 65-74 category while Table 1 uses 65-75. The difference does not change the reproduced values, but it is a limit on the match between the two sources.

The verdicts describe the printed numbers and whether they can be reconciled with each other. They do not establish whether the underlying claims data were analysed correctly, and they do not assess the clinical or policy interpretation. The discrepancies are sealed at tier 2 and tier 3, so the headline discontinuation estimates are not affected. Anyone relying on the adherence cohort size or the Discussion's total should check the printed values against the journal's corrected version if one exists.
