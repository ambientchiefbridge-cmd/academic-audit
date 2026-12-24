# Audit Report: A nationwide mobile phone survey for tobacco use in Tanzania: Sample quality and representativeness compared to a household survey.

- Work ID: `nutr-pmc10874872`
- Track: `nutrition-epi`
- DOI: `10.1016/j.pmedr.2024.102609`
- PMCID: `PMC10874872`
- Journal: Preventive medicine reports

## Target Work & Canonical Source Anchors

The target is a cross-sectional comparison of an interactive voice response (IVR) telephone survey in Tanzania (data collected October 2020 to March 2021) with the Global Adult Tobacco Survey (GATS) Tanzania 2018. The canonical source is the PMC JATS XML, `pmc_pmc10874872`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10874872&retmode=xml` (SHA-256 `4601706d18652985c74ecf2cbcd0ad22032b882a92e5c1dcc2ae033b540cf29f`, recorded in `source_snapshot.json`). Precheck found four tables, one figure and one supplement file. The precheck reported no retraction, no expression of concern, no PubPeer or prior scrutiny flag, and no registry entry. The paper states 2,362 completed IVR interviews in the Results. It states 4,797 GATS respondents in the Methods and 4,555 GATS participants in the Abstract. Figure 1 (flow diagram) was not used for any value. No value in this report was read off a figure image. Values are labelled below as printed (stated in the paper), derived (recomputed by the audit from printed counts), or read from a table cell.

## Audited Claims & Verbatim Quotes

The Results text states that the IVR calls total 534,678, that 20,985 respondents indicated they were at least 18, and that 5,605 consented. The Table 1 caption gives N = 534,768. The Methods state that the analysis was limited to completed IVR interviews and to people at least 18 years old. The Methods also state that 4,797 GATS respondents were obtained. The Abstract states that the IVR and GATS had 2,362 and 4,555 participants, and that the unweighted IVR sample had "a higher proportion of males (58.7 % vs. 43.2 %)". Table 2 prints the IVR male share as 41.3 (975) and the GATS male share as 56.5 (2708). The quoted passages were extracted with `desk.py quote` and are stored verbatim in the `source_locator` fields of `proof.json`.

## Deterministic Forensic Verification

Rows run: 16 kernel checks were sealed in `proof.json`. Nine are FINDING_CONFIRMED checks (chk-1, chk-3, chk-4, chk-10, chk-11, chk-12, chk-15, chk-16, chk-17). Seven are clean checks (chk-2, chk-5, chk-6, chk-7, chk-8, chk-9, chk-14). The identifier chk-13 is not used. Each check is listed below with its kernel output.

Table 1 disposition counts (eight rows, derived sum 534,768). The sum matches the caption N and every printed percentage reproduces to one decimal (chk-2, clean). The Results text gives 534,678 calls, a difference of 90 from the caption total (chk-1, finding). The transposition explanation is discussed under the falsification section. The Results figure of 20,985 respondents aged 18 or over was compared by hand with five Table 1 categories that sum to 20,035 (derived). That comparison is inconclusive for the reason given in the falsification section. The consented count 2,362 + 1,717 + 1,526 = 5,605 matches the printed figure (chk-14, clean).

Table 1 survey rates (recomputed only, not sealed). Contact rate 6,813/515,472 = 1.32 percent (printed 1.3). Response rate 4,079/515,472 = 0.79 percent (printed 0.8). Refusal rate 2,734/515,472 = 0.53 percent (printed 0.5). Satisfaction rate 2,235/2,271 = 98.42 percent (printed 98.4). The denominator 515,472 equals 534,768 minus the age-ineligible and quota-met counts, which is consistent. The cooperation rate 2,362/5,096 = 46.35 percent (printed 46.4) has a denominator of 5,096 that the printed counts do not decompose. These five rates were not sealed because no kernel mode tests a rate against a printed denominator.

Table 2 unweighted counts (24 count rows in total across the IVR and GATS columns of four variables). The IVR age row (784 + 776 + 519 + 283 = 2,362), IVR sex row (975 + 1,387 = 2,362), GATS sex row (2,708 + 2,089 = 4,797) and GATS location row (1,914 + 2,883 = 4,797) conserve against 2,362 and against the 4,797 respondents of the full GATS sample, and their printed percentages reproduce (chk-5, chk-6, chk-7, chk-8, clean). The IVR education row sums to 2,360 against 2,362 (chk-3, finding). The IVR location row sums to 2,354 against 2,362 (chk-4, finding). The GATS age row sums to 4,555, which matches the GATS participant count in the Abstract (chk-9, clean). The GATS sex and location rows sum to 4,797, which is 242 more than the 4,555 in the Abstract (chk-15 and chk-16, findings). The GATS education row sums to 4,790 against 4,797 (chk-10, finding). The weighted columns (IPW and age-sex standard population) were not run because the weights are not printed. One weighted value was compared with the text: the Results give the weighted GATS urban share as 33.2 percent, while Table 2 prints 33.6 percent (chk-17, finding).

Table 3 prevalence estimates (not sealed). Eight indicators in the unweighted and weighted columns were not run through a kernel check. The denominator for each indicator is not printed, and the kernel has no mode for a single-proportion confidence interval. The Abstract statement that most differences in point estimates are below two points is consistent with the IPW column, where six of eight indicators differ from GATS by less than two points (differences 2.37, 2.55, 0.71, 0.33, 1.11, 0.08, 1.24 and 0.27 points; the two largest are the current smoker and current daily smoker rows). This is a recomputation, not a sealed check.

Table 4 odds ratios. The 48 ratio-and-interval cells (eight rows by six columns) were run through the log-ratio interval midpoint kernel without a reported p-value, because the table gives significance stars rather than p-values. No cell was flagged. Sixteen cells have interval width at most 0.05 (widths between 0.00 and 0.02) and are containment-only under the kernel rules. The remaining 32 cells are wider and were substantive, and none showed an anomaly. These passes are not sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed finding, the table below gives the count or total that would reproduce the printed values. The figures are derived by the audit.

- chk-1: the printed caption total 534,768 reproduces the Table 1 disposition sum exactly. The Results figure would reproduce at 534,768 if the two digits were transposed back. The required change is a single transposition.
- chk-3, IVR education: the denominator consistent with both printed percentages (29.7 for 700 and 49.7 for 1,174) is 2,360 only. The integer range for 700 at one decimal is 2,353 to 2,360, and for 1,174 is 2,360 to 2,364. The printed row therefore uses 2,360, not 2,362.
- chk-4, IVR location: the printed percentages 56.5 and 43.5 are consistent with a denominator in the range 2,352 to 2,356, which contains the row sum 2,354. They are not consistent with 2,362 (which gives 56.3 and 43.4).
- chk-9, chk-15 and chk-16, GATS age, sex and location: the printed percentages 33.0, 35.5, 16.7 and 14.8 are consistent with a denominator between 4,549 and 4,561, which contains the row sum 4,555. The printed sex and location rows use 4,797 in the same column (chk-15 and chk-16). For those rows to match the Abstract, 242 respondents would have to be removed from each.
- chk-10, GATS education: the printed percentages are consistent with a denominator from 4,785 to 4,791, which contains the row sum 4,790.
- chk-11 and chk-12: the Abstract values 58.7 and 43.2 are not any printed male share in Table 2. The printed male shares are 41.3 (IVR) and 56.5 (GATS). The printed female shares are 58.7 (IVR) and 43.5 (GATS). A value of 58.7 described as males would be correct only if the Abstract had labelled the female share.
- chk-17: the printed rural share of 66.4 is the complement of 33.6, so the Table 2 pair is internally consistent and the text value 33.2 is the one that does not fit.

## Falsification Checks & Alternative Explanations

Benign alternatives were rerun for each finding. A rerun is cleared only for a listed non-finding, which is a difference inside the half-unit rounding tolerance, a subgroup denominator explained by a footnote, or an unstated model degree of freedom. None of the findings falls in a listed category, so each remains sealed.

For chk-1, the transposition of 534,678 for 534,768 is the most likely explanation. The audit notes it because the brief asks that a transposition be stated. The number is still a discrepancy between the Results text and Table 1, and the check is sealed.

For chk-3 and chk-4, the missing responses could be education or location non-responses. The paper does not state any missing-response count for these variables, so the explanation cannot be confirmed. For the GATS column, the Methods state that GATS sampled people aged 15 or over (4,797 respondents) and that the analyses were limited to people at least 18 years old. The Abstract reports 4,555 GATS participants. The age restriction therefore explains the age row, which is recorded as clean in chk-9. It does not explain the sex and location rows of the same column, which still sum to the full 4,797 (chk-15 and chk-16). The education row sums to 4,790, which matches neither total (chk-10); seven missing education responses in the full sample would explain it, but the paper states no such count.

For chk-11 and chk-12, a plausible alternative is that the Abstract swapped the male and female labels. Under that alternative, the Abstract would describe a female share of 58.7 percent for IVR and 43.2 for GATS, and the GATS value would still differ from the printed 43.5. The Abstract statement is therefore not reproduced under either reading. Both checks are sealed.

For chk-17, the table and text values describe the same weighted sample, and the two neighbouring values in the sentence match the table. No rounding convention turns 33.6 into 33.2.

The figure of 20,985 respondents aged 18 or over was not sealed. The complete, partial, break-off, refusal and quota-met categories sum to 20,035. Table 1 also has a combined category for unknown age and/or sex (105,473). A person who gave an age of 18 or over but no sex would be in that category, and 950 such people would close the gap. The five categories are therefore not shown to be exhaustive, and the comparison is inconclusive.

Observed but not sealed. The footnote to Table 4 gives the star legend as "*: p < 0.5". The double and triple star legends indicate a 0.05 threshold for a single star, so the printed footnote appears to contain a typographical error. This is a text observation and no kernel check was run on it. The Methods sentence on unfilled age-sex strata gives 126, 217 and 73. Read as achieved counts, the two 60-and-over strata sum to 290, while Table 2 prints 283. Read as counts still needed, the implied achieved counts are inconsistent with the Table 2 marginals. The sentence is ambiguous and was not sealed. The Abstract gives 43.3 percent for IVR secondary-or-higher education. This reproduces only at a denominator of 2,360 (1,021/2,360), which is the same denominator identified in chk-3. The Abstract also gives 21.1 percent for the GATS secondary-or-higher share. This equals the sum of the printed GATS percentages 17.5 and 3.6, while the count-based value is 1,008/4,790 = 21.04. The difference is 0.06 points. It was not sealed because no kernel mode compares a text value to an unprinted, count-derived quantity, and the paper prints no count for it.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables, the Methods and Results sentences quoted above, and the kernel checks listed in this report. The weighted columns of Table 2, the weighted and unweighted columns of Table 3, and the confidence intervals on prevalence were not checked. The supplementary tables (S1 to S3, referred to in the text) were not part of the source snapshot, so no value from them is used. The verdict does not assess the representativeness argument, the cost analysis, or the choice of weighting method.

The findings are count, total and composition discrepancies. The audit did not find that any prevalence or odds-ratio estimate in Tables 3 and 4 is inconsistent with its printed interval. For the headline, the impact is recorded as does not affect the headline finding. The discrepancies concern sample counts and the description of sample composition, which the paper uses as context for the comparison.

The audit states what was printed and what was derived. Every derived number in this report is a recomputation from printed counts. The denominators identified above are the only denominators that reproduce the printed percentages. They are presented as the values implied by the paper, not as confirmed sample sizes. The authors could confirm or correct each row by providing the analytic sample counts for each table variable.
