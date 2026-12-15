# Audit Report: Patient care and clinical outcomes for patients with COVID-19 infection admitted to African high-care or intensive care units (ACCCOS): a multicentre, prospective, observational cohort study

- Work ID: `nutr-pmc8137309`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00441-4`
- PMCID: `PMC8137309`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the 2021 African COVID-19 Critical Care Outcomes Study (ACCCOS) by Biccard and colleagues in The Lancet (DOI 10.1016/s0140-6736(21)00441-4, PMCID PMC8137309). The canonical source anchors are the PubMed Central JATS full-text XML (`pmc_pmc8137309`) and the ClinicalTrials.gov record NCT04367207 (`ctgov_nct04367207`), both recorded with SHA-256 hashes in `source_snapshot.json`.

The JATS record links to a June 24, 2021 Department of Error correction (PMC8225269). Inspection of PMC8225269 shows that the erratum updated only the ACCCOS Investigators list and the supplementary appendix; it did not alter Table 2 or Table 3 in the published article.

## Audited Claims & Verbatim Quotes

Eight deterministic checks were anchored verbatim to Table 2, Table 3, and Results in `proof.json`. Five checks inspect Table 2 `n/N (%)` cells where printed percentages or denominators fail arithmetic conservation: (1) Cardiovascular support ("609/296 (19·4%)"); (2) Respiratory support ("2743/3102 (11·6%)"); (3) Age >67 among patients who died ("452/1480 (19·2%)"); (4) Quick SOFA zero risk factors among survivors ("275/1573 (16·1%)"); and (5) invasive ventilation availability ("2780/3091 (87·7%)"), oxygen mask ("1352/2995 (43·1%)"), and chronic kidney disease ("241/3085 (7·7%)"). Three sibling checks verify Table 2 sex counts and chi-square p value, Table 3 multivariable GLMM odds ratios (illustrated by HIV/AIDS `1·91 (1·31–2·79), p=0·0008`), and alignment with NCT04367207.

## Deterministic Forensic Verification

Five Table 2 contingency checks confirmed arithmetic impossibilities (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), while three sibling checks reproduced cleanly:

1. `chk-t2-cardiovascular-support`: All-patients cardiovascular support prints `609/296 (19·4%)`. A fraction of `609/296` equals `205·74%` (>100%), and `1396 + 1537 = 2933` patients had non-missing outcome subgroup denominators. The printed `19·4%` corresponds to `609/3139 = 19·40%`, indicating a typographical error in the denominator `296`.
2. `chk-t2-respiratory-support`: All-patients respiratory support prints `2743/3102 (11·6%)`, whereas `2743/3102` equals `88·43%` (`88·4%`). The printed `11·6%` is the complement (`359/3102 = 11·57%`), while the subgroup columns (`93·0%` died, `83·9%` survived) are correct.
3. `chk-t2-age-gt67-died`: For patients aged >67 who died, Table 2 prints `452/1480 (19·2%)`. The exact ratio is `30·54%` (`30·5%`), whereas `19·2%` matches the adjacent survivor column (`306/1592 = 19·22%`). Summing the printed died age-quartile percentages gives `88·6%` instead of `100·0%`.
4. `chk-t2-qsofa-zero-survived`: Survivors with zero qSOFA risk factors print `275/1573 (16·1%)` instead of `17·48%` (`17·5%`), causing the survivor qSOFA distribution to sum to `98·6%` rather than `100·0%`.
5. `chk-t2-vent-oxygen-ckd`: Three additional All-patients percentages mismatch their printed fractions: `2780/3091` is `89·94%` (`89·9%` vs `87·7%` printed); `1352/2995` is `45·14%` (`45·1%` vs `43·1%` printed, causing respiratory support categories to sum to `98·0%`); and `241/3085` is `7·81%` (`7·8%` vs `7·7%` printed).
6. `chk-t2-sex-clean` (REPRODUCED_CLEAN): Table 2 sex proportions (`60·6%`, `39·4%`, `60·9%`, `60·6%`) and uncorrected chi-square (`p = 0·8828` vs `0·883` printed) match exactly.
7. `chk-t3-glmm-hiv-clean` (REPRODUCED_CLEAN): Table 3 HIV/AIDS OR `1·91 (1·31–2·79)` yields geometric midpoint `1·912` and 95%-CI Wald `p = 0·000793` vs `0·0008` printed.
8. `chk-registry-nct04367207` (REPRODUCED_CLEAN): NCT04367207 was submitted on April 27, 2020 (before May 2020 recruitment start) with primary outcome In-hospital mortality; the observational enrollment expansion from 2000 estimated to 3140 included (3077 with 30-day mortality status) is disclosed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every error identified in Table 2 is localized to the All-patients column or to a single subgroup percentage cell rather than the underlying counts or statistical tests. Multi-category R x C chi-square p values in Table 2 were recomputed across all eight multi-row blocks (age quartiles `p<0·0001`, BMI categories `p=0·0295` vs `0·030`, organ systems `p<0·0001`, qSOFA `p<0·0001`, respiratory support `p<0·0001`, prone ventilation `p<0·0001`, ventilatory support `p<0·0001`, and intubation `p<0·0001`), and every single one reproduced cleanly from the printed subgroup counts. In Table 3, all 27 multivariable GLMM odds ratios align on the log scale with 95% confidence intervals (Methods: "adjusted odds ratios with 95% CIs") and match their printed Wald p values, indicating that the Table 3 column header ("Odds ratio (97·5% CI)") is a labelling typo for 95% CIs.

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes and missing-data notes for any explanation of the seven `n/N (%)` mismatches. The footnote reports only summary-format conventions and univariate logistic regression construction. No missing-data rule can make `609/296` equal `19·4%`, make `2743/3102` equal `11·6%`, or make `452/1480` equal `19·2%`. For the Table 2 age-quartile, qSOFA, and oxygen-mask errors, the column totals of percentages (`88·6%`, `98·6%`, `98·0%`) independently confirm transcription errors rather than rounding differences. The June 24, 2021 Department of Error (`PMC8225269`) did not revise Table 2.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies specifically to the seven Table 2 descriptive percentage and denominator errors documented above. As noted in `what_still_stands`, the primary 30-day mortality estimate (`1483/3077; 48·2%`), all multi-category Table 2 chi-square p values, the Table 3 GLMM odds ratios and p values, and the prospective NCT04367207 registration remain intact and unaffected by these localized Table 2 transcription errors.
