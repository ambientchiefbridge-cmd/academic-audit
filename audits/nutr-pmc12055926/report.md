# Audit: Effect of hydrocortisone on mortality in severe community-acquired pneumonia (REMAP-CAP Corticosteroid Domain)

## Target Work & Canonical Source Anchors

This audit covers the article "Effect of hydrocortisone on mortality in patients with severe community-acquired pneumonia: The REMAP-CAP Corticosteroid Domain Randomized Clinical Trial" (DOI 10.1007/s00134-025-07861-w, PMC12055926, Intensive Care Medicine, published 2025-04-22). The canonical source is the PMC JATS full text (source_id pmc_pmc12055926). Every quote used as a check locator was extracted with the desk quote tool from that JATS record and anchored to its XPath. The article has four tables and two figures; the figures were not used for any check. The trial registration is NCT02735707.

Precheck flagged a Crossref correction dated 2025-06-16 (DOI 10.1007/s00134-025-07954-6). The correction notice text in the JATS record was not examined beyond its listing, so the content of the correction is not assessed here. The prior_scrutiny field records this.

## Audited Claims & Verbatim Quotes

The abstract states: "Of 658 patients enrolled, 536 were randomized to hydrocortisone and 122 to control. Vital status at day 90 was missing for 15 patients. Day 90 mortality was 15% (78/521) and 9.8% (12/122) for the hydrocortisone and control groups." The audit tested whether the printed counts in Tables 1 to 3 reproduce these totals and the printed percentages.

Table 1 prints the randomized strata, race, continent, and acute respiratory support for the hydrocortisone and control arms, for all randomized patients and for the subset at sites offering both arms. Table 2 prints day-90 deaths and evaluated denominators by stratum. Table 3 prints 90-day mortality split by baseline mechanical ventilation.

## Deterministic Forensic Verification

Nine contingency checks were run with the kernel verify_contingency. Nine of nine were sealed, and all nine reproduce. An earlier draft of this bundle recorded the acute respiratory support block as a margin impossibility; on review that check had imposed a 122 total on control rows that the table itself prints with a 118 denominator, and it was respecified as described below.

Passing checks (all counts are printed in the JATS tables; row totals were computed by summing the printed cells):
- Strata, all randomized: 25+238+20+253 = 536 and 4+54+5+59 = 122. All eight printed percentages reproduce at one decimal.
- Strata, subset: 19+145+11+164 = 339 and 3+54+5+54 = 116. All eight printed percentages reproduce.
- Continent, all randomized: 18+304+178+36 = 536 and 0+73+38+11 = 122. Printed percentages reproduce.
- Race/ethnicity, all randomized: 19+3+0+235+65 = 322 and 2+0+0+52+28 = 82. Printed percentages reproduce. The race footnote states the categories are fixed and that "Other" includes declined.
- Baseline ventilation partition, all randomized (Table 3): 323+213 = 536 and 76+46 = 122.
- Baseline ventilation partition, subset (Table 3): 200+139 = 339 and 72+44 = 116.
- Day-90 deaths by stratum (Table 2): 4+38+2+34 = 78 and 0+7+1+4 = 12, matching the abstract. Stratum percentages reproduce.
- Evaluated denominators by stratum (Table 2): 25+233+16+247 = 521 and 4+54+5+59 = 122. The 521 agrees with the abstract's 15 missing.

The sibling splits of Table 1 were all run: strata, race, continent, and acute respiratory support.

Acute respiratory support. The block is headed "n/total (%)". The hydrocortisone rows sum to 213+76+206+41 = 536 and each printed percentage reproduces. In the control arm, IMV 46/122 = 37.705 (printed 37.7) and NIV 21/122 = 17.213 (printed 17.2) use 122, while the HFNC and None rows print their own denominator: 39/118 = 33.051 (printed 33.1) and 12/118 = 10.169 (printed 10.2). The control rows sum to 118, which equals the printed HFNC/None denominator. The four control patients without an HFNC/None value are therefore disclosed in the table's n/total format; they are counted as neither IMV nor NIV. Table 3 gives 76 control patients without baseline invasive ventilation, which equals 122 - 46, and 72 in the subset, which equals 116 - 44. These agree with Table 1. The sealed check tests the hydrocortisone partition against 536 and all eight percentages on their printed denominators; the control rows are not tested as a partition of 122.

## Counterfactual Mechanism & Sensitivity Analysis

The respiratory support block was tested under the alternative a reader might first assume, that every control row uses 122. Under that reading the control rows would need to sum to 122, and they sum to 118. The table's own n/total labels give 118 for the HFNC and None rows, so the 122 reading is ruled out by the printed cells, and the check uses the printed denominators. Under the printed denominators every percentage reproduces. The mortality analyses in Tables 2 and 3 use their own denominators (521 and 122; 76 and 46) and reconcile.

Rounding bounds (half-unit of the printed last digit): IMV control 46/122 = 37.705 (bounds 37.65 to 37.75); NIV control 21/122 = 17.213 (17.15 to 17.25); HFNC control 39/118 = 33.051 (33.05 to 33.15), which sits on the lower bound; HFNC subset control 35/112 = 31.250 exactly, printed 31.2, which sits on the boundary and reproduces under round-half-even. The race Asian cell 19/322 = 5.901 (5.85 to 5.95) reproduces.

## Falsification Checks & Alternative Explanations

The footnotes were searched for a statement on the four control patients without an HFNC/None value. No footnote describes them; the only disclosure is the 118 printed as the denominator in those two rows. The reason these four values are absent is not stated in the article and was not assessed.

Near-threshold rows: 18/536 = 3.358 (printed 3.4; bounds 3.35 to 3.45, close to the lower edge); 39/118 = 33.051 (close to the lower edge); 35/112 = 31.25 (boundary). These are noted for transparency; they reproduce under the kernel tolerance.

Other printed quantities not counted as checks: the Bayesian posterior probabilities, median and mean adjusted odds ratios, and credible intervals in Tables 2 and 3 are not recomputable from the printed summaries, so they were not tested. The race categories for the control arm total 82 rather than 122; the footnote explains that data collection was not approved in Canada and continental Europe, so that gap is disclosed. The 15 patients with missing day-90 vital status are disclosed in the abstract and reconcile with the Table 2 evaluated totals (536 minus 521).

## Limitations & Scope of Verdict

The verdict covers only the nine printed-count checks listed above. It does not evaluate the statistical model, the Bayesian priors, the adjustment set, or the trial conclusions. The correction notice listed by Crossref was not read beyond its record, so any change it made to the article is outside this audit. The four control patients without an HFNC/None value are disclosed only through the 118 denominator; the article does not state why the value is absent.

![Mechanism: Table 1 respiratory support denominators](diagrams/mechanism.svg)
