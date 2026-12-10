# Computational Audit: Simoes et al. (2023), The Lancet Child & Adolescent Health

## Target Work & Canonical Source Anchors

This audit examines Eric A. F. Simoes, Shabir A. Madhi, William J. Muller, Victoria Atanasova, Tonya Villafana, and co-authors, "Efficacy of nirsevimab against respiratory syncytial virus lower respiratory tract infections in preterm and term infants, and pharmacokinetic extrapolation to infants with congenital heart disease and chronic lung disease: a pooled analysis of randomised controlled trials," published in The Lancet Child & Adolescent Health (2023; DOI `10.1016/s2352-4642(22)00321-2`, PMCID `PMC9940918`, trials `NCT02878330`, `NCT03959488`, and `NCT03979313`, cited 272 times in OpenAlex). The pooled intention-to-treat efficacy cohort comprises `2,350` infants (`786` assigned to placebo and `1,564` assigned to nirsevimab) followed for `150` days post-dose across the Phase 2b and MELODY randomized controlled trials.

One canonical public source record is SHA-256-pinned in `source_snapshot.json`:

- Canonical NCBI PubMed Central JATS XML (`pmc_clin9940918`, `PMC9940918`): SHA-256 `24115d382dcb0b69fa6bb60a521298d0282776b006c1bdecd6fb375ebc782ae7`.

The JATS XML metadata lists electronic publication on `2023-01-09` and three ClinicalTrials.gov identifiers (`NCT02878330`, `NCT03959488`, `NCT03979313`), with sponsorship by AstraZeneca and Sanofi disclosed in the text.

## Audited Claims & Verbatim Quotes

In Results Section 3 (`p[6]`), Discussion (`sec[4]/p[7]`), and Conclusion (`sec[4]/p[9]`), the authors highlight a reduction in all-cause antibiotic prescriptions following nirsevimab prophylaxis as an "unexpected finding" with potential benefits for infant microbiome preservation and antimicrobial stewardship. Table 3 (`id="tbl3"`, "Outpatient visits per LRTI and antibiotic prescription for any cause up to 150 days post-dose (intention-to-treat population)") reports both binary participant-level outcomes side by side across the exact same `2,350`-infant intention-to-treat sample. Three verbatim anchors are verified in `proof.json`:

- Table 3 header (`/pmc-articleset/article/body/sec[3]/p[6]/table-wrap/table/thead/tr[1]`): `"Placebo group (n=786) Nirsevimab group (n=1564) Relative risk reduction (95% CI) *"`.
- Table 3 Row 1 (`c1_tbl3_antibiotic_fragility_index` and `c3_tbl3_counts_and_pcts_clean`, `tbody/tr[1]`): `"Any antibiotic prescription 157 (20%) 269 34·6 (29·0–41·2) 258 (16%) 409 26·4 (22·8–30·6) 23·6% (3·8–39·3)"`.
- Table 3 Row 2 control (`c2_tbl3_outpatient_lrti_control_clean`, `tbody/tr[2]`): `"Outpatient visits for LRTI 133 (17%) 219 28·1 (23·5–33·8) 171 (11%) 253 16·3 (13·9–19·3) 41·9% (25·7–54·6)"`.
- Figure 1A attrition caption (`/pmc-articleset/article/body/sec[3]/p[3]/fig[1]/caption/p[2]`): `"among censored participants, 25 (2%) of 1545 nirsevimab recipients and ten (1%) of 735 placebo recipients were early discontinuations before day 151."`.

## Deterministic Forensic Verification

Running `tools/forensics/reproducibility_crisis.py` (`verify_evidential_fragility`, `mode="fragility_index"`, following Walsh et al. 2014) and `tools/forensics/stat_consistency.py` (`verify_contingency`) against the SHA-256-verified JATS XML of `PMC9940918` yields one confirmed evidential fragility anomaly alongside two clean controls:

1. Any antibiotic prescription (`c1_tbl3_antibiotic_fragility_index`): Testing the exact `2x2` intention-to-treat participant counts `[[157, 629], [258, 1306]]` (`n = 786` placebo, `n = 1,564` nirsevimab, `N = 2,350`) yields baseline two-sided Fisher's exact `p = 0.039072` (uncorrected Pearson chi-square `p = 0.036951`). Converting a single infant in the placebo arm from antibiotic-prescribed to non-prescribed (`[[156, 630], [258, 1306]]`) shifts two-sided Fisher's exact `p` to `0.050931`, crossing `alpha = 0.05`. The exact Walsh Fragility Index is `1` (`Fragility Quotient = 1 / 2,350 = 0.000426`, or `0.04%` of the cohort), which is `35` times smaller than the `35` infants documented as early discontinuations before day `151` (`25` nirsevimab plus `10` placebo; `EVIDENTIAL_FRAGILITY_ANOMALY`).
2. Outpatient visits for LRTI control (`c2_tbl3_outpatient_lrti_control_clean`): Testing the companion Table 3 endpoint `[[133, 653], [171, 1393]]` yields baseline Fisher's exact `p = 0.000067` and exact Walsh Fragility Index `25` (`Fragility Quotient = 0.010638`; `REPRODUCED_CLEAN`).
3. Table 3 arithmetic conservation control (`c3_tbl3_counts_and_pcts_clean`): Both printed percentages (`157 / 786 = 19.97% -> 20%` and `258 / 1564 = 16.50% -> 16%` under half-to-even rounding) and row totals reproduce cleanly (`REPRODUCED_CLEAN`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the Walsh et al. (2014) fragility framework, statistical significance on a binary trial outcome is fragile when the minimum number of participant outcome reclassifications required to push exact two-sided `p >= 0.05` is smaller than the number of participants with incomplete follow-up. Here, reversing just one infant's prescription status out of `2,350` (`157 -> 156` in placebo, `p = 0.0509`, or `258 -> 260` in nirsevimab, `p = 0.0558`) eliminates binary participant-level significance at `alpha = 0.05`. Because `25` nirsevimab infants and `10` placebo infants discontinued early before day `151`, even a minor differential missing-outcome rate among those `35` early discontinuations spans far more than one binary event. By contrast, the trial's primary RSV LRTI endpoint (`51 / 786` placebo versus `19 / 1,564` nirsevimab, Fisher's exact `p < 10^-10`) and the companion Table 3 all-cause LRTI outpatient visit endpoint (`133 / 786` versus `171 / 1,564`, `FI = 25`) withstand substantially larger perturbations without losing significance.

## Falsification Checks & Alternative Explanations

Three alternative explanations were examined before confirming the fragility finding. First, Table 3 reports a relative risk reduction of `23.6% (95% CI 3.8-39.3)` based on event rate per `100` infants (`269` events in `786` placebo infants versus `409` events in `1,564` nirsevimab infants) rather than binary participant-level incidence. Count-rate regression counts repeat antibiotic courses within the same infant and narrows the confidence interval (`lower bound 3.8%`, barely above zero), yet even under the paper's own event-count metric the interval sits within `3.8` percentage points of the null and remains vulnerable to unrecorded prescriptions among `35` early discontinuations. Second, all arms and both rows of Table 3 were tested together without omission, confirming that fragility is specific to the exploratory antibiotic-prescription endpoint rather than an artifact of sample size. Third, exact arithmetic checks on Table 3 confirmed that the finding reflects genuine boundary statistical fragility rather than a transcription error in the reported counts.

## Limitations & Scope of Verdict

This audit evaluates participant-level binary outcome fragility and arithmetic conservation from the canonical JATS XML of `PMC9940918`. It does not re-estimate the trial's negative-binomial or Poisson recurrent-event rate model from individual-level patient diaries (which are not publicly deposited), nor does it question the trial's primary efficacy result (`79.5%` reduction in medically attended RSV LRTI) or the `41.9%` reduction in all-cause LRTI outpatient visits, both of which remain statistically solid under sensitivity checks.

## License & AI-Assistance Disclosure

The audit report prose, structured proof metadata, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`, and the verification code in `tools/` is licensed under `Apache-2.0`. This audit was assembled with AI-assisted forensic tooling (`claude-opus-4-6`) and verified deterministically against SHA-256-pinned NCBI PubMed Central XML with RFC 3161 cryptographic timestamping.
