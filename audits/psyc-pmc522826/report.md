# Audit Report: Validity and reproducibility of an interviewer-administered food frequency questionnaire for healthy French-Canadian men and women

- Work ID: `psyc-pmc522826`
- Track: `psych-behavior`
- DOI: `10.1186/1475-2891-3-13`
- PMCID: `PMC522826`
- Journal: Nutrition Journal

## Target Work & Canonical Source Anchors

- `pmc_pmc522826` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=522826&retmode=xml` (SHA-256: `7a2909970748cbc0d16e62ee3cfa5c8c991db710a39a45a13238f4fa455ecb82`)

The paper (Goulet et al., 2004) reports two studies. Study 1 compares an interviewer-administered food frequency questionnaire (FFQ) with a 3-day food record in 71 women during a 12-week dietary intervention (Tables 1 to 3). Study 2 compares two FFQ administrations four weeks apart in 32 participants, 17 men and 15 women (Tables 4 and 5). The publisher PDF was not retrieved. All quotations and cell values come from the cached JATS full text, in which table cells are flattened into running text. Table 4 does not print its n; the value 32 is taken from the Study 2 results paragraph. Table 2 reports means and standard deviations of within-person changes but no standard deviation of the between-method difference, so its stars cannot be recomputed.

## Audited Claims & Verbatim Quotes

The audit covered five groups of printed values. First, the exact-agreement and quartile percentages of Tables 3 and 5. Second, the Spearman coefficients and their significance stars in Tables 1 and 4. Third, the percentage differences in Tables 1 and 4, which the footnote defines as (FFQ minus food record) divided by the food record value, times 100. Fourth, the counts, percentages and ranges stated in the Abstract and Results. Fifth, the participant flow.

Quotations used as locators for the sealed check:

- Table 5, PUFA row: "PUFA (g) 50.0 62.5 46.7".
- Results, Study 2: "The 32 subjects in study 2 had a mean BMI".
- Table 1 footnote a, containing the constant 100 used to convert percentages to proportions: "(value derived from FFQ-value derived from 3-day food record)/(value derived from 3-day food record) × 100".

## Deterministic Forensic Verification

Grim checks were run on every percentage in Tables 3 and 5, 66 values in total, each against the printed total and against the block sizes implied by the other values in its column. Table 3, exact-agreement column (11 values, n = 71): all 11 reproduce. Table 3, lowest-quartile column (11 values): all 11 reproduce with a block size of 17. Table 3, highest-quartile column (11 values): 10 reproduce with a block size of 18; MUFA at 36.8% does not (unsealed, see below). Table 5, exact-agreement column (11 values, n = 32): 10 reproduce; PUFA at 46.7% does not (sealed). Table 5, lowest-quartile column (11 values): 10 reproduce with a block size of 8; protein at 28.6% does not (unsealed). Table 5, highest-quartile column (11 values): all reproduce with a block size of 8.

One check was sealed as FINDING_CONFIRMED: chk-t5-pufa-exact-grim. Its denominator is the printed total of 32, which is the denominator the exact-agreement column uses. The protein and MUFA cells were not sealed. They are shares of one quartile group, and the paper prints no quartile group sizes. The printed totals of 32 and 71 are not their denominators: at 71, sibling values of the same column such as 38.9 and 27.8 fail as well.

Spearman coefficients: 37 printed values in Table 1 (n = 71) and 37 in Table 4 (n = 32) were tested with the two-sided t approximation, df = n minus 2, using the rounding bounds of r. Two star levels contradict the footnote under a two-sided test. Table 1 energy, r = 0.29 printed "**", gives p = 0.0142 (range 0.0125 to 0.0160), which is above the 0.01 threshold for two stars. Table 4 vitamin C, energy-adjusted, r = 0.62 printed "***", gives p = 0.000154 (range 0.000131 to 0.000180), above the 0.0001 threshold for three stars. Under a one-sided test both values are consistent with their printed stars (one-sided p of 0.0071 and 0.000077). The paper does not state whether tests are one- or two-sided, so neither is sealed. Four Table 4 unadjusted values carry one star while their two-sided p is at or below 0.01: lipids 0.47 (p = 0.0066), SFA 0.51 (p = 0.0029), MUFA 0.52 (p = 0.0023) and cholesterol 0.47 (p = 0.0066). The footnote defines one star as p at or below 0.05, so these are not contradicted by the printed footnote, and they are not sealed. Within Table 1, SFA, cholesterol and DHA at 0.30 print two stars with p between 0.0097 and 0.0125; this straddles 0.01 and is consistent with r rounding to 0.305, so it passes. Table 1 energy at 0.29 (two stars) and Table 1 lipids at 0.29 (one star) report the same r at the same n with different stars; this is the same conflict as the energy finding above.

Percentage differences: the 19 printed differences in Table 1 were recomputed from the printed means and reproduce to printed precision for 18 rows. Cholesterol is the exception. The printed means 280.1 and 300 give 7.10%, and the range allowed by printed precision is 6.91% to 7.30%, while the table prints 7.5. No kernel mode takes two printed means and computes a percentage difference, so this discrepancy is not sealed. All 19 differences in Table 4 reproduce within 0.05 points.

Not testable: the Table 1 and Table 2 t-test stars (the test statistics need standard deviations of the between-method differences, which are not printed; tests were run on log-transformed values for several variables); the week-12 results described as "data not shown"; and the 2.6% and 5.1% extreme-quartile misclassification rates, which are also not shown.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the PUFA exact-agreement cell (printed 46.7%, n = 32), the attainable values are 14/32 = 43.8% and 15/32 = 46.9%. Both values are derived by the reviewer from the printed total. Neither equals the printed value after rounding. Replacing 46.7% by 46.9% would change the eleven-variable mean of exact agreement from 45.73% to 45.74% (derived), so the text average of 45.7% holds either way. The sealed finding is therefore a single-cell arithmetic discrepancy, not a change to the average.

For the unsealed protein lowest-quartile cell (printed 28.6%), the other ten lowest-quartile values reproduce with a block size of 8 (derived from 32 divided by 4). With block size 8 the protein cell gives 2/8 = 25.0% or 3/8 = 37.5%, so the printed value fails at block size 8. A block size of 7 reproduces 28.6% (2/7, derived). Ties at a quartile cut-point can change a group size, so a group of 7 for this one nutrient cannot be excluded.

For the unsealed MUFA highest-quartile cell (printed 36.8%), the ten other highest-quartile values reproduce with a block size of 18 (derived from 71 divided by 4, rounded). At 18 the MUFA cell gives 6/18 = 33.3% or 7/18 = 38.9%. A block size of 19 (7/19 = 36.8%, derived) reproduces the printed value, and ties could give a group of 19 for this one nutrient.

The printed-precision bound on each one-decimal percentage is plus or minus 0.05 points. The sealed value does not fall within that bound of an attainable count. The Abstract's 35% and 46% agreement averages are computed from Table 3 (35.09%, derived) and Table 5 (45.73%, derived). The MUFA and protein cells enter no average. The PUFA cell enters the Table 5 average, but the attainable value 46.9% leaves that average at 45.7% as well.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for each cell that did not fit its column. For the PUFA cell, a 30-subject denominator gives 14/30 = 46.7% (derived) and would reproduce the printed value. The paper states that 32 subjects were analysed in Study 2 and that the analyses used 17 men and 15 women. The only exclusions it describes are the seven participants who did not complete the second FFQ. A 30-subject base would require exclusions the text does not describe, so this alternative is treated as ruled out.

For the protein cell, a block size of 7 reproduces the value, as noted above. An even split of 32 subjects gives 8 per quartile, and the other ten lowest-quartile values fit 8. The quartile sizes are not printed, so a group of 7 is not ruled out and the cell is left unsealed.

For the MUFA cell, a block size of 19 reproduces the value. An even split of 71 gives blocks of 17 or 18, and the other highest-quartile values fit 18. The sizes are again not printed, so the cell is left unsealed.

The two star findings that depend on tails were not sealed, as stated above. Two-sided p values were used as the reference, which is the usual default for the software the paper names, but the paper does not state the tails. The four Table 4 unadjusted values printed with one star were not sealed: the footnote defines one star as p at or below 0.05, which these values also satisfy, so under the footnote's literal wording the printed symbols are not contradicted.

Text checks against the tables, all recomputed by the reviewer. The Abstract says lipids reached 0.83 after energy adjustment for reproducibility. Table 4 prints 0.82 for lipids and 0.83 for protein. The gap of 0.01 lies within the two half-units of rounding, so this is a label mismatch and not a sealed value. The Discussion gives a range of 0.62 (vitamin C) to 0.83 (protein) for energy-adjusted reproducibility coefficients. Table 4 prints a lower energy-adjusted value of 0.55 for EPA and a higher value of 0.87 for soluble fibre, so the stated range does not match the printed set. This is a range statement with no single matched quantity, so it is reported and not sealed. The Results list EPA and DHA (energy-adjusted 0.55 and 0.56) among values "0.6 < r < 0.7"; the Methods use a 0.5 to 0.7 band for "well correlated", under which both fit.

Boundary wording: the Results say the difference for total lipids and MUFA was "below 15%", but MUFA prints 15.0. The Results say fibre differed "below 10%", but total dietary fibre prints minus 10.0. The Results say 14 of 19 nutrients were within 10% at week 0; this count holds on the printed differences, while recomputed fibre is minus 10.05%, which gives 13. These are boundary cases inside printed precision and are not findings. The Table 3 text refers to "tertile" where the table reports quartiles.

Confirmed text figures: 34% (n = 24) and 38% (n = 27) of 71 women is 33.8% and 38.0% (derived). The Table 3 average of 35.1% and the Table 5 average of 45.7% both reproduce. Study 2 participant counts reproduce: 20 men minus 3 gives 17, 19 women minus 4 gives 15, and the total is 32. Study 1 flow reproduces: 77 minus 3 that left, minus 1 without a week-12 FFQ, minus 2 without complete food records gives 71. The Discussion's micronutrient range of 0.19 to 0.56 cannot be matched to a defined subset of the printed values, so it is reported as unclear.

## Limitations & Scope of Verdict

This verdict covers one printed percentage. It does not establish that the remaining printed values, the text or the unshown week-12 analyses are correct, and passing some checks provides no assurance about unexamined claims. The publisher PDF was not retrieved, so any table content lost in the XML flattening was not compared. The quartile sizes, the Table 4 sample size and the tails of the correlation tests are not printed, which is why the protein (28.6%) and MUFA (36.8%) quartile cells are listed as unsealed. Counts across the paper: 66 grim-tested percentages, 74 correlation coefficients with stars (37 per table), 19 recomputed differences in Table 1, 19 in Table 4, and 1 sealed FINDING_CONFIRMED check. Whether the two star findings stand depends on the tails of the test, which the paper does not state, so they were not sealed. The cholesterol percentage discrepancy is real under the stated formula but cannot be sealed with any kernel mode. No prior retraction, expression of concern or post-publication notice was found by the cached precheck.
