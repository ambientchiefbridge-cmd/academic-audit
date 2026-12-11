# Audit Report: Development of potent, selective cPLA2 inhibitors for targeting neuroinflammation in Alzheimer's disease and other neurodegenerative disorders

- Work ID: `prec-pmc12779542`
- Track: `preclinical-bio`
- PMCID: `PMC12779542`

## Target Work & Canonical Source Anchors

This computational audit evaluates the open-access PubMed Central JATS XML manuscript `PMC12779542`, a medicinal chemistry and pharmacology article on cytosolic phospholipase A2 (cPLA2) inhibitors identified by giga-scale virtual screening, followed by synthesis, in vitro inhibition assays, cell-based assays, and an acute mouse pharmacokinetic study. The source is the single JATS XML full-text record retrieved for the audit. The paper contains eight figures and one supplementary file, and it contains no parsed tables.

The audit scope was limited to the sentences in the Results that state numeric values which can be recomputed from other numbers printed in the same text. Two such statements were found in the source. The first is the prospective screening rate in the initial cPLA2 inhibition screen. The second is the brain area-under-curve (AUC) exposure ratio for the oral formulation relative to subcutaneous delivery.

- `pmc_pmc12779542` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12779542&retmode=xml` (cached full text in the local audit cache, sealed with the bundle manifest)

The first statement is anchored at `.//sec[@id='Sec2']`. The synthesis-count sentence is anchored at `.//sec[@id='Sec2']` and at `.//sec[@id='Sec13']`. The AUC ratio is anchored at `.//sec[@id='Sec2']`.

## Audited Claims & Verbatim Quotes

The Results state: "This initial screen identified 19 compounds with >40% inhibition of cPLA 2 at 10 μM for a prospective screening rate of 16%." A sentence in the compound-selection text reads: "A total of 127 top-scoring compounds (Supplementary Table S1 ) were selected for synthesis, out of which 117 compounds were synthesized by Enamine in less than 6 weeks." A second statement, in a later section, reports the same synthesis count: "A total of 127 compounds were selected for synthesis, out of which 117 compounds were synthesized with >90% purity confirmed by LC-MS."

The pharmacokinetic Results state: "When compared to SQ, brain AUC 0-6 exposure using this oral formulation was 87% of that of SQ (8.9/10.181) which corresponded when C max is 84%."

The paper also reports a brain-to-plasma ratio "exceeding 40%" and an absolute bioavailability of 38%, and it gives IC50 values for the reference inhibitor ASB14780 (6.66 μM in the assay used) and for the new compounds in a supplementary table. These values were not recomputed, for the reasons given below.

## Deterministic Forensic Verification

Two `contingency` checks were run through the kernel. The kernel accepts integer counts only, so each check states a count and a denominator as printed in the text.

Check `chk-1` takes the 19 hit compounds and the 117 synthesized compounds, and computes 19 divided by 117. The result is 16.24 percent. Rounded to whole percent, this is 16 percent, which matches the printed 16 percent. The kernel returned REPRODUCED_CLEAN.

Check `chk-2` takes the printed AUC values, 8.9 and 10.181. The kernel accepts integers only, so both values were scaled by 1000 to 8,900 and 10,181. Scaling both values by the same factor leaves the ratio unchanged. The scaled ratio is 8,900 divided by 10,181, which equals 87.42 percent. Rounded to whole percent, this is 87 percent, which matches the printed 87 percent. The kernel returned REPRODUCED_CLEAN.

The rounding interval for chk-2 was computed separately from the printed precision. The value 8.9 is printed to one decimal place, so its true value lies in the interval from 8.85 to 8.95. The value 10.181 is printed to three decimal places, so its true value lies in the interval from 10.1805 to 10.1815. The smallest possible ratio is 8.85 divided by 10.1815, which is 86.92 percent. The largest possible ratio is 8.95 divided by 10.1805, which is 87.91 percent. The printed 87 percent corresponds to a ratio from 86.5 to 87.5 percent. The two intervals overlap between 86.92 and 87.5 percent, so the printed value is consistent with the rounding bounds of the printed inputs.

The rounding interval for chk-1 has zero width, because 19 and 117 are exact counts stated in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the funnel from the 127 compounds selected for synthesis, through the 117 compounds that were synthesized, to the 19 hit compounds. It also shows the AUC ratio arithmetic. The counts and printed values are read from the text. The rates and ratios are computed by the audit.

The reported 16 percent screening rate reproduces with the denominator of 117 synthesized compounds. The alternative denominator of 127 selected compounds would give 19 divided by 127, which is 14.96 percent and rounds to 15 percent. The printed 16 percent therefore matches the synthesized-compound denominator and does not match the selected-compound denominator. The text does not state explicitly which denominator the screen used, so this match is an inference from the printed numbers and is stated as such.

For the AUC ratio, the printed value of 87 percent would be reproduced by any ratio between 86.5 and 87.5 percent. Within the rounding bounds described above, the printed inputs yield ratios between 86.92 and 87.91 percent. No printed input value needs to change for the reported 87 percent to hold.

## Falsification Checks & Alternative Explanations

Both checks were tested against the falsification field required for the REPRODUCED_CLEAN verdict. For each check, the methods sentence that defines the denominator or the ratio inputs was quoted in the proof bundle. The counts used in the checks are those printed in the source, and no value was adjusted to make a check pass.

The alternative explanation for chk-1 is that the screen was run on a different set of compounds than the 117 synthesized ones, which would change the denominator. The 127-denominator alternative does not reproduce the printed 16 percent, so the printed figure is consistent with the synthesized-compound denominator only. A different explanation is that the printed rate is a rounded figure from a different calculation. The text provides no such calculation, and the audit does not assert one.

The alternative explanation for chk-2 is that the AUC values in the text were rounded or transcribed from a figure. The rounding bounds show that the printed ratio is consistent with the printed inputs. The audit cannot test whether the input values match the underlying curves, because the curves are shown in figures only.

## Limitations & Scope of Verdict

The verdict covers two arithmetic statements in the Results. It does not cover the biological findings, the assay design, the compound selection criteria, the synthetic chemistry, or the statistical analyses in the figures. The paper reports no parsed tables and no inline test statistics such as t, F, or chi-square values with degrees of freedom. The significance markers in the figure legends are not paired with reported test statistics, so no p-value was recomputed.

The paper's dose-response IC50 values and the reported brain-to-plasma ratio of more than 40 percent are read from figures or supplementary material and could not be recomputed from the text. The absolute bioavailability of 38 percent depends on an intravenous AUC that is not printed in the text, so it was not recomputed. The supplementary tables, including the compound list, were not part of the verified source.

The verdict is REPRODUCED_CLEAN with two verified checks. The minimum of two substantive verified clean checks is met. The verdict should be read as a statement that the two printed arithmetic statements are consistent with their printed inputs, and as no statement about the wider pharmacological claims of the paper.
