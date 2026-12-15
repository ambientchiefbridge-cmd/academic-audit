# Audit Report: Peer-supported self-management for people discharged from a mental health crisis team: a randomised controlled trial

- Work ID: `clin-pmc6083437`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31470-3`
- PMCID: `PMC6083437`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the CORE rater-blinded randomised controlled trial of peer-supported self-management after discharge from mental health crisis resolution teams in England (DOI 10.1016/s0140-6736(18)31470-3), registered at ISRCTN (01027104). The canonical anchor is the PubMed Central JATS XML full text (`pmc_pmc6083437`), recorded with its SHA-256 hash in `source_snapshot.json`.

A total of 441 participants were randomly assigned (221 intervention, 220 control); 434 had 1-year primary readmission data (218 intervention, 216 control), 344 completed the 4-month interview, and 255 completed the 18-month interview. No figures or supplementary appendices were examined.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover Table 2 control-group 18-month self-rated recovery (`58 (70)` on the 22-item Questionnaire on the Process of Recovery [QPR]), Table 2 primary 1-year readmission counts (`64/218 [29%]` vs `83/216 [38%]`), the primary adjusted odds ratio (`OR 0.66 [0.43 to 0.99]; p=0.0438`), the time-to-readmission hazard ratio (`HR 0.71 [0.52 to 0.97]; p=0.0291`), and Table 1 baseline sex counts (`88/220` vs `87/218`). Verbatim quotes and XPath locators are stored in `proof.json`.

## Deterministic Forensic Verification

1. `chk-t2-qpr-18m-sprite` (`sprite_milp`): Table 2 prints control-group 18-month QPR total score as mean `58` with SD `70`. The Outcomes section cites Neil et al. (2009) for the 22-item QPR, scored `0` to `4` per item (total range `0` to `88`). Under the Bhatia-Davis variance inequality, for any distribution on `[0, 88]` with mean `58` and `n=127` (half of the 255 18-month interviewees), the maximum possible sample SD is `42.05`. Even at the lower bound `n=2`, the maximum SD on `[0, 88]` is `58.99`. Thus SD `70` is mathematically impossible (`BHATIA_DAVIS_VARIANCE_BOUND_VIOLATED`). Verdict: BOUNDED_DISTRIBUTION_INFEASIBLE.
2. `chk-t2-primary-readmission` (`contingency`): Primary outcome readmission counts `64/218` (`29.36%`) and `83/216` (`38.43%`) reproduce the printed `29%` and `38%`. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-or` (`table_ratio_and_subgroup`): Primary `OR 0.66` (`0.43 to 0.99`) yields geometric midpoint `0.652` and implied Wald p `0.0508` (printed adjusted random-effects model `p=0.0438`). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-time-to-readmission-hr` (`table_ratio_and_subgroup`): Time-to-readmission `HR 0.71` (`0.52 to 0.97`) yields geometric midpoint `0.710` and implied Wald p `0.031` (printed `0.0291`). Verdict: REPRODUCED_CLEAN.
5. `chk-t1-sex-by-arm` (`contingency`): Table 1 sex counts (`88/220 [40%]`, `132/220 [60%]`, `87/218 [40%]`, `131/218 [60%]`) reproduce cleanly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the trial, 4-month QPR scores had SD `16` in both arms (`57 [16]` vs `55 [16]`), and 18-month intervention QPR had SD `13` (`60 [13]`). Furthermore, the printed 18-month adjusted difference in means is `0.48 (95% CI -3.32 to 4.29; p=0.8032)`, whose confidence interval implies an SE of `1.94`. With `n≈127` per arm and intervention SD `13`, a control SD near `16` to `17` reproduces an SE near `1.82-1.94`, whereas an SD of `70` would inflate the SE above `6.3`. This pattern is consistent with a single-cell typographical error (such as `17` or `16` misprinted as `70`) rather than an error in the underlying regression model.

## Falsification Checks & Alternative Explanations

Could alternative QPR scoring rules explain SD `70`? If the 22 items were scored `1-5` (total range `22-110`), the Bhatia-Davis ceiling at mean `58` and `n=127` is `43.37`; if rescaled `0-100`, the ceiling at `n=127` is `49.55`. No standard scoring of the 22-item QPR permits SD `70`. Separately, an unadjusted 2x2 chi-squared test on `64/218` vs `83/216` yields `p=0.0460` (Yates `0.0582`, Fisher `0.0539`); this is not flagged against the printed `p=0.0438` because the Methods specify an adjusted random-effects logistic regression controlling for centre, diagnosis, and peer-support-worker clustering.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict rests solely on the infeasible control SD (`70`) for 18-month QPR in Table 2. All primary readmission outcomes, time-to-readmission hazard ratios, 4-month satisfaction scores, and Table 1 baseline counts remain unaffected.
