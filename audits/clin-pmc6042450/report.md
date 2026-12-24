# Audit Report: Allogeneic cell therapy using umbilical cord MSCs on collagen scaffolds for patients with recurrent uterine adhesion: a phase I clinical trial.

- Work ID: `clin-pmc6042450`
- Track: `clinical-trials`
- DOI: `10.1186/s13287-018-0904-3`
- PMCID: `PMC6042450`
- Journal: Stem cell research & therapy

## Target Work & Canonical Source Anchors

The audited source is the JATS XML of PMC6042450 (`pmc_pmc6042450`), a 2018 report in Stem Cell Research & Therapy of a prospective, non-controlled phase I trial. Twenty-six women with recurrent intrauterine adhesions received umbilical cord-derived mesenchymal stromal cells on a collagen scaffold after adhesiolysis. The trial record `ctgov_nct02313415` (ClinicalTrials.gov API v2, SHA-256 `ecec37ab65d68fc0eb5973a695d5b12b2f46d3fd0298977ced8c124e1ffe89cb`) reports enrollment 26 (actual), phase listed as "NA", a 30-month follow-up for live birth, and a last update posted 2017-10-24. The paper reports 25 patients in the second-look analysis and follows them to August 2017.

Run summary: three kernel checks were sealed as FINDING_CONFIRMED (one `registry_diff`, one `grim`, one `claim_consistency`). Two further computed discrepancies, in the age summary and the post-treatment SD, rest on 25 or 26 individual rows, more operands than the kernel's input bindings accept; they are listed below without sealing. The bundle's overall verdict is FINDING_CONFIRMED.

## Audited Claims & Verbatim Quotes

The registry-comparison anchor is the Efficacy assessment sentence stating the primary outcomes (the IUA score and the maximum endometrial thickness), together with the sentence listing live birth rate among the secondary outcomes. The count anchor is the Baseline characteristics sentence stating that all 26 patients had at least one unsuccessful attempt and an average of 2.34 attempted hysteroscopy surgeries. The range anchor is the sentence stating an average infertility duration of 4.46 ± 2.73 years with a range of 2 to 16 years. The comparison value 14 is the largest printed cell in the infertility column of Table 1. The Table 1 quote contains the printed row values.

## Deterministic Forensic Verification

Sealed checks:

1. `registry_diff` (`registry-primary-outcome-switch`): published primary outcomes are the IUA score and the maximum endometrial thickness, and the analysed count is 25. The registry record lists one primary outcome, live birth rate at 30 months. It lists the paper's two primary outcomes, reduction of intrauterine adhesion and change of endometrial thickness, as secondary outcomes at 3 months. The paper lists live birth rate as secondary, so the primary and secondary roles are reversed between the two documents. The paper calls its results mid-term and does not mention the difference. Token overlap is 0 between each published primary outcome and the registered primary, below the 0.25 threshold. Verdict: REGISTERED_ENDPOINT_DIVERGENCE.
2. `grim` (`grim-hysteroscopy-attempt-mean`): n = 26, reported mean 2.34, two decimals, one item per score. Verdict: ARITHMETIC_IMPOSSIBILITY. The Table 1 counts give 10 patients at 1 attempt, 9 at 2, 4 at 4, 1 at 5, and 2 at 6 (the two above five, taken as 6, the minimum consistent with the text). The total is 61, and 61/26 = 2.3462, which rounds to 2.35, not 2.34. The attempt distribution given in the text matches these counts exactly.
3. `claim_consistency`, matched mode (`claim-infertility-duration-range`): text upper bound 16 years against a largest printed table value of 14 years for the same variable and population. Verdict: CLAIM_CONSISTENCY_MISMATCH. The text's mean 4.46 and SD 2.73 reproduce exactly from the 26 printed durations (4.4615 and 2.7310), which supports treating the two values as the same variable.

Reruns under benign alternatives:
- Grim, 25 patients instead of 26: the means are 2.32 or 2.36, so 2.34 is still impossible.
- Grim, truncation instead of rounding: 2.3462 truncates to 2.34. The paper states no rounding convention. It does not truncate throughout: the pre-treatment SD computes to 1.5089 and is printed 1.51. The half-unit tolerance does not accept a truncated value, so the check was sealed as a finding. The discrepancy is tier3 minor rounding.

Discrepancies computed from Table 1 but not sealed, because each table value is derived from 25 or 26 separate rows and the input bindings accept at most two printed operands:
- Age: Table 1 gives a mean of 34.85 and SD of 3.74 (range 27 to 42). The text gives 35.1 ± 3.8. The text counts (11 over 35 and 15 under 35) differ from the table counts (9 over 35, 1 at 35, 16 under 35).
- Post-treatment IUA SD: the 25 printed post values give a sample SD of 3.2290, which rounds to 3.23 against the printed 3.22. The mean 5.52 reproduces. A GRIMMER check on the printed pair (n = 25, mean 5.52, SD 3.22, integer scores 0 to 10) is feasible, so the kernel does not flag the printed pair itself; the difference appears only against the rows.
- Pre-treatment IUA: the mean 9.12 and SD 1.51 reproduce from the 25 printed values.

Non-numeric observation, not sealed: the abstract's list of upregulated markers includes vimentin, while the Results list ΔNp63, Ki67, ERα and vWF. The Methods list ΔNp63, Ki67, ERα and vWF.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the mean-count finding, the counterfactual is the set of integer totals over 26 patients. The totals 60 and 61 bracket the printed value at 2.3077 and 2.3462, and neither rounds to 2.34. The printed mean would be reproduced by a total of 60.84 (2.34 × 26), which is not an integer. For the range finding, the printed Table 1 maximum would need to be 16 for the text range to match; no printed cell is 16, and the largest is 14. For the registry finding, the registered primary outcome would need to contain the published terms (IUA score or thickness) for the switch to disappear; the current record does not.

Sensitivity to the rounding convention: the half-unit rule gives a tolerance of 0.005 for a two-decimal mean. The gap between 2.3462 and 2.34 is 0.0062, which is outside that tolerance. A truncating convention would remove the gap, which is why the rounding convention is stated as an assumption in the falsification section.

## Falsification Checks & Alternative Explanations

Alternative explanations considered:
- A different denominator for the attempt mean (25 patients) was tested and fails as well.
- A truncating rounding rule would reproduce the 2.34 printed value. This is an explanation the paper does not state, so it was tested and recorded, not used to clear the finding.
- A registry update after the paper could in principle account for the endpoint difference. The current record was last updated on 2017-10-24, and the archived pre-completion snapshot was not read, so this alternative is not ruled out. The paper also does not disclose any amendment, which is why the registry check is sealed as a finding and not as a clean match.
- The infertility range may refer to a different start point. The paper states no such definition, and the text mean and SD match the table exactly, so the alternative was not accepted.

Registry phase: the registry lists phase "NA" while the paper and abstract call the trial a phase I trial. This is a labelling difference and was not sealed.

## Limitations & Scope of Verdict

The verdict covers three sealed checks, all of which are FINDING_CONFIRMED. It does not cover the endometrial thickness values, the P < 0.01 test, the blood-count table, the supplementary files, or the histology and STR results, none of which have printed individual-level data in the cached source. The registry history beyond the current record was not examined. The paper's safety conclusions and its efficacy conclusions are not assessed here beyond the outcome-definition discrepancy and the arithmetic mismatches above.

Two points remain open: the registry check depends on the current record only, and the 2.34 mean would match if that one value had been truncated. The report states the verdict as found by the deterministic checks and makes no statement about intent.
