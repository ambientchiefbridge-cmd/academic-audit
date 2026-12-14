# Audit Report: Improving Medication Classification in GLP-1RA Research: Feasibility of a Photo-Review Protocol.

- Work ID: `psyc-pmc13595039`
- Track: `psych-behavior`
- DOI: `10.1002/osp4.70200`
- PMCID: `PMC13595039`
- Journal: Obesity science & practice

## Target Work & Canonical Source Anchors

- `pmc_pmc13595039` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13595039&retmode=xml` (SHA-256: `a9905821dbabd3722bcbffcdd057d8a8c2566c83e5952903b01680d7464b353a`)

The target is a 2026 cross-sectional online study of U.S. adults recruited through Prolific between October 2025 and January 2026. Eligible participants reported at least three months of once-weekly injectable semaglutide or tirzepatide use. Of 419 completed, non-duplicate screening responses, 47 were excluded and 50 eligible participants did not finish the main survey, which leaves an analytic sample of 322 (derived: 419 - 47 - 50 = 322, matching the printed N). Two blinded coders assigned each medication photo to one of four FDA-approved branded categories or to a compounded category, and a second author adjudicated discrepancies. The self-report item included "None of the above (please specify)", which the authors treated as compounded use.

The audit used only the cached JATS XML text and tables. The two figure images were not used, and no value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The central quantitative claims are the agreement between self-reported and photo-coded medication type, the number of photo-coded compounded users, and the collapsed branded-versus-compounded performance figures. Two verbatim passages anchor the checks. In Results 3.3 the paper states that "266 of the 322 participants were classified concordantly by self-report and photo coding, yielding 82.61% agreement." The same section states that "sensitivity was 34.94% (29/83)", with specificity, positive predictive value and negative predictive value printed as 100% (239/239), 100% (29/29) and 81.57% (239/293). The Methods (2.6) state that agreement was summarized with percent agreement and Cohen's kappa with 95% confidence intervals.

The printed kappa values are 0.78 (95% CI [0.73, 0.83]) for the five-category comparison and 0.44 (95% CI [0.33, 0.56]) for the collapsed branded-versus-compounded comparison. The printed Table 1 gives age as 45.06 (SD 12.14) and subjective social status as 5.42 (SD 1.63). The Table 2 cell counts were read from the table's cell sequence in the source XML, and the same counts appear in the text.

## Deterministic Forensic Verification

Four checks were run and all four matched their printed values. Two GRIM checks tested the printed means for age (45.06) and subjective social status (5.42) at N = 322, using the printed precision and the integer-valued scales described above. Two contingency checks tested the five-by-five Table 2 cell counts against the printed row and column totals, and a collapsed two-by-two table derived from the same counts against the four printed percentages. Every check reproduced within rounding.

Several further values were recomputed by hand and are not entered as checks because no check type applies to them directly. The five-category Cohen's kappa from the Table 2 counts is 0.7833 (derived), which rounds to the printed 0.78. The collapsed kappa is 0.4436 (derived), which rounds to the printed 0.44. Percent agreement is 266/322 = 82.61 percent (derived). The Table 1 percentages for photo-coded type, race, ethnicity, education, sex, treatment duration, payer, and prescriber type each recompute from the printed counts to the printed one-decimal value (derived). The participant flow counts also reconcile: 432 - 6 - 7 = 419 (derived), 419 / 1209 = 34.7 percent (derived), and the 47 exclusions sum to the printed total (derived). The 22 photo-based exclusions are the printed values 12, 3, 1 and 6 (derived).

The kappa confidence intervals were reproduced with the multinomial delta-method standard error. For the five-category kappa this gives 0.7331 to 0.8335 (derived), which rounds to the printed [0.73, 0.83]. For the collapsed kappa it gives 0.3311 to 0.5561 (derived), which rounds to the printed [0.33, 0.56]. The paper does not name its interval method, so this match is an observation about the printed interval and not a verified procedure. Two other standard-error formulas give different intervals for the collapsed kappa: a simple variance formula gives 0.3082 to 0.5790 and a null-hypothesis formula gives 0.3528 to 0.5343 (both derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the 322 self-reports and photo codes were compared and where the operationalization enters. The mechanism that matters most for the printed agreement is the mapping of the "None of the above" self-report to compounded use. That mapping is stated in the Methods (2.6). It makes 29 cells count as concordant (derived from the Table 2 diagonal: the compounded column's diagonal cell is 29). Under the same counts, 54 photo-coded compounded participants self-reported a branded product and are discordant under any mapping. The photo-coded compounded total is 83 (derived: 19 + 5 + 15 + 15 + 29, matching the printed column total).

As a sensitivity analysis, if the 29 "None of the above" responses were instead counted as discordant, concordance would fall to 237 of 322, or 73.60 percent (derived: (266 - 29) / 322 = 0.73602). This value is a counterfactual computed for this report and is not a figure the paper reports.

Rounding bounds were computed for the printed percentages. For the printed 34.94 percent with denominator 83, only the count 29 produces that value at two decimals; 28 gives 33.73 and 30 gives 36.14 (derived). For the printed 82.61 percent with denominator 322, only 266 produces that value; 265 gives 82.30 and 267 gives 82.92 (derived). Every printed percentage in the Results and Table 1 falls inside its rounding interval given the printed counts. No printed value would have needed a different count to reproduce it.

## Falsification Checks & Alternative Explanations

The most direct alternative to a transcription error is a misplaced cell in Table 2. The table was read from its XML cell sequence, and the margins, the diagonal, and the text counts (56 discrepant, 54 compounded discordant, two brand-to-brand discordant cells) all agree with that reading. A cell placed in a different column would have broken at least one printed margin. None did.

A second alternative explanation concerns the high positive predictive value (100 percent, 29/29) and specificity (100 percent, 239/239). These follow from the operationalization in which the "None of the above" response is treated as compounded, and the paper says that the photo codes were not validated against dispensing records or chemical assays. The printed figures therefore describe agreement between two measurement procedures and do not establish which procedure is correct.

A third alternative concerns the low collapsed kappa (0.44). The paper attributes part of the discordance to the absence of an explicit compounded option in the self-report item. The data available here contain no response-level information, so the arithmetic cannot separate instrument wording from individual reporting error.

Two items were seen but not counted. First, the intercoder kappa of 0.98 (95% CI [0.96, 1.00]) cannot be recomputed because the paper prints no coder-by-coder table, only five discrepant cases. Second, the printed range for subjective social status is 1 to 9, while the Methods describe a 1 to 10 scale. A range that does not reach the scale maximum is not a discrepancy by itself, and no value depends on it.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of printed numbers. It does not assess whether photo review correctly identifies medication, which the paper itself says was not externally validated. The checks used the printed Table 1 age and social-status means, the Table 2 counts and margins, and the printed collapsed performance figures. The printed kappa values and their intervals were recomputed by hand and are reported as derived.

Several parts of the paper were not checked. Individual-level data are available only on request, so no regression or sample-level recomputation was possible. Supporting Information S1 (Appendix Tables A and B) is not in the cached XML, so the collapsed-table appendix and the written-response themes could not be verified. Figure values, the photo materials, and coder-level data were not available. The BMI and weight means were not tested because the underlying values are not integer-valued and no check type applies to them.

Because the paper does not state its kappa interval method, the agreement of the printed intervals with the delta-method intervals is a derived observation and does not establish the method. The verdict should be read as stating that the printed numbers reproduce from the printed counts within rounding, with no arithmetic impossibility found.
