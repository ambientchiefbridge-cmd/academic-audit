# Audit Report: A phase 1 clinical trial of the sigma-2 receptor complex allosteric antagonist CT1812, a novel therapeutic candidate for Alzheimer's disease.

- Work ID: `clin-pmc6352291`
- Track: `clinical-trials`
- DOI: `10.1016/j.trci.2018.11.001`
- PMCID: `PMC6352291`
- Journal: Alzheimer's & dementia (New York, N. Y.)

## Target Work & Canonical Source Anchors

- `pmc_pmc6352291` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6352291&retmode=xml` (SHA-256: `843e1085a1cb5d234f76f11b22925493d7b063836cf068b0aefbc4e23e550e17`)

The target is an open-access phase 1 report of CT1812 (Elayta) in healthy volunteers, published in 2019. The study had two parts. Part A was a single ascending dose study with 54 subjects randomized across seven cohorts, and part B was a 14-day multiple ascending dose study with 39 subjects randomized across four cohorts (three younger cohorts and one cohort aged 65 to 75 years). The article prints three tables: Table 1 (plasma pharmacokinetic means), Table 2 (treatment-emergent adverse events in part A) and Table 3 (treatment-emergent adverse events in part B). It also cites two figures and three supplementary tables. The supplementary tables were not present in the cached full text, so no value from them was used.

Every number in this report is one of three kinds. Printed values were copied from the JATS table cells or running text. Derived values were computed in Python from printed values, and the derivation is stated where it is used. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The text reports subject counts with percentages for each safety summary. Part A states that treatment-emergent adverse events were reported for "18 of 42 subjects (43%)" on CT1812 and for "2 of 12 subjects (17%)" on placebo. Part B states that they were reported for "25 of 31 subjects (81%)" on CT1812 and "6 of 8 subjects (75%)" on placebo. Each of these statements has a matching row total in Table 2 or Table 3.

The enrolment and cohort sizes are stated in the text. Part A states that "a total of 54 subjects were enrolled and randomized to treatment." Part B states that "a total of 39 subjects were enrolled and randomized to treatment," and that in the elderly cohort "9 subjects were treated (7 CT1812, 2 placebo), as one subject withdrew before dosing." The cohort design in the methods section states that each part A cohort had six drug-treated and two placebo-treated subjects, plus a seventh fed cohort of six drug-treated subjects, and that each part B younger cohort had eight drug-treated and two placebo-treated subjects.

The text also makes pharmacokinetic and age comparisons. These are discussed under the falsification section and were not counted.

## Deterministic Forensic Verification

Four checks were run. All four reproduce, and all four are substantive, because each is a count-sum or denominator reconciliation whose printed values reproduce.

1. `contingency` on Table 2 (part A). The table has three printed rows (All TEAEs, Headache, Nausea) and ten columns: seven single-dose cohorts (10, 30, 90, 180, 450, 1120 mg, and fed 90 mg), the total active column (n = 42), the pooled placebo column (n = 12) and all subjects (n = 54). Twenty-one printed percentages were recomputed from their count and column denominator. All twenty-one reproduce at zero decimal places. Blank cells were read as zero and were not used as percentage inputs.

2. `contingency` on Table 3 (part B). The table has ten printed rows and nine columns: the three active dose cohorts of the younger group, the younger placebo group (n = 6), the elderly active cohort (n = 7), the elderly placebo group (n = 2), total active (n = 31), total placebo (n = 8) and grand total (n = 39). Sixty-three printed percentages were recomputed, and all sixty-three reproduce at zero decimal places. Blank cells were read as zero.

3. `supplement_conservation` (denominator conservation) for part A. The main-text total of 54 equals the sum of the eight printed column denominators in Table 2 (six for each of the seven single-dose cohorts, and twelve for pooled placebo). Declared exclusions were zero.

4. `supplement_conservation` (denominator conservation) for part B. The main-text total of 39 equals the sum of the six printed column denominators in Table 3 (8, 8, 8, 6, 7 and 2). Declared exclusions were zero.

Two further sums were computed as assertions in the working script and passed. In Table 3, each row's three active dose columns and elderly active column sum to the total active column, each placebo pair sums to total placebo, and total active plus total placebo equals the grand total. In Table 2, the seven active columns sum to the total active column, and total active plus placebo equals all subjects. Neither table has two identical rows.

Several printed percentages lie exactly on a half unit. For example, 1 of 8 is 12.5 percent and is printed as 13 percent. Twenty of the 84 printed percentages in the two tables are of this kind. They reproduce under round-half-up, and the kernel accepted them. They do not reproduce under round-half-to-even, and this is noted as a convention dependence, not as a discrepancy.

Derived values from Table 1 were computed for context only and are not checks. The single-dose plasma Cmax, using the six arithmetic means printed for 10 to 1120 mg, has a log-log slope of about 1.19 against dose. The corresponding AUC0-inf slope is about 1.12. The paper describes these as slightly greater than dose proportional, which is consistent with these slopes. The authors' estimate comes from a regression on individual subject data, so these derived slopes are not a reproduction of the reported estimate.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for a rounded percentage is which counts would reproduce it. For a printed integer percentage p and denominator d, a count k reproduces when the value of k divided by d, times 100, lies in the half-open interval from p minus 0.5 to p plus 0.5. For d = 8, the printed value 13 percent is reproduced by counts whose percentage lies in [12.5, 13.5), which is exactly one count of 1 (12.5 percent) at the lower boundary. A round-half-to-even convention would instead give 12 for 1 of 8. The same dependence applies to every one of the twenty half-unit cells listed in the verification section, so the convention is stated here and the cells are not treated as discrepancies.

For the enrolment check, a different denominator would not reproduce the printed row totals. If the withdrawn elderly subject were counted among the 39 randomized, the treated subjects in part B would be 38, not the 39 printed as the grand total. The printed table therefore fixes the denominator at 39 treated subjects, and the sum reproduces only under that reading.

## Falsification Checks & Alternative Explanations

Each check carries a verbatim methods quote. For the two contingency checks, the quote is the methods description of cohort sizes. For the two conservation checks, the quote is the sentence giving the enrolment total. Each of the four checks rests on a whole table or a whole set of cohort denominators, not on a single printed statistic.

The first alternative explanation is that blank table cells are not zeros. The blank cells are the cells of the table where no percentage is printed, and summing the printed cells reproduces the printed totals only if the blanks are zeros. That reproduction is itself evidence for the zero reading.

The second alternative is that the part B enrolment wording is loose. The text says that 39 subjects were "enrolled and randomized," but it also says that one elderly subject withdrew before dosing, and the printed treated denominators sum to 39. Under the printed tables, 39 is the treated count. Read literally, the enrolment sentence would imply 40 randomized subjects. This wording discrepancy is recorded here and was not counted as a finding.

The third set of discrepancies concerns the pharmacokinetic and age comparisons in the text. For the single-dose food effect, the text states that Cmax, AUC0-48h and AUC0-inf were about 40, 20 and 20 percent lower under fed conditions. The printed arithmetic means in Table 1 give 81.7 against 109 for Cmax, a ratio of 0.75, and 261 against 305 for AUC0-inf, a ratio of 0.86. The text also states that the geometric least-squares mean ratios come from an analysis of variance on log-transformed values. The printed means and CV percentages do not allow that estimate to be reproduced, so the difference was not counted.

For the elderly comparison at 560 mg, the text states day 3 ratios of about 1.7 for Cmax and 1.34 for AUC0-24h, and day 14 ratios of 1.6 for Cmax and 1.5 for AUC0-24h. The printed arithmetic means give 567 against 407 (1.39) and 3330 against 1943 (1.71) on day 3, and 853 against 651 (1.31) and 4447 against 2811 (1.58) on day 14. The larger printed ratio falls on AUC rather than Cmax on both days. This difference is large, but it is the same estimator difference noted above, and it was not counted.

## Limitations & Scope of Verdict

The verdict covers four checks: two count-table reconciliations with printed percentages and two cohort-denominator conservation checks. It does not cover the pharmacokinetic model fits, the dose proportionality regression, the fed-versus-fasted or age-group inference, the cognitive scores, or the laboratory and electrocardiogram summaries, because individual subject data are not in the source. The supplementary tables were not in the cached full text, so any denominator or count they contain was not tested. The figures were not read, and no value was taken from them. The rounding convention for half-unit percentages is stated above and does not alter any printed value.

The verdict is REPRODUCED_CLEAN for the printed count tables and cohort denominators only. It is not a judgement of the trial's design, its safety conclusions, or the clinical relevance of its findings. Two text-level discrepancies, the enrolment wording and the pharmacokinetic ratios, were noted and not counted, as described above.
