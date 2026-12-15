# Audit Report: Ursodeoxycholic acid versus placebo in women with intrahepatic cholestasis of pregnancy (PITCHES): a randomised controlled trial

- Work ID: `clin-pmc6739598`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31270-x`
- PMCID: `PMC6739598`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the PITCHES double-blind, placebo-controlled randomised trial published in The Lancet (DOI 10.1016/s0140-6736(19)31270-x), audited under the clinical-trials track. The canonical source anchor is the JATS full-text XML (`pmc_pmc6739598`, PMCID PMC6739598), whose SHA-256 hash is recorded in `source_snapshot.json`.

All numerical figures reported here come from the JATS XML unless labelled as derived. Between Dec 23, 2015, and Aug 7, 2018, 605 women across 33 maternity units in England and Wales were allocated to ursodeoxycholic acid (n=305) or placebo (n=300); one woman withdrew consent for data use, leaving 304 women (322 infants) and 300 women (318 infants) in the intention-to-treat analysis. The trial was prospectively registered on ISRCTN (ISRCTN91918806), so no ClinicalTrials.gov NCT record applies. The JATS file contains four tables and three figures; no values were extracted from figures.

## Audited Claims & Verbatim Quotes

Four claims were verified against `pmc_pmc6739598`: (1) Table 1 baseline gestational age strata ("<34 weeks 133 (44%) 131 (44%) 34 to <37 weeks 141 (46%) 141 (47%) ≥37 weeks 30 (10%) 28 (9%)"), (2) Table 2 primary perinatal composite counts ("Perinatal death, preterm delivery, * or neonatal unit admission 74 (23%) 85 (27%)"), (3) Table 2 primary adjusted risk ratio ("RR 0·85 (0·62 to 1·15) 0·28"), and (4) Table 2 secondary risk ratio for meconium-stained amniotic fluid ("RR 0·65 (0·43 to 0·98) 0·040").

## Deterministic Forensic Verification

1. `chk-t1-gestational-age` (contingency): The three gestational age categories sum to 304 and 300 (total 604 women) and reproduce all six printed percentages (44%, 46%, 10%, 44%, 47%, 9%). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-primary-composite` (contingency): Primary composite event counts (74/322 and 85/318, total 640 infants) reproduce 22.98% (23%) and 26.73% (27%). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-rr-primary` (table_ratio_and_subgroup): Under log-scale symmetry, the geometric midpoint of 0.62 and 1.15 is 0.844, overlapping the rounding interval around 0.85, with implied Wald p=0.303 matching printed p=0.28. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-rr-meconium` (table_ratio_and_subgroup): The geometric midpoint of 0.43 and 0.98 is 0.649 (matching 0.65), and the implied Wald p is 0.0404, matching printed p=0.040. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All ten relative-risk and geometric-mean-ratio rows across Tables 2 and 3 pass log-scale symmetry and p-value consistency checks. Because PITCHES enrolled singleton and twin pregnancies (`37` twin sets), Table 1 counts women (`n=304` and `n=300`), whereas Table 2 perinatal counts infants (`n=322` and `n=318`) using nested random-effects models for twin clustering.

## Falsification Checks & Alternative Explanations

Two minor editorial discrepancies were observed in secondary text/tables and are recorded without counting as findings: (a) in Table 4 (`Participant decision` discontinuation sub-reasons), `5/13` (`38.46%` derived) for `"Did not want medication or did not collect medication"` is printed as `39%` (0.46 percentage points above 38%), making the subgroup percentages sum to 101%; (b) in the Results prose, `"median difference 50 ml [95% CI −95 to −5]"` omits the leading minus sign on `50` that is correctly printed in Table 3 (`−50 (−95 to −5)`). Neither affects primary or secondary effect inference.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies to the four verified checks on Tables 1 and 2 and supplemental screening of Tables 2-3 ratios. It does not audit the unpublished supplementary appendix, repeated-measures longitudinal bile-acid models, or raw clinical trial records.
