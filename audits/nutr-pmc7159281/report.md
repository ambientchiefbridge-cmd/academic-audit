# Audit Report: Clinical characteristics and intrauterine vertical transmission potential of COVID-19 infection in nine pregnant women: a retrospective review of medical records

- Work ID: `nutr-pmc7159281`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30360-3`
- PMCID: `PMC7159281`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a retrospective medical-record review of nine pregnant women with laboratory-confirmed COVID-19 pneumonia admitted to Zhongnan Hospital of Wuhan University from January 20 to January 31, 2020, published in The Lancet on February 12, 2020 (DOI `10.1016/s0140-6736(20)30360-3`, cited 4717 times in OpenAlex). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc7159281`, SHA-256 `71dfc6cba4ef51349e087966e197e00f1de12498a7bb1897d97859397951ec5a`). Methods state that continuous variables were expressed as ranges and categorical variables as `number (%)`.

## Audited Claims & Verbatim Quotes

We anchored and verified patient-level counts and summary percentages from Table 1 (`table-wrap[@id='tbl1']`), Table 2 (`table-wrap[@id='tbl2']`), and the single ratio confidence interval cited in Discussion (`sec[@id='cesec80']`). Table 1 reports "Fever on admission No Yes No Yes Yes Yes Yes Yes Yes 7 (78%)", "Post-partum fever Yes Yes Yes Yes Yes No No No Yes 6 (67%)", "Lymphopenia (<10 9 cells per L) No Yes Yes No Yes Yes Yes No No 5 (56%)", and "Elevated C-reactive protein (>10 mg/L) Yes Yes Yes No Yes Yes NA No Yes 6 (75%) ‡" with footnote "Data missing for one patient." Table 2 reports "Low birthweight (<2500 g) No No No Yes No No Yes No No 2 (22%)" and "Premature delivery No No Yes Yes No Yes Yes No No 4 (44%)". Discussion cites H1N1 hospital admission "relative risk 4·3 [95% CI 2·3-7·8]".

## Deterministic Forensic Verification

All four deterministic checks passed with `REPRODUCED_CLEAN`.

1. `chk-cnt-t1-maternal-fevers` (`contingency`). Patient-level indicator columns give 7/9 (77.78% -> 78%) for fever on admission and 6/9 (66.67% -> 67%) for post-partum fever. Verdict: `REPRODUCED_CLEAN`.
2. `chk-cnt-t1-crp-and-lymphopenia` (`contingency`). Patient-level columns give 5/9 (55.56% -> 56%) for lymphopenia and 6/8 (75.00% -> 75%) for elevated CRP after accounting for the single missing (`NA`) patient. Verdict: `REPRODUCED_CLEAN`.
3. `chk-cnt-t2-neonatal-outcomes` (`contingency`). Birthweights <2500 g appear for patients 4 (1880 g) and 7 (2460 g), giving 2/9 (22.22% -> 22%), and gestational ages <37 weeks appear for patients 3, 4, 6, and 7, giving 4/9 (44.44% -> 44%). Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-cited-h1n1-rr` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). The geometric midpoint of 2.3 and 7.8 is 4.236, and its bound-rounding interval [4.175, 4.295] overlaps the printed one-decimal rounding interval [4.25, 4.35]. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the direct mapping from the nine individual patient columns in Tables 1 and 2 to the aggregate `n (%)` summary column. Every row in Table 1 and Table 2 uses `N = 9` except elevated C-reactive protein, where Patient 7 has `NA` and the table footnote explicitly documents missing data for one patient, reducing the denominator to `N = 8` (`6/8 = 75%`). For the cited H1N1 relative risk `4.3 (2.3-7.8)`, the log-scale midpoint is feasible within one-decimal bound rounding, though it sits near the upper edge of the bound-rounding interval (`4.25` to `4.295`).

## Falsification Checks & Alternative Explanations

We checked all remaining rows in Tables 1 and 2 and the prose summaries in Abstract, Research in context, and Results. All remaining Table 1 percentages (`9/9 = 100%`, `4/9 = 44%`, `3/9 = 33%`, `2/9 = 22%`, `1/9 = 11%`, `8/9 = 89%`) match the patient columns. An uncounted minor prose discrepancy appears between the Abstract ("1-min Apgar score of 8-9") and the Research in context panel ("1-min Apgar score of 8-10"); Table 2 shows the nine individual 1-min Apgar scores are `8, 9, 9, 8, 9, 9, 9, 9, 8`, confirming 8–9 as the true range.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the Table 1 and Table 2 patient-to-aggregate counts and percentages and the cited relative risk interval in the JATS full text. Laboratory assay records, chest CT images, and external clinical records were not audited.
