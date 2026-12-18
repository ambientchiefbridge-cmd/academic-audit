# Audit Report: Two randomized trials provide no consistent evidence for nonmusical cognitive benefits of brief preschool music enrichment

- Work ID: `educ-pmc3859544`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0082007`
- PMCID: `PMC3859544`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc3859544` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3859544&retmode=xml` (SHA-256: `80720a18b3afc28530853d349c014a72eeba23739d7f5691ae0e4ab3223c88f8`)

The target is Mehr, Schachner, Katz and Spelke (2013), published in PloS one. The paper reports two randomized trials of a six-week parent-child preschool music class. Experiment 1 compared music classes with visual arts classes in 29 four-year-olds; after attrition the groups had 15 music and 14 visual arts children. Experiment 2 compared 23 music children with 22 no-treatment controls. Four outcomes were analysed: map-based navigation, visual form analysis, numerical discrimination and receptive vocabulary (PPVT-IIIb). The canonical source is the PMC JATS XML at the anchor above. Table 2 and Table 3 print means and standard deviations, and the Results text prints the test statistics. The supplement (Figures S1 and S2) was not used for any value.

## Audited Claims & Verbatim Quotes

The audit covers every test statistic printed in the Results text, 36 rows in total. Each row in `proof.json` carries a verbatim span returned by `desk.py quote` from the cached XML. The paper is distributed under CC BY 4.0. Five printed p-values differ from the values recomputed from their printed statistics. They are listed here, their derived values are given in the next section, and they are kept out of the sealed checks because none of them changes a .05 significance decision:

- chk-01, age contrast: `t (27) = 2.05, p = .052` (two-tailed reading)
- chk-02, map-use contrast: `t (27) = 1.75, p = .031` (declared one-tailed)
- chk-03, visual form analysis contrast: `t (27) = -1.95, p = .045` (declared one-tailed)
- chk-04, spatial-by-group interaction: `F (1,27) = 9.009, p = .009`
- chk-34, Experiment 1 attendance: `(1,29) = 2.53, p = .116`

The remaining 31 rows are the Experiment 1 PPVT, numerical discrimination, MANOVA, child-interview and Experiment 2 attendance statistics, together with the Experiment 2 and combined-analysis t and F statistics. Each of them reproduces its printed p-value within the kernel tolerance, and these 31 rows are the sealed checks.

## Deterministic Forensic Verification

Rows run: 36. Rows sealed: 31, all reproduced within the kernel tolerance. The five remaining rows (chk-01 to chk-04 and chk-34) each show a printed p-value outside the rounding bound of the p derived from the printed statistic, and in each case the printed and derived values fall on the same side of .05. Their numbers are documented below and in the examination inventory of `proof.json`.

Values are labelled as follows. Printed values are the t, F, z, chi-square and p values, the means, standard deviations, n and attendance counts in the text and Tables 2 and 3. Derived values were computed from those printed values with exact t, F, normal and chi-square distributions. No value was read from a figure.

Derived checks on the Table 3 summaries. With n = 15 (music) and n = 14 (visual arts), the pooled-variance t for map use is 1.7506 (printed 1.75) and for visual form analysis is -1.9534 (printed -1.95). The derived Cohen d values are 0.6505 and -0.726. The pooled t from the Table 2 age summaries is 2.0493 (printed 2.05).

Derived p-values. Two-tailed p for t = 2.05 at df 27 is 0.0502 (printed .052). One-tailed p for t = 1.75 is 0.0457 (printed .031). One-tailed p for t = -1.95 is 0.0308 (printed .045). Two-tailed p for F(1,27) = 9.009 is 0.0057 (printed .009). For the attendance table of 83 attended and 7 absent in music versus 71 attended and 13 absent in visual arts, the uncorrected chi-square is 2.531 with p = 0.1116 (printed .116).

Rows that passed the kernel but sit close to a rounding boundary: chk-10 (F(4,40) = 0.20, derived p 0.9369, printed .934), chk-17 (F(1,72) = 2.27, derived p 0.1363, printed .137), chk-18 (t(58) = -1.29, derived p 0.2022, printed .204), chk-25 (t(50) = -1.05, derived p 0.2988, printed .300), chk-27 (t(34) = 1.15, derived p 0.2582, printed .257), chk-33 (t(72) = 1.15, derived p 0.2539, printed .252) and chk-35 (chi-square 0.597, derived p 0.4396, printed .440).

Effect-size note. The printed Visual Form Analysis effect size d = 0.72 would round from the derived magnitude 0.726 to 0.73. No kernel mode covers a summary-based effect size, so it is listed here only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how each printed p-value was recomputed from its printed statistic and degrees of freedom. Propagating the half-unit rounding of each printed mean (0.05) through the Table 3 summaries moves the derived map-use t by about 0.011 and the visual form analysis t by about 0.019. Both printed t values therefore sit inside their rounding bounds.

The printed p = .031 for the map-use contrast would require a one-tailed t of 1.947 at df 27. That lies outside the rounding band of the map-use t (about 1.74 to 1.76) but inside the band of the visual form analysis t (about 1.935 to 1.972). The printed p = .045 would not be reproduced by either test to the printed precision. The pattern is consistent with the two one-tailed p-values having been transposed in the typeset text, though the cause cannot be determined from the source.

Other counterfactual values. A two-tailed p of .052 at df 27 requires t = 2.033. A p of .009 for F(1,27) requires F = 7.92. A chi-square p of .116 requires a statistic between 2.464 and 2.477, while the printed 2.53 gives .112. With Yates correction the attendance p is 0.176, and with Fisher's exact test it is 0.153.

Decision sensitivity. Under the one-tailed readings the paper declares, both the map-use and visual form analysis p-values remain below .05 whether the printed or derived value is used, so no significance decision changes. Under a two-tailed reading the map-use p would be 0.0915 and would not be significant, but the paper states one-tailed tests, so this reading is reported only as a sensitivity bound.

## Falsification Checks & Alternative Explanations

For each flagged row, the alternatives the paper does not rule out were rerun. For the two one-tailed contrasts, the two-tailed reading gives p = 0.0915 (map use) and 0.0612 (visual form analysis), and Welch unequal-variance t-tests with df 26.36 and 24.18 give one-tailed p = 0.0446 and 0.0324. None of these reproduces the printed p-values. Under every reading the paper declares, the printed and derived p-values lead to the same .05 decision. For the age contrast, the printed t of 2.05 is reproduced from Table 2, but its two-tailed p is 0.0503, and a Welch df of 26.89 gives 0.0493; neither matches .052. For the interaction F, the paper does not state an alternative denominator, and the printed F gives p = 0.0057 under the stated df. For the attendance chi-square, the Yates and Fisher alternatives given above do not match .116.

Required falsification fields. For the four t and F rows, the model was checked: the printed tests are unadjusted and no covariate appears in the reported statistic. Tailedness was verified: the map-use and visual form analysis rows are stated as one-tailed, and the age and F rows are reproduced only under a two-tailed reading. The methods quotes are the verbatim spans in each row. For the attendance row, the missing-data sentence was checked; it states the absence counts used in the table. The audit policy applied to this bundle treats a p-value difference that leaves the significance decision unchanged as a reporting difference rather than a sealed defect, so these five rows are documented here with their full numbers instead of being sealed.

Alternative explanations not ruled out. A typesetting or transcription error in the p-values, a different analysis version, or rounding in the source table could account for the mismatches. The audit cannot distinguish these explanations from the source alone. No intent is inferred from the pattern.

## Limitations & Scope of Verdict

The verdict covers only the statistics printed in the text and the means and standard deviations in Tables 2 and 3. The raw trial data, analysis scripts and the pre-registration were not available in the cached source, so the derived values rely on the printed summaries. The audit does not evaluate the study design, the choice of outcomes, the classroom curriculum or whether the conclusions follow from the results. Figures 1 to 3 were not used for any value. The verdict rests on the 31 sealed rows. It does not state that every printed p-value is exact: five printed p-values (chk-01 to chk-04 and chk-34) differ from the values derived from their printed statistics, and none of the five changes a .05 decision under the tests the paper declares. Readers who need those five p-values should use the derived values given above. Whether the differences come from typesetting, transcription or a different analysis version cannot be determined from the source.
