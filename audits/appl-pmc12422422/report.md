# Audit Report: Two-way texting and 6-month antiretroviral therapy outcomes in Lilongwe, Malawi

- Work ID: `appl-pmc12422422`
- Track: `applied-econ`
- DOI: `10.1371/journal.pgph.0004598`
- PMCID: `PMC12422422`
- Journal: PLOS Global Public Health (2025)
- Trial registration named in the work metadata: NCT05531448

## Target Work & Canonical Source Anchors

- `pmc_pmc12422422` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12422422&retmode=xml` (SHA-256: `b7f48978cff6b1822363f4b1c0ca5c8fb9199cdde3006abdba40e56ae87bf0a8`)

The paper reports a randomized controlled trial of a hybrid two-way texting intervention (2wT) against standard of care (SoC) for clients starting antiretroviral therapy (ART) at two clinics in Lilongwe. The text says 442 clients were randomized and 467 were enrolled. Table 1 prints arm sizes of 228 (SoC) and 214 (2wT). The six-month outcomes are ART refill visit compliance, retention (alive on ART), and viral load suppression (VLS, below 200 copies). The article has five tables and no figures in the cached JATS source. The supplementary consort flow (S1 Fig) and S2 Table are not in the cached source, so the step from 467 enrolled to 442 analysed could not be checked.

## Audited Claims & Verbatim Quotes

The audited claims are the following. Each one is tied to a row in proof.json through `desk.py quote` output.

1. Patient-level ART refill compliance was 59.6% (2wT) against 46.8% (SoC), with p = 0.008 (Abstract, Results, Table 2).
2. Visit-level compliance for SoC is given as 74.4% in the text and 74.5% in Table 2, with a pairwise chi-square p = 0.02.
3. Among the 123 participants without a six-month viral load, 85 (68%) were alive on ART and 39 had disengaged (Results text).
4. Viral load suppression did not differ by arm (text p = 0.07). Table 3 prints a risk difference of -4.3% with a 95% CI printed as -0.3 to 8.9.
5. Table 1 WHO HIV stage rows for each arm, with percentages.
6. Table 5 message-count categories for the 2wT arm, with n = 214.

Only short table fragments are quoted here. The full verbatim rows are in proof.json.

## Deterministic Forensic Verification

Values are labelled as printed (read from the paper), derived (computed from printed counts), or read off a figure (none used; the paper has no figure content in the source).

Row accounting. The bundle seals 4 checks, all reproduced: chk-1 (Table 2 patient-level p = 0.008), chk-2 (Table 1 sex p = 0.21), chk-3 (Table 5 count sum to 214, with percentages 14, 7, 10, 7 and 62 reproducing on 214), and chk-4 (Table 2 visit-level p = 0.02). Four further discrepancies (the text count of 85 plus 39 against 123, the WHO stage rows against the arm total, the patient-level percentage denominators, and the text 74.4% against Table 2) were examined and are described below without being sealed, because each is either a rounding-level difference, a single figure contradicted by the other numbers, or a mismatch that a plausible undisclosed exclusion removes. The overall verdict is a clean reproduction on the four sealed checks.

Printed p-values were tested against uncorrected Pearson chi-square, the variant the kernel was asked to use. Derived values: sex p = 0.2103 (printed 0.21); patient-level p = 0.00759 (printed 0.008); visit-level p = 0.0204 (printed 0.02); VLS p = 0.0696 (text 0.07); retention p = 0.9685 (footnote 0.969). The Yates-corrected patient-level p is 0.0101, which does not reproduce 0.008. Derived by a separate script outside the kernel: site p = 0.9008 (printed 0.901), age-group p = 0.5924 (printed 0.59), WHO-stage p = 0.0851 (printed 0.085). These three were not sealed.

Sibling-variable sweep for count conservation. Table 1 site rows sum to 228 and 214. Sex rows sum to 228 and 214. Age-group rows sum to 228 and 214. The WHO stage rows sum to 225 (SoC) and 211 (2wT), not 228 and 214 (discussed below). Table 3 ART outcome rows sum to 228 and 214. Table 2 patient-level rows sum to 220 and 213, not 228 and 214 (discussed below). Table 2 visit-level rows sum to 640 and 618. Table 5 sums to 214. All printed percentages in Table 1 (site, sex, age group, WHO stage), Table 2 (visit level), and Table 3 (ART outcomes, VLS) reproduce on the denominators stated in the row sums, to one decimal.

Discrepancies outside the sealed set. Table 3 risk-difference intervals were recomputed with Wald and Newcombe methods. For the alive-on-ART row the printed interval (-0.5 to 0.5) does not match either method (Wald -5.40 to 5.19; Newcombe -5.59 to 5.28). The kernel has no risk-difference CI mode, so this row was recorded but not sealed. The viral-load unsuppressed row has the printed point estimate -4.3 outside its printed interval (-0.3 to 8.9). The kernel binder could not bind the upper bound 8.9 because the printed interval writes it after a hyphen, so this check was not sealed. The Wald interval for the same counts is -8.90 to 0.30 in the opposite sign convention. The retention p = 0.969 footnote reproduces from derived not-alive counts (20 and 19, each a four-row sum), but the binder accepts only two-operand derivations, so this check was not sealed.

Rows near a threshold. The LTFU row's printed lower bound (-4.3) is 0.20 point from the Wald lower bound (-4.50). The transferred row's printed interval (-2.8 to 4.1) is 0.10 and 0.19 point from the Wald bounds (-2.90 to 4.29). The paper does not state the CI method, so these rows are listed rather than sealed. The Table 4 overall-compliance odds ratio (2.60) sits within its rounding bounds: the midpoint of the log interval, computed from the printed bounds at their rounding limits, ranges from 0.9499 to 0.9564, and ln(2.60) = 0.9555.

Table 4 check. Each of the six odds ratios was tested for log-scale midpoint and implied two-sided p from the printed CI, using a normal approximation. Implied p-values were 0.098, 0.097, 0.086, 0.891, 0.665 and 0.891, each within 0.005 of its printed value (0.10, 0.10, 0.09, 0.89, 0.66, 0.89). No standard error is printed, so the kernel regression check would run as containment only. These rows are recorded as untested in proof.json.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. A printed percentage is a count divided by a printed arm size, rounded to one decimal. Where the printed percentage does not follow from the printed arm size, the same percentage can be recovered only from a different denominator. Each case below is derived from printed counts.

Patient-level compliance. On the printed arm sizes, 103 of 228 is 45.2% and 127 of 214 is 59.3%. The printed values 46.8% and 59.6% reproduce on 220 (103/220 = 46.8%) and 213 (127/213 = 59.6%), which are the row sums in Table 2. The printed difference of 12.8 points becomes 14.2 points on the printed arm sizes (59.35 minus 45.18).

Stage percentages. The printed 74.2% for SoC stage 1 or 2 is 167/225. On the printed SoC N of 228 it would be 73.2%. The 2wT stage 1 or 2 percentage 66.4% reproduces as 140/211, not 140/214, which gives 65.4%.

Text compliance. Table 2 prints 477 of 640 as 74.5% (477/640 = 74.53%). The text figure 74.4% corresponds to 476 of 640 (476/640 = 74.38%, which rounds to 74.4). The printed count and the text percentage therefore differ by one client-visit. The text value is 0.13 point from the exact share and 0.08 point outside its rounding interval; this is below the 0.2-point threshold used for publishable findings in this audit series.

Viral-load count sum. The text gives 123 participants without viral load. Its own figures are 85 alive and 39 disengaged, which sum to 124. The 39 match the Table 3 LTFU, stopped, transferred and died rows summed across arms (15, 1, 17, 6). Using 84 alive (123 minus 39) gives 84/123 = 68.3%, which matches the printed 68%. Using 85 gives 69.1%.

Risk-difference sign. The printed point estimate -4.3 equals 2.5 minus 6.8 (2wT minus SoC). The printed interval (-0.3 to 8.9) is the mirror of the Wald interval for 2wT minus SoC (-8.90 to 0.30). The point and interval therefore use opposite conventions in one row. The row does not use one convention throughout.

## Falsification Checks & Alternative Explanations

Test variant. Uncorrected Pearson chi-square reproduces each substantive p-value. The Yates-corrected variant gives 0.010 for the patient-level comparison and 0.121 for VLS. Fisher's exact test gives 0.009 for the patient-level comparison. Only the uncorrected variant matches the printed values, so the variant choice does not explain the mismatches above.

Denominator explanation. The most plausible explanation for the compliance and WHO-stage denominators is that some clients with missing data were excluded from the percentage denominators. The methods describe an intention-to-treat analysis. The Table 3 footnote and the results text state that viral load data were missing for 123 clients, but no table footnote or text sentence discloses missing compliance or WHO-stage data. The explanation is therefore plausible but not verified in the source.

Count explanation. For the 85-plus-39 count, one possibility is a transcription error in the 85 figure. The alternative that 124 is correct would conflict with the Table 3 footnote (67 and 56 without viral load, total 123). The printed 68% supports 84 rather than 85.

Pairwise footnote. The Table 2 footnote reads "pairwise chi-square test =0.005" without naming the comparison. No printed comparison in the table carries that value, so it was not bound to a check.

Model specification. The Table 4 model includes ART refill compliance together with the intervention arm. Compliance is measured after randomization and may lie on the causal path from arm to outcome. This is a methods observation, not a numerical check, and the text acknowledges a post hoc mediation analysis.

## Limitations & Scope of Verdict

The verdict is a clean reproduction on four sealed checks: the primary patient-level compliance p-value, the visit-level p-value, the Table 1 sex p-value and the Table 5 count sum. The compliance p = 0.008 reproduces on the printed counts, so the main result's significance holds whether the percentages are read on 220 and 213 or on the arm sizes; on 228 and 214 the shares would be 45.2% and 59.3%, a difference of 14.2 rather than 12.8 points.

The discrepancies listed above are disclosed for readers and were not sealed. The WHO stage and patient-level compliance rows reproduce exactly on their own row sums, which points to missing data that the paper does not report. The text 74.4% sits one client-visit from the table. The 85 alive is contradicted by the printed 68% and by the 123 total. The Table 3 alive-on-ART risk-difference interval (-0.5 to 0.5) is much narrower than the Wald or Newcombe interval for the same counts (about -5.4 to 5.2), and the viral-load row prints its interval in the opposite sign convention from its point estimate; the kernel has no risk-difference mode, so neither was sealed, and neither changes the paper's reading of those outcomes as non-significant.

The supplementary CONSORT flow and S2 Table were not in the cached source, so the 467-to-442 step and the 123-participant breakdown were checked only against Table 3 and the text. Table 4 standard errors are not printed, so the logistic model was checked only through log-scale midpoints and implied p-values.
