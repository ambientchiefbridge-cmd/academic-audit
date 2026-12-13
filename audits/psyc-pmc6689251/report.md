# Audit Report: A case report of clonal EBV-like memory CD4+ T cell activation in fatal checkpoint inhibitor-induced encephalitis

- Work ID: `psyc-pmc6689251`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-019-0523-2`
- PMCID: `PMC6689251`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6689251` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6689251&retmode=xml`

The paper reports a fatal case of encephalitis during anti-PD-1 therapy, with histologic and T-cell receptor sequencing analyses of that case and two additional cases, together with a pharmacovigilance analysis. The source is the JATS XML full text. The paper contains one data table (Table 1, characteristics of 209 patients with immune checkpoint inhibitor associated encephalitis from VigiBase) and thirteen figure images. No values were read from any figure image. The precheck listed two supplementary files; I did not open them, so nothing in this audit relies on them.

This audit covers the printed counts and percentages in Table 1 and the numerical statements in the Results that restate Table 1. The laboratory, histology, and sequencing results for the index case are not recomputable from printed values and are outside the audit.

## Audited Claims & Verbatim Quotes

The Results state that VigiBase yielded "209 reports of encephalitis" and that "59% had either melanoma or lung cancer ( Table 1 )", with "66% of patients received anti-PD-1 monotherapy" and "39 patients (19%) died". Table 1 prints the sex row as "Male 113 (54) Female 69 (33) Not listed 27 (13)", the cancer rows as "Melanoma 44 (21)", "Lung cancer (NSCLC and other) 80 (38)", and "Other/not listed 59 (28)", the reporting-region rows as "Americas 117 (56)", "Europe 67 (32)", and "Asia 19 (9)", the regimen rows as "Anti-PD-1 monotherapy 137 (66)", and the reporting-term rows as "Encephalitis 145 (69)", "Encephalitis autoimmune 36 (17)", and "Limbic encephalitis 15 (7)". The year rows are "2016 36 (17)", "2017 77 (37)", and "2018 (through Sep 5) 86 (41)".

The Results also state that "88% of patients had no other concurrent irAEs reported" and that "the median age was 61 (range 7−85)". Table 1 prints the age row as "61,16 - 85".

## Deterministic Forensic Verification

I ran six contingency checks on the marginal counts of Table 1, with the denominator fixed at 209 and percentages compared at the printed integer precision. All six returned REPRODUCED_CLEAN.

1. chk-1, sex: 113 + 69 + 27 = 209. Derived percentages 54.07, 33.01, and 12.92 match the printed 54, 33, and 13.
2. chk-2, cancer type: the six categories sum to 209. Derived percentages 21.05 (melanoma), 38.28 (lung), 6.70 (Hodgkin, printed 7), and 28.23 (other, printed 28) match the printed values. The Non-Hodgkin and renal rows were left out of this check's percentages for the reason given under Falsification Checks.
3. chk-3, reporting region: the four regions sum to 209. Derived percentages 55.98 (printed 56), 32.06 (32), 9.09 (9), and 2.87 (Oceania, printed 3) match.
4. chk-4, regimen: the five regimen categories sum to 209. Derived percentages 65.55 (printed 66), 14.83 (15), 6.70 (7), 7.18 (7), and 5.74 (6) match.
5. chk-5, reporting term: the five terms sum to 209. Derived percentages 69.38 (printed 69), 17.22 (17), 7.18 (7), and 5.74 (6) match. The cerebellitis row (1, printed as 1 percent) was left out of this check's percentages.
6. chk-6, reporting year: the five year rows sum to 209. Derived percentages 17.22 (2016, printed 17), 36.84 (2017, printed 37), and 41.15 (2018, printed 41) match. The two 2012 to 2014 and 2015 rows (5 each, printed 2.5) were left out of this check's percentages.

The textual statements that follow from these counts also reproduce. The melanoma and lung cancer groups together contain 124 of 209 patients, which is 59.33 percent and rounds to the printed 59 percent. The 137 anti-PD-1 monotherapy patients are 65.55 percent, which rounds to 66. The 39 deaths are 18.66 percent, which rounds to the printed 19.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counts are integers, so the sensitivity question concerns only the printed percentages and the stated denominator. With a denominator of 209, every printed integer percentage in the six checks equals the value obtained by rounding the exact quotient, so no alternative denominator is needed to explain them. For the rows listed under Falsification Checks, the exact quotient lies outside the rounding interval of the printed value, and I report the magnitude of each gap instead of counting it.

The Results statement that 88 percent of patients had no other concurrent irAE cannot be recomputed from Table 1. The concurrent irAE rows count events, not patients, and they sum to 36 across eight categories. Twelve percent of 209 is 25.08 patients, and the table does not state how many patients carried more than one event, so the statement is neither confirmed nor contradicted by the printed values.

## Falsification Checks & Alternative Explanations

The following items are recorded as discrepancies that I did not count, under the audit's rules. They are left out of the checks.

- Table 1, cancer row "Non-Hodgkin's lymphoma 3 (1.5)". The exact quotient is 1.435, which lies 0.015 below the nearest rounding bound of the printed 1.5 (1.45). This is within the 0.2-point tolerance.
- Table 1, cancer row "Renal 9 (4.5)". The exact quotient is 4.306, which lies 0.14 below the nearest rounding bound (4.45). This is within the 0.2-point tolerance.
- Table 1, reporting term "Cerebellitis 1 (1)". The exact quotient is 0.478, which lies 0.022 below the nearest rounding bound (0.5). This is within the 0.2-point tolerance.
- Table 1, reporting year rows "2012 to 2014" and "2015", each 5 (2.5). The exact quotient is 2.392, which lies 0.06 below the nearest rounding bound (2.45). This is within the 0.2-point tolerance.
- Age range. The Results text gives the range as 7 to 85. Table 1 prints "61,16 - 85", so the lower bound differs between text and table. The median of 61 matches in both. This is a single text-or-table cell contradicted by the other, and I did not count it.
- The concurrent irAE percentage in the Results, discussed above, is not recomputable from the printed table.

The four one-decimal cells (3 printed as 1.5, 9 as 4.5, and the two 5 counts printed as 2.5) and the cerebellitis cell (1 printed as 1) each equal the count divided by 200, rounded, rather than by 209 (derived). The table does not state a 200-report denominator, so this is recorded as an observation only.

Alternative explanations considered for the matching rows: the printed integers could have been produced by a denominator other than 209, but the sums of each category to 209 make that unlikely, and the integer percentages reproduce at 209. Because the table is a pharmacovigilance extraction, the category definitions (MedDRA preferred terms, drug list, and reporting period) could alter the counts, but those definitions are not printed as numbers, so their effect is not tested here.

## Limitations & Scope of Verdict

The verdict covers six contingency checks on the marginal counts and integer percentages of Table 1. Patient-level VigiBase records are not printed, so the audit cannot test whether the 209 reports are unique patients, whether the drug-level categories were assigned consistently, or whether the reporting-period filter was applied correctly. The laboratory, histology, and sequencing results for the index case are not recomputable from printed values and are not covered by the verdict. The two supplementary files were not opened. The REPRODUCED_CLEAN verdict describes only the checked printed counts and does not assess the causal interpretation the paper draws from the index case.
