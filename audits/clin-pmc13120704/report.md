# Audit Report: Clostridioides difficile colonization amplification despite limited in-hospital transmission: A modeling study.

- Work ID: `clin-pmc13120704`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004712`
- PMCID: `PMC13120704`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13120704` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13120704&retmode=xml` (SHA-256: `173f962d5f5de9b714435eede0414cbafb5ab3542ebcce826f8825a18d9ecd0a`)

The target paper is a compartmental model of C. difficile transmission in one academic hospital, calibrated to institutional data from 1 November 2019 to 31 May 2021. The Results report 43,320 admissions, 4,767 diarrhea episodes tested, 659 PCR-confirmed CDI episodes, and a final dataset of 639 CDI cases. The headline outputs are the median intrinsic reproduction number (Ri) and the colonization amplification index (Ai) over 1,000 randomly sampled parameter sets. The only printed table is the parameter table (Table 1). The data-availability statement names a GitHub repository and a Zenodo deposit. Neither was downloaded for this audit, so the simulation code was not executed and no sampled output was regenerated. The canonical source is the PMC JATS XML listed above, read from the cached full text.

## Audited Claims & Verbatim Quotes

Case flow (Results): "Based on laboratory tests conducted, 4,767 episodes of diarrhea were identified; of these, 659 (13.8%) episodes were confirmed as CDI by PCR. Among the confirmed cases, 10 (1.5%) episodes were considered duplicated due to testing intervals of less than 7 days, and 10 (1.5%) episodes were outpatients, resulting in a final dataset of 639 CDI cases."

Incidence (Results): "with 441 and 198 cases reported, respectively." The HCA-CDI and CA-CDI incidences are printed as 10.2 and 4.6 cases per 1,000 admissions, and the overall incidence as 14.8 per 1,000.

Admissions (Results): "recorded a total of 43,320 admissions, with an average of 76 admissions per day."

Central estimates (Results): "The median R i was 0.61 (Q1-Q3: 0.53, 0.71), with Ri < 1 in 99.8% of all parameter sets," and "was 1.9 (Q1-Q3: 1.7, 2.1), indicating that the number of colonized patients at discharge was approximately 90% higher than at admission."

Threshold sensitivity (Results and Abstract): "A i and R i increased by 11% and 21%, respectively, when a threshold of ≥1 day post-admission was used to define HCA-CDI." and "A threshold of 5 days post-admission reduced these metrics by 5% and 8%, respectively." The Results also state that "The median reproduction number increased from 0.56 to 0.74 as the time threshold decreased from 5 days to 1 day," and that "the A i ranged from 1.80 to 2.10 as the time threshold decreased from 5 days to 1 day."

Methods quotes used for the falsification fields: "we use the term specifically to refer to individuals who exhibit symptomatic infection and test positive for C. difficile by PCR" and "This classification is based on whether or not the time between a CDI diagnosis and the corresponding hospital admission exceeds a time threshold."

## Deterministic Forensic Verification

Three contingency checks were run with the `contingency` kernel. All three reproduced the printed arithmetic.

- chk-1 (case flow): 639 + 10 + 10 = 659, matching the printed confirmed total. The printed 1.5% for 10 of 659 was recomputed as 10/659 = 1.5175%, which lies inside the rounding interval for one decimal place, [1.45, 1.55). Verdict: REPRODUCED_CLEAN.
- chk-2 (PCR positivity): 659/4767 = 13.824%, which lies inside [13.75, 13.85) and therefore rounds to the printed 13.8%. The non-positive row (4,108) was not printed; it was derived as 4,767 minus 659, so this check tests the printed percentage and the printed total only. Verdict: REPRODUCED_CLEAN.
- chk-3 (healthcare-associated and community-associated split): 441 + 198 = 639, matching the printed final dataset. Verdict: REPRODUCED_CLEAN.

Values derived by the audit and not counted as checks, all consistent with the printed figures: 639/43,320 = 14.7507 per 1,000 (printed 14.8; the exact value lies 0.0007 above the 14.75 rounding edge, and the counts that round to 14.8 per 1,000 over 43,320 admissions run from 639 to 643); 441/43,320 = 10.18 per 1,000 (printed 10.2); 198/43,320 = 4.57 per 1,000 (printed 4.6). Values printed in the text were used as given; no value was read from a figure image.

Percentage changes derived from the printed medians, with bounds from the printed decimals (Ri and Ai treated as the values printed to two significant figures): Ri at 1 day, 0.74 against baseline 0.61, is +21.3% (bounds +19.5% to +23.1%; printed 21%). Ai at 1 day, 2.10 against baseline 1.9, is +10.5% (bounds +7.4% to +13.8%; printed 11%). Ri at 5 days, 0.56 against baseline 0.61, is -8.2% (bounds -9.8% to -6.6%; printed 8%). Ai at 5 days, 1.80 against baseline 1.9, is -5.3% (bounds -7.9% to -2.4%; printed 5%). All four printed percentages fall inside the bounds. The mapping of the endpoint values to the 1-day and 5-day thresholds follows the Results sentence describing the range and was not independently checked against the figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed case flow and the derivations above. It does not represent the compartmental model, which was not run.

For the printed PCR positivity of 13.8%, the numerator over 4,767 that rounds to 13.8% lies between 656 and 660 (interval 655.46 to 660.23). The printed 659 sits inside that range, so a count one to three lower or one higher would still print as 13.8%. For the printed 1.5% duplicate share over 659, only a count of 10 rounds to 1.5% (interval 9.56 to 10.21). For the printed incidence of 14.8 per 1,000 admissions over 43,320, the numerators that round to 14.8 run from 639 to 643, so the printed 639 is at the lower edge of that range. The printed 10.2 per 1,000 is consistent with 440 to 444 cases, and the printed 4.6 per 1,000 with 198 to 201 cases; the printed 441 and 198 both fall inside these ranges.

For the amplification and reproduction-number percentages, the uncertainty is dominated by the one-decimal rounding of the printed medians. The bounds in the previous section are the sensitivity bounds that the printed values support. They do not test the model.

## Falsification Checks & Alternative Explanations

The printed average of 76 admissions per day does not match the printed total with the study window stated in Methods. The window from 1 November 2019 through 31 May 2021 contains 578 calendar days, which gives 74.95 admissions per day from 43,320 admissions; 76 per day implies about 570 operating days (the range consistent with rounding to 76 is 566.3 to 573.8 days). The paper does not define the denominator for the daily average. A smaller number of operating days, or an exclusion not described in the text, would reconcile the figure. This mismatch is recorded here as a discrepancy and is not counted as a finding, because the denominator is undisclosed and the reconciliation is plausible.

Several printed values were not recomputed and are not counted. The median Ri and Ai, their interquartile ranges, the 99.8% and 95.3% statements about Ri below one, and the partial rank correlations in the supplementary tables depend on 1,000 random parameter draws, uniform sampling within plus or minus 20 percent, and a numerical calibration of the transmission rate. Those steps cannot be repeated from the printed text alone. The approximately 7.5% and 3.6% intervention effects in the Results and the curves in Figures 2 through 4 were not read; no figure value was used. The transmission rate delta is listed in Table 1 only as calibrated with data, so the calibration target could not be reproduced.

Alternative explanations for the reconciled counts were considered. Because the case-flow and percentage checks depend only on integers printed in the Results, a mismatch would require a transcription error in the text or a different denominator. Neither was found: the three contingency checks match the printed totals exactly, and the derived percentages match within their bounds.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to three contingency checks on the printed case-flow and incidence counts and the derived percentages described above. It does not cover the simulation outputs, the calibration, the sensitivity analyses, the intervention analysis, or any figure. The simulation code and the Zenodo deposit were not downloaded or executed for this audit. The verdict therefore says that the printed counts and the arithmetic built on them are internally consistent. It does not say that the model's reproduction number or amplification index would be reproduced by rerunning the simulations. The supplementary tables S1 to S3 were not downloaded or evaluated.
