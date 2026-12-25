# Audit Report: A pilot clinical trial of recombinant human angiotensin-converting enzyme 2 in acute respiratory distress syndrome.

- Work ID: `clin-pmc5588692`
- Track: `clinical-trials`
- PMCID: `PMC5588692`
- Journal: Critical Care (London, England), 2017

## Target Work & Canonical Source Anchors

- `pmc_pmc5588692` (`jats_xml`): PMC full text, cached as `PMC5588692_fullText.xml` in the repository's local cache.
- `ctgov_nct01597635` (`clinicaltrials_json`): ClinicalTrials.gov record NCT01597635, cached as `NCT01597635.json`.

The target is a phase II pilot trial of recombinant human ACE2 (GSK2586881) in mechanically ventilated adults with ARDS. Part A was an open-label dose escalation in five participants. Part B randomized 39 participants 1:1 to three days of twice-daily infusions of 0.4 mg/kg or placebo (20 placebo, 19 active) before the study was terminated at a planned futility analysis. The paper reports safety, pharmacokinetics, RAS biomarkers, inflammatory biomarkers and physiological endpoints, with Bayesian posterior summaries for most endpoints. The precheck found one table, four figures, two supplement references and no statistical tests in the frequentist form that the kernel's NHST mode requires, so this audit tested the printed counts and percentages.

## Audited Claims & Verbatim Quotes

- Table 1 sex distribution: "Sex, n (%) Female 2 (40) 7 (35) 6 (32) Male 3 (60) 13 (65) 13 (68)", with "All subjects population 5 20 19".
- Safety percentages in Part B: "Four (20%) subjects on placebo experienced six SAEs, and three (16%) subjects treated with GSK2586881 experienced four SAEs".
- Deaths: "There were ten deaths in part B, including six (30%) subjects on placebo and four (21%) subjects who received GSK2586881".
- Any adverse event: "In part B, 29 (75%) subjects experienced an AE (Additional file 1 : Table S3)".
- Denominators: "Forty-six subjects were enrolled, of whom 44 (5 in part A and 39 in part B) received at least one dose" and "16 of 20 patients on placebo and 16 of 19 patients receiving GSK2586881".

## Deterministic Forensic Verification

Rows run: four printed count-and-percentage groups (Table 1 sex by part and arm, and the any-AE percentage) plus the safety percentages in the Results text. I sealed three checks. Two reproduce exactly: the Part A sex distribution (2 of 5 is 40%, 3 of 5 is 60%) and the Part B sex distribution by arm (7 of 20 is 35%, 13 of 20 is 65%, 6 of 19 is 31.6% printed 32%, 13 of 19 is 68.4% printed 68%). The third check is the discrepancy described next.

The SAE and death percentages also reproduce arithmetically: 4 of 20 is 20%, 3 of 19 is 15.8% (printed 16%), 6 of 20 is 30%, and 4 of 19 is 21.1% (printed 21%). They were not sealed, because the paper prints those counts as words ("Four", "three", "six", "four"). The input-binding rule needs a numeric token from the quoted passage, and none exists for those counts, so the rows are reported here as untested.

One check does not reproduce and is sealed as a finding. The text states that 29 (75%) of the 39 Part B participants had an adverse event. The exact value 29/39 is 74.36%, which rounds to 74%, not 75%. The printed count implies 74.4%, so the percentage is the value that misses. No integer count out of 39 rounds to 75%: 29 gives 74.4% and 30 gives 76.9%. The miss is 0.64 percentage points, and the severity tier is Tier 3 (minor rounding). The sealed finding is the only defect among the three sealed checks. The printed count and percentage were not reconciled with Additional file 1, Table S3, which was not retrieved.

Benign alternatives were rerun before sealing. A denominator of 38 gives 76.3%, and a denominator of 40 gives 72.5%. Neither reproduces the printed 75%, so the discrepancy is not explained by a plausible alternative denominator. No benign reading in the paper (footnote, missing-data denominator, or another stated population) is printed for this row.

Discrepancies and items not sealed, with reasons:

- Bayesian posterior summaries for PaO2/FiO2 at 168 h (ratio 0.85, CrI 0.62 to 1.1), peak airway pressure at 72 h (ratio 1.28, CrI 1.059 to 1.514, posterior probability 0.9946) and static compliance (ratio 0.58, CrI 0.303 to 1.308, posterior probability 0.0750). The paper does not state whether the intervals are symmetric on the log scale, nor whether the printed values are medians, so the midpoint and probability relations cannot be tested deterministically. The compliance row describes a credible interval that includes 1 as suggesting a statistically significant difference; the printed posterior probability is reported here as printed.
- The SAE and death percentages described above, which reproduce arithmetically but could not be bound to numeric tokens because their counts are printed as words.
- Table 1 continuous rows (age, BMI, time since ARDS, GCS, SOFA, PaO2/FiO2, PEEP and Ang II). Group means and SDs are printed with no overall value, so no weighted-mean conservation check applies.
- The percentages of participants with Ang II below 50 and 10 pg/ml, which are printed without counts in the main text.
- The text states that three subjects experienced fatal adverse events and that there were ten deaths in Part B. These are not necessarily inconsistent, because the paper does not define the two categories, so no check was run.

Count-only sums (for example 5 + 39 = 44 and 20 + 19 = 39) reconcile, and they were recorded as untested rather than as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed discrepancy, the sensitivity analysis holds the printed count fixed and varies the denominator over the values a reader could plausibly infer. Denominators 38 and 40 give 76.3% and 72.5%. Holding the denominator at 39, the printed 75% would need a count of 29.25, which is not an integer. The printed percentage therefore cannot be reproduced by any count and denominator pair in the printed population. The unsealed SAE and death percentages use the same Part B denominators (20 and 19) and reproduce, which is consistent with a single-value rounding slip in the 75% row rather than a systematic change to the denominator. This inference is not tested by the kernel.

For the two reproducing checks, the kernel's exact-percentage test was run at zero decimals. A value is treated as reproducing when its exact value rounds to the printed integer. The sex rows reproduce exactly at the printed decimals. The unsealed SAE and death rows reproduce by the same rounding test when computed by hand.

## Falsification Checks & Alternative Explanations

Alternative explanations for the 75% miss were examined. One is that the percentage was computed on a different denominator, for example 38 or 40 participants, which gives 76.3% or 72.5%. The main text states no such denominator for adverse events, and neither value rounds to 75%. A second is that the count of 29 is a typo for a count that reproduces 75% from 39, but no integer count does. A third is that the percentage came from the supplement's Table S3, which may use a different population. That supplement was not retrieved, so this third alternative is open. None of these explanations is confirmed by the paper.

For the Table 1 sex rows, the alternative that the denominators are the arm sizes after dropouts was checked: the printed arm sizes reconcile with the sex counts, so no alternative denominator is needed.

For the unsealed SAE and death rows, the denominators of 20 and 19 are the arm sizes in the Results text. An alternative denominator (the number with evaluable safety data) is not stated, and the printed percentages reproduce with the arm sizes.

The paper's own missing-data disclosure applies to the Results analyses, not to the AE counts. The Discussion says that "some of the analyses were impacted by missing data". That disclosure does not name the AE denominator, so it does not explain the 75% row.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, from one sealed kernel discrepancy of Tier 3, with two further sex-distribution checks that reproduce. The finding does not affect the paper's headline safety conclusion, which rests on the absence of hypotension and on the counts that reproduce. The headline_finding_impact is recorded as does_not_affect_headline.

The audit did not seal the SAE and death percentages, because their counts are printed as words. It did not analyse the Bayesian posterior summaries for PaO2/FiO2, peak pressure and compliance, the RAS and inflammatory biomarker figures, or the Additional file 1 supplement, which was not retrieved. The registry record was read from the cache. registry_diff was not run in this pass, so the endpoint comparison is recorded as untested. On a read of the cached record, the registered primary outcomes are safety measures, which matches the paper's stated primary objective, and the PaO2/FiO2 futility endpoint is registered as a secondary outcome; the paper discloses a protocol amendment that changed the interim analysis to a futility analysis on PaO2/FiO2.

Neutral scope: this report describes printed numbers, verbatim source quotes and deterministic kernel outputs. It makes no statement about the authors' intent, and it does not assess the clinical merit of ACE2 as a treatment.
