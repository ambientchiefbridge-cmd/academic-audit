# Audit Report: Impact of diabetes on the effects of sodium glucose co-transporter-2 inhibitors on kidney outcomes: collaborative meta-analysis of large placebo-controlled trials

- Work ID: `clin-pmc7613836`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)02074-8`
- PMCID: `PMC7613836`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2022 Lancet collaborative meta-analysis of 13 large, double-blind, placebo-controlled SGLT2 inhibitor trials totaling 90 413 randomized participants (90 409 analyzed after excluding four with uncertain diabetes status), registered in PROSPERO (CRD42022351618). The canonical anchor is the NCBI PMC JATS full text (`pmc_pmc7613836`), recorded with its SHA-256 checksum in `source_snapshot.json`. Note that ClinicalTrials.gov record NCT05374291 cached during precheck is an ongoing external trial (RENAL LIFECYCLE) cited in the Discussion as future evidence rather than a registration for this meta-analysis.

All values below are printed in the JATS XML unless marked as derived. The JATS file contains one summary table (`tbl1`) and five figure entries; no figure images were read.

## Audited Claims & Verbatim Quotes

We audited trial-level participant counts and diabetes subgroup sums in Results and Table 1, as well as the three headline pooled relative risks and 95% confidence intervals in Results. The Results section reports: "five trials included 21 947 patients with heart failure (11 305 with diabetes, 10 638 without diabetes, and four with uncertain status); and four trials included 25 898 patients with chronic kidney disease (20 931 with diabetes and 4967 without diabetes; table)." For headline efficacy, the Results report "kidney disease progression by 37% overall (RR 0·63, 95% CI 0·58–0·69; figure 1 )", "acute kidney injury by 23% overall (RR 0·77, 95% CI 0·70–0·84)", and "cardiovascular death or hospitalisation for heart failure by 23% (RR 0·77, 95% CI 0·74–0·81; figure 3 )".

## Deterministic Forensic Verification

Four deterministic kernel checks were run:

1. `chk-subgroup-diabetes-counts` (`contingency`): The heart failure subgroup counts (`11 305` with diabetes, `10 638` without diabetes) sum to `21 943` (leaving exactly the `4` excluded participants from DELIVER to reach `21 947`). The chronic kidney disease subgroup counts (`20 931` with diabetes, `4967` without diabetes) sum to `25 898`. Across all 13 trials in Table 1, individual trial sizes sum to `90 413` (`42 568 + 21 947 + 25 898`), and overall analyzed proportions (`74 804 / 90 409 = 82.74%` and `15 605 / 90 409 = 17.26%`) match printed `82.7%` and `17.3%`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-rr-kidney-progression` (`table_ratio_and_subgroup`): For RR `0.63 (0.58–0.69)`, the derived geometric midpoint is `0.6326` (rounds to `0.63`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-aki-overall` (`table_ratio_and_subgroup`): For RR `0.77 (0.70–0.84)`, the derived geometric midpoint is `0.7668` (rounds to `0.77`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-cv-death-hhf` (`table_ratio_and_subgroup`): For RR `0.77 (0.74–0.81)`, the derived geometric midpoint is `0.7742` (rounds to `0.77`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also scanned all 34 printed relative risks with 95% confidence intervals in the Results text and all percentages in Table 1 (`Proportion with diabetes` and `Proportion with heart failure` across all 13 included trials). Every single trial-level percentage in Table 1 and every pooled and subgroup RR across the Results text satisfies exact arithmetic conservation and log-scale CI symmetry within rounding bounds.

## Falsification Checks & Alternative Explanations

Because inverse-variance meta-analysis pools log-transformed trial RRs or HRs, log-scale CI symmetry is an exact mathematical property of the printed summary intervals. The largest midpoint difference among all 34 scanned ratios is for non-cardiovascular death (`0.94`, `95% CI 0.88–1.02`, geometric midpoint `0.9474`), which lies within rounding bounds of the two-decimal interval (`0.941` to `0.953` vs `0.935` to `0.945` — difference `0.0074`, well under `0.03 * r`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited participant sums, Table 1 trial counts, and printed pooled relative risks and confidence intervals. Individual trial event counts inside the forest plots (Figures 1 to 4) and the online appendix (`pp 3–23`) were not digitized or re-pooled from raw trial arm counts. PROSPERO registration CRD42022351618 is noted in the Methods, and no clinical trial registry diff was run because this work is a meta-analysis rather than a primary trial.
