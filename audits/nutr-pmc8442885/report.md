# Audit Report: Platelets amplify endotheliopathy in COVID-19.

- Work ID: `nutr-pmc8442885`
- Track: `nutrition-epi`
- DOI: `10.1126/sciadv.abh2434`
- PMCID: `PMC8442885`
- Journal: Science advances
- Overall verdict: FINDING_CONFIRMED (two tier-3 descriptive discrepancies in Table 1; both do not affect the headline result)

## Target Work & Canonical Source Anchors

- `pmc_pmc8442885` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8442885&retmode=xml`. The source was read from the cached JATS XML. The PDF was not retrieved, and supplementary tables S1 to S9 were not retrieved.

The paper reports an experimental study of platelets and endothelial cells from patients with COVID-19, with one clinical cohort of 291 hospitalized patients (Table 1, Fig. 5). Its only printed table is the cohort demographics table, Table 1, whose header reads "Overall population (n = 291)". The remaining statistics are in the text and figure legends, including RNA-seq group sizes (7 versus 7 for endothelial cells, 8 versus 10 for platelet transcripts), the 1,288 differentially expressed transcripts (485 down, 803 up), and group sizes for the antiplatelet cohorts (aspirin 63, ticagrelor 49).

## Audited Claims & Verbatim Quotes

Table 1 percentages are printed as n (%) with the cohort denominator 291 in the header. Verbatim quotes used: "Current smoker, n (%) 10 (3.6)"; "Aspirin, n (%) 61 (20.9)"; "Prophylactic dose heparin, n (%) 181 (62.2)"; "Female, n (%) 169 (58.1)"; "Death, n (%) 44 (15.1)"; "Severe disease † , n (%) 107 (36.8)". The footnote for severe disease reads "Severe disease (critically ill)—a composite outcome of ICU, mechanical ventilation, or death."

The text states that "148 (50.9%) had hypertension (Table 1)" and that "169 (58.1%) were female". Both match the Table 1 rows. The text also states that "44 deaths and 54 thrombotic events" occurred, with 22 deep venous thromboses, 11 pulmonary emboli, 8 myocardial infarctions, 6 strokes and 7 other events; those five categories sum to 54, which matches the thrombosis row.

## Deterministic Forensic Verification

Sealed checks: 12 in total (two FINDING_CONFIRMED and ten REPRODUCED_CLEAN), counted from the verify output.

- Two FINDING_CONFIRMED checks, both tier 3 and not affecting the headline:
  1. Aspirin, 61 of 291 patients printed as 20.9 percent. 61/291 = 20.96, which rounds to 21.0. The printed value is 0.06 points from the computed value, beyond the 0.05 half-unit at one decimal. No base of 291 or fewer gives 20.9 (61/d lies within 0.05 of 20.9 only at d = 292), so the miss cannot be explained by a smaller denominator.
  2. Current smoker, 10 of 291 patients printed as 3.6 percent. 10/291 = 3.44, which rounds to 3.4. The printed value is 0.16 points away. Bases from 274 to 281 would give 3.6, but the diabetes row in the same block (76, printed 26.1) reproduces only on 291 (76/281 = 27.0 and 76/280 = 27.1 do not). The smaller base is therefore ruled out for the block as a whole. A base specific to the smoking row, caused by unrecorded smoking status, would also reproduce 3.6, but the paper prints no such base and no footnote mentions one.
- Ten REPRODUCED_CLEAN contingency checks (passing at one decimal on 291): female 169 (58.1); hypertension 148 (50.9); diabetes 76 (26.1); clopidogrel 7 (2.4); death 44 (15.1); ICU 81 (27.8); ventilation 70 (24.1); thrombosis 54 (18.6); severe disease 107 (36.8); and the four-category anticoagulant split 181, 3, 19 and 88, which sums to 291 and reproduces each printed percentage (62.2, 1.0, 6.5, 30.2).

Rows run by hand and not sealed: asthma 26 (8.9), COPD 15 (5.2), coronary artery disease 37 (12.7), hyperlipidemia 75 (25.8) all reproduce on 291 (for example 26/291 = 8.93 and 75/291 = 25.77). These were not sealed because the sealed set was limited to ten passing rows.

Race, unsealed. The six race rows (White 148, African American 42, Hispanic 6, Asian 33, Other 49, Unknown or declined 2) sum to 280, not 291. Their printed percentages (52.9, 15.0, 2.1, 11.8, 17.5, 0.7) reproduce on 280 (148/280 = 52.86, 42/280 = 15.00, 6/280 = 2.14, 33/280 = 11.79, 49/280 = 17.50, 2/280 = 0.71) and not on 291 (148/291 = 50.86). The block's own sum is therefore the table's base for race. The 11 patients outside the race sum are not accounted for in the paper, and the block is one a person can leave unanswered. Under the rules for such blocks this is not a finding by itself, and the six-term sum cannot be bound to a single printed denominator, so the rows are listed here and not sealed.

Clinical composite, unsealed. Severe disease is defined as a composite of ICU, mechanical ventilation or death. The printed counts (ICU 81, ventilation 70, death 44) and the composite 107 are consistent with an overlap between the three, but the overlap is not printed, so no sum check is possible.

Death or thrombosis, unsealed. The text reports that "Death or a thrombotic event occurred in 86 patients". The printed counts of 44 deaths and 54 thrombotic events sum to 98, which implies an overlap of 12 patients. The paper does not print that overlap, so the figure cannot be tested.

Correlation and other text statistics, unsealed. The correlation between platelet-released and plasma MRP8/14 (R = 0.72, P = 0.0037) and the two IL8 and IL6 correlations (P = 0.001 and P = 0.007) do not print the number of paired samples, and the text says the correlations are Spearman rank correlations. Neither a test statistic nor the n is available, so no check is possible. The 1,288 transcripts reproduce as 485 + 803. That is a count sum and is not substantive. The 1,288 transcripts are described in the text as adjP < 0.01, while the Figure 1H legend uses adjP < 0.05; that is a threshold wording difference and is not numeric.

Figures 1 to 6 (images). Adjusted odds ratios and CIs in Fig. 5E, and the volcano and heatmap values in Fig. 1H and I, are drawn in figures and were not read off any image. They are untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the aspirin row, the printed value reproduces only with a base of 292 (61/292 = 20.89, which rounds to 20.9), one patient more than the printed cohort of 291. A base of 292 is one more patient than the printed cohort and is not printed anywhere. The miss is 0.06 percentage points, which is 1.2 times the half-unit at one decimal.

For the smoker row, the printed value would reproduce with 10 of 280 (3.57, which rounds to 3.6) or 10 of 278 (3.60). Base 280 is the race block's sum, but it gives diabetes 27.1 percent instead of the printed 26.1, so it is not the comorbidity block's base. The miss is 0.16 percentage points, which is 3.2 times the half-unit.

The two sealed discrepancies do not change any count, total or sample size stated in the text, and they are descriptive entries rather than inputs to the paper's laboratory comparisons.

## Falsification Checks & Alternative Explanations

- Rounding: the half-unit tolerance at one decimal is 0.05 points. The aspirin miss exceeds it by 0.012. The smoker miss exceeds it by 0.11. Both are counted as findings.
- Denominator: the paper prints 291 in the Table 1 header and the text states 291 patients. The race block reproduces on its own sum of 280, and that smaller base is explained by the block. It does not explain the aspirin or smoker rows: aspirin reproduces on no base up to 291, and the comorbidity block's diabetes row shows that 280 is not the block's base. Missing smoking status alone remains possible and is not stated in the paper.
- Missing data: footnotes do not state missing-data bases for the aspirin or smoker rows. The footnotes define only the oral anticoagulant and severe disease rows.
- Classification: the race and severe-disease rows were examined for definitions that could change the base. The race block is explained by its own sum; severe disease is a composite whose overlap is not printed.

## Limitations & Scope of Verdict

This audit covers the printed values in the cached JATS XML: Table 1, the Results and Discussion text, and the figure legends. The figures were not read as images, and the supplementary tables were not retrieved. The two sealed checks concern a single descriptive table. The verdict does not cover the laboratory comparisons, the RNA-seq or platelet aggregation analyses, the adjusted odds ratios in Fig. 5E, or the interpretation of the findings.
