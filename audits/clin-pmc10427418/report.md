# Audit Report: Zolbetuximab plus CAPOX in CLDN18.2-positive gastric or gastroesophageal junction adenocarcinoma: the randomized, phase 3 GLOW trial.

- Work ID: `clin-pmc10427418`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02465-7`
- PMCID: `PMC10427418`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of PMC10427418, the article reporting the phase 3 GLOW trial of zolbetuximab plus CAPOX against placebo plus CAPOX in previously untreated, locally advanced unresectable or metastatic CLDN18.2-positive, HER2-negative gastric or gastroesophageal junction adenocarcinoma. The article reports 507 randomized patients, 254 allocated to zolbetuximab and 253 to placebo, with an intent-to-treat (ITT) analysis and a safety analysis set of 254 and 249 patients. The primary endpoint is progression-free survival; key secondary endpoints are overall survival and objective response.

- `pmc_pmc10427418` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10427418&retmode=xml` (SHA-256: `d685fc53d2669a5368645cd2713dbcb35372d86172c454b009ffe3d3c2b437e1`)
- `ctgov_nct03504397`, `ctgov_nct03505320`, `ctgov_nct03653507` (`clinicaltrials_json`): the three registry records pinned in the snapshot. The GLOW record (NCT03653507) lists an actual enrollment of 507, matching the randomized total. The other two records describe different studies and were not used for any check.

The precheck counted 10 tables, 6 figures and 12 supplementary items. Only Tables 1 to 3 have machine-readable cell content in the cached XML. Extended Data Tables 1 to 7 are presented as images and are not represented by cell content in the cached XML, so they are recorded as unavailable. The figure images and supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Tables 1 to 3, the results-text percentages that restate counts from those tables or from the patient-flow description, and the three survival comparisons with their hazard ratios, confidence intervals and p values.

The sealed checks quote the following passages. The results text reads "185 of 254 (72.8%) patients in the zolbetuximab arm versus 174 of 249 (69.9%)" for grade 3 or higher treatment-emergent adverse events. The radiographic response paragraph reads "105 of 195 patients; 95% CI" for the ad hoc analysis in patients with measurable lesions, and "ORR was 40.2% (102 of 254 patients" for the investigator-assessed sensitivity analysis. The PD-L1 paragraph reads "225 of 288 (78.1%) patients" for the ad hoc subset. Table 2 prints "No. of patients 108 102" and "42.5 (36.36–48.85) 40.3 (34.22–46.64)" for the objective response rate. Table 1 prints "315 (62.1) 159 (62.6) 156 (61.7)" for male sex. The denominators are printed in the column headers of Table 1 and Table 2.

The methods statements used as falsification quotations are these. "Efficacy endpoints were assessed in the intent-to-treat (ITT) population, which included all randomized patients." "Safety was assessed in the safety analysis set, which included all patients who received at least one dose of any study drug." "PD-L1 expression was evaluated using the Dako PD-L1 IHC 28-8 pharmDx assay" and "As an ad hoc analysis, in patients with measurable lesions, as assessed by an IRC". These sentences state the population behind each denominator, and each check is tied to the population it names.

## Deterministic Forensic Verification

Six contingency checks were sealed, and each is a clean reproduction. Each check pairs the printed numerator with a denominator taken from a printed column header or sentence. Where the check has two rows, the other cell in each row is derived as the denominator minus the numerator, and each derived cell is bound with a difference operation. The six checks cover the male sex row of Table 1 (159 of 254 and 156 of 253, with the overall 315 of 507), the Table 2 objective response rate (108 of 254 and 102 of 253), the investigator-assessed response (102 of 254 and 97 of 253), the grade 3 or higher adverse events (185 of 254 and 174 of 249), the measurable-lesion response (105 of 195 and 100 of 205) and the PD-L1 subset (225 of 288). All six reproduce at the printed decimals.

Beyond the sealed checks, every printed percentage in Table 1 was recomputed. Table 1 has 54 percentage cells. Each one reproduces once the denominator is taken from the column total minus the Missing row in that block. The Lauren classification block uses 506 overall and 253 zolbetuximab patients, and the ECOG block uses 503 overall, 253 zolbetuximab and 250 placebo patients. The Missing rows in the source state these counts, so the denominators are footnote-explained rather than errors. Tables 2 and 3 together have 130 printed percentage cells. All reproduce from their counts with the denominators 254, 253 and 249. The categories of best overall response sum to 210 and 226, equal to the respective totals less the Missing rows.

The results-text statements that restate these counts were checked by hand. The text says 185 of 254 and 174 of 249 patients had grade 3 or higher adverse events, which matches Table 3. The four most common grade 3 or higher events in the zolbetuximab arm are stated as vomiting, anemia, neutrophil count decreased and nausea, and those are the top four rows of Table 3. The patient-flow sentence reports 808 of 2,104 assessed (38.4%), 729 of 1,701 HER2-negative patients (42.9%) and 222 non-randomized patients. Subtracting 222 from 729 gives 507, the randomized total. The deaths sentence reports 318 of 507 (62.7%), with 144 of 254 and 174 of 253 by arm, and 144 plus 174 equals 318.

The three survival comparisons were checked for internal consistency. The printed hazard ratios and confidence intervals give a two-sided Wald p value of about 0.0016 for PFS (printed P = 0.0007), about 0.0004 for investigator-assessed PFS (printed P = 0.0002), and about 0.024 for OS (printed P = 0.0118). These values were derived from the log-scale confidence interval and are listed as derived, not printed. The printed p values are about half the derived two-sided values. The paper does not state whether its p values are one-sided, and it does not state the test used, so these are not kernel failures. They are recorded as inconclusive in the examination inventory, and no finding is sealed for them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic on printed counts. Each sealed check holds the denominator fixed by the column header and recomputes the printed percentage. Under the reading that the printed percentage is the count over that denominator rounded to the printed decimal, all six checks hold. If a different denominator were used, for example a per-protocol count in place of the ITT count, the printed percentages would not reproduce. No printed percentage in the checked tables requires such a denominator.

Sensitivity to rounding was checked for every sealed percentage. For each, the exact value lies within half a unit in the printed last decimal of the printed value. The measurable-lesion response of 105 of 195 is 53.85 percent, which rounds to 53.8 under either half-up or half-even rounding, but it lies only about 0.004 points below the 53.85 boundary. That row is therefore near a rounding threshold, and it reproduces only because the exact value falls below that boundary. The investigator-assessed response of 102 of 254 is 40.16 percent, and the PD-L1 value of 225 of 288 is 78.13 percent. Neither lies near a boundary.

For the survival comparisons, the sensitivity question is whether a different test would reproduce the printed p values. A one-sided Wald test on the same hazard ratio and interval gives values close to the printed p values. This indicates that the printed p values may be one-sided, but the paper does not say so, and the audit cannot confirm it from the article. The survival comparisons therefore remain inconclusive and do not affect the verdict.

## Falsification Checks & Alternative Explanations

For each sealed check, the alternative explanations considered were a different denominator, a different population and a rounding error in the printed value. The denominator alternatives were tested by recomputing the percentage with each printed column total and with the total less the Missing row. Only the column total or the ITT population reproduces the printed values, and the methods sentence for each check names that population. The population alternative was handled by checking each sentence against the denominator it prints itself: 195 and 205 for the measurable-lesion analysis, 254 and 253 for the investigator-assessed analysis.

For the Table 1 percentages with Missing rows, the alternative that the percentages use the full column totals was checked by hand and rejected. For example, 187 of 507 is 36.9 percent, not the printed 37.0, while 187 of 506 is 37.0 percent. The footnote-explained denominators are the only reading that reproduces every printed cell in those blocks.

For the survival p values, the alternatives considered were a stratified log-rank test, a Cox Wald test and a one-sided reporting convention. The paper prints the hazard ratio and confidence interval but not the test statistic, so a two-sided Wald test cannot be confirmed from the article. The one-sided reading is consistent with the printed values but is not stated. No alternative is treated as confirmed.

The inventory also lists two text sentences that could not be sealed because they state counts with comma-separated thousands, such as 2,104 and 1,701. Their arithmetic was checked by hand and matches, and they are not kernel-bound.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML text and the printed Tables 1 to 3 and the results-text sentences listed above. Extended Data Tables 1 to 7 are presented as images in the source and are not represented by cell content in the cached XML, so their values were not checked. The figure images (CONSORT diagram, Kaplan-Meier plots and forest plots) and the supplementary material were not retrieved, so no value read from a figure is used. The registry records were pinned, and the GLOW record's enrollment of 507 matches the randomized total, but no other registry field was compared.

The verdict does not assess the trial design, the choice of endpoints, the adequacy of the statistical analysis plan or the clinical interpretation of the results. It does not test the survival p values beyond the derived comparison described above, because the paper does not report the test statistic or the test used. Those survival values are inconclusive. The verdict is REPRODUCED_CLEAN: every check that could be sealed reproduces, and the remaining items are either arithmetic that matches, unavailable in the cached source, or inconclusive for the reasons given.

Row counts after the last change, counted from the bundle: six checks were run and sealed, and all six reproduce. The examination inventory has 22 rows: 6 pass, 8 explained, 3 inconclusive, 1 untested and 4 unavailable. The rows near a threshold are the measurable-lesion response (53.8 percent, 0.004 points from the rounding boundary) and the two survival p values whose derived values are about half the printed values.
