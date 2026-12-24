# Audit Report: The effects of tobacco control policies on global smoking prevalence.

- Work ID: `psyc-pmc7884287`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-020-01210-8`
- PMCID: `PMC7884287`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7884287` (`jats_xml`): the PMC full-text XML for PMC7884287, retrieved for this audit. The source snapshot records its SHA-256 digest.

The target is an ecological time-series analysis of 175 countries, 2009 to 2017, relating WHO MPOWER achievement scores (smoke-free P, health warning W and advertising E) and cigarette affordability (RIP) to current smoking prevalence from GBD 2017. The Table 2 footnote and the Methods both state n = 823 country-years. The counterfactual analysis covers 155 countries with non-missing indicators in 2008 and 2016, as the Table 3 footnote states. Precheck found three tables (Table 1, the MPOWER definitions; Table 2, the policy coefficients; and Table 3, the counterfactual scenarios), six figures, and twelve supplementary files. Precheck raised no retraction, PubPeer or Crossref update, or registered trial number flags; it reported one linked code repository, which was not used. Figure 1 and the Extended Data figures were not read, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The main text states, for men aged 15 and older, that a 1.1% decrease (95% UI -1.7 to -0.5, P < 0.0001) follows each one-point increase in P, and that the W and E scores carry decreases of 2.1% (95% UI -2.7 to -1.6, P < 0.0001) and 1.9% (95% UI -2.6 to -1.1, P < 0.0001). Table 2 prints the same three coefficients with the same intervals and the qualifier "<0.001". For women aged 15 and older, the text states a 3.6% decrease for W (95% UI -4.5 to -2.9, P < 0.0001), and Table 2 prints the same interval with "<0.001".

The text states for women aged 30 to 49 a 1.3% decrease (95% UI -2.3 to -0.2, P = 0.016), which Table 2 prints identically. The text states for women aged 15 and older a 1.9% decrease for E (95% UI -2.9 to -1.8, P = 0.002), which Table 2 prints identically. The counterfactual paragraph states 23 million more male smokers and 8 million more female smokers aged 15 and older under the scenario that holds the 2008 level, which Table 3 gives as +22.7 and +7.6 million. It states 26.6 and 6.5 million fewer young male and female smokers under the strongest scenario, which Table 3 gives as -26.6 and -6.5 million.

The Methods state that a fixed effect is reported for each predictor on a logit-transformed prevalence scale, that t-tests used Satterthwaite degrees of freedom, and that the smoker counts were redistributed across age groups using the sex-specific 15-and-older totals as an envelope.

## Deterministic Forensic Verification

Eight `claim_consistency` checks in `matched` mode were sealed, each comparing one text statement with one printed table entry. All eight return REPRODUCED_CLEAN. For the six coefficient comparisons, the two printed interval bounds are entered as `value` and `upper`, because the text prints the signed bounds. The text prints the point estimate without a sign, so the kernel does not compare it; the magnitudes agree by hand in all six cases.

The six coefficient checks are: men 15 and older, P (-1.7 and -0.5), W (-2.7 and -1.6) and E (-2.6 and -1.1); women 15 and older, W (-4.5 and -2.9) and E (-2.9 and -1.8); and women 30 to 49, P (-2.3 and -0.2). The two count checks are the scenario 1 changes for men (23 against +22.7, a difference of 0.3) and for women (8 against +7.6, a difference of 0.4). The kernel tolerance for the count checks is half a unit of the last printed digit of each value, summed over the two sides, which gives 0.55 for each pair.

P-value notation. For four of these coefficients (men P, W and E; women W) the text prints P < 0.0001 and Table 2 prints <0.001. These statements are compatible, because any value below 0.0001 is also below 0.001. The 48 p-value cells of Table 2 contain no bound smaller than <0.001. The notation was therefore not entered as a compared field.

The two scenario 4 figures (26.6 and 6.5 million fewer) agree with Table 3 in magnitude by hand, but the text prints them unsigned while Table 3 prints negative values. The kernel's sign-preserving bindings cannot connect the two forms, so these figures were not sealed.

Rows run and sealed. Table 2 has 48 coefficient cells: 16 age-and-component rows (4 age groups by 4 components) across three sex columns. All 48 cells were checked for point-in-interval containment and interval midpoint symmetry. Ten cells have a point estimate more than 0.1 from their interval midpoint, and all ten are E (advertising) component cells. Table 3 has 8 sex-and-age rows by 4 scenarios, or 32 cells. Eight cells belong to the 15-and-older rows and all eight pass the identity between relative change and observed count (for example, 768.1 times 3% gives 23.0, against 22.7 printed, inside rounding bounds of 19.2 to 26.9). Sixteen of the 24 age-specific cells differ from that identity beyond rounding, so the identity is not used as a check. Sealed: 8 checks, all clean.

Sibling-variable runs. The same identity was run on every sibling cell. The failing age-specific cells are: men 15 to 29 scenario 2 (-9.2% gives -17.7 implied, -17.4 printed); men 30 to 49 scenarios 2 and 4 (-21.2 against -20.7; -35.7 against -35.4); men 50 and older scenarios 2 and 4 (-7.6 against -7.4; -20.1 against -19.7); women 15 to 29 scenarios 2, 3 and 4 (-3.3 against -3.5; -3.1 against -3.3; -6.2 against -6.5); women 30 to 49 in all four scenarios (+3.0 against +3.2; -3.1 against -3.4; -4.8 against -4.9; -7.7 against -8.1); and women 50 and older in all four scenarios (+1.9 against +2.0; -0.6 against -0.9; -3.1 against -3.2; -3.6 against -4.1). Each implied value is the observed count times the printed relative change, derived by hand.

Count sums were also run. Men aged 15 to 29, 30 to 49 and 50 and older sum to 768.1, which matches the 15-and-older row exactly, and the women's age groups sum to 156.0, which also matches. The change counts sum to the 15-and-older change in all eight scenario columns. These are count-only sums, and the printed percentages do not reproduce under the identity, so they are reported here without a sealed check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the coefficient checks, the combined tolerance is 0.1 percentage points for each bound (half a unit at one decimal on each side). All 12 compared bounds are identical in the text and in Table 2, so a change of 0.2 or more in any one printed bound would be flagged.

For the scenario counts, the sensitivity of the comparison is set by printed precision. The text states 23 and 8 million, which are rounded to whole millions, against Table 3 values printed to one decimal. The combined tolerance for each pair is 0.55 million (half a unit at zero decimals plus half a unit at one decimal). The observed differences of 0.3 and 0.4 million are inside it, so these pairs are clean at printed precision. Derived by hand, the tolerance band for the men's pair runs from 22.15 to 23.25 million, so 23 is the only whole-million text value that passes; 22 and 24 would fail.

For the Table 2 intervals, the midpoints of ten E-component rows differ from the printed point estimates by 0.35 to 0.75 percentage points (derived). The printed point estimate equals the printed upper bound in nine of those ten rows. The Methods describe percentile intervals from 1,000 draws for the predicted estimates, but do not say how the coefficient intervals were computed. The pattern is unusual for a coefficient interval, and it is confined to the E rows. No kernel mode tests it, so it is recorded here as an open question and has no verdict. The text repeats the women's E interval (-2.9 to -1.8) without change, so text and table agree on that row.

## Falsification Checks & Alternative Explanations

The required field for REPRODUCED_CLEAN, `methods_quote`, was completed for each check, using the Satterthwaite sentence for the Table 2 comparisons and the envelope sentence for the count comparisons.

The matched checks could agree for a trivial reason if the text and the table were copied from the same output. That is likely, and it limits what the checks show: they test transcription, not the model. A second possibility is that the text quotes a different model from the table. The text describes the same main model and the same intervals, so the paper does not support that reading.

The counterfactual identity failures are explained by the Methods. The statement that the counts were redistributed across age groups using the sex-specific 15-and-older totals as an envelope means that the age-specific change counts need not equal observed count times relative change. The 16 age-specific differences are therefore explained by the stated method and are not sealed as discrepancies.

Items not sealed, with the reason for each. The Table 2 p-values cannot be tested against their intervals because the coefficients are fixed effects on a logit scale and the Satterthwaite degrees of freedom are not printed. The 1.1 billion smokers across 195 countries in the Results is not matched to Table 3, which sums to 924.1 million smokers in 155 countries; the populations differ. The 10-point RIP statements are not matched, because Table 2 is printed per one-point RIP and the scaling is not printed. Derived by hand, the Table 2 RIP figures multiplied by ten fall within the text intervals at printed precision. The 7.7% and 15.2% declines in prevalence are consistent with the printed prevalences, derived by hand, but no kernel check applies to percentage declines. The 10% and 20% declines among men and women aged 15 to 29, and the 2% and 9.5% declines among those aged 50 and older, cite Extended Data figures that were not read.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on eight matched comparisons between the text and Tables 2 and 3. It does not state whether the paper's causal interpretation, its policy conclusions or its country-level estimates are correct. The regression coefficients and their intervals were not recomputed, because the country-year data are not printed.

Sources used were the PMC full text and Tables 1, 2 and 3 of the main article. The supplementary tables (1 to 4) and the Extended Data figures were not retrieved, so statements that cite them were not checked. Figure 1 was not read. The scenario order also differs between the Methods, which list the policy scenario second and the price scenario third, and the Table 3 footnote, which lists them in the reverse order. The Table 3 footnote order was used here.
