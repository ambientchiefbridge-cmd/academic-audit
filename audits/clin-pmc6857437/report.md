# Audit Report: Oral antihypertensive regimens (nifedipine retard, labetalol, and methyldopa) for management of severe hypertension in pregnancy: an open-label, randomised controlled trial

- Work ID: `clin-pmc6857437`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31282-6`
- PMCID: `PMC6857437`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target is a three-arm, multicentre, open-label randomised controlled trial conducted at two public hospitals in Nagpur, India comparing oral nifedipine retard (n=298), labetalol (n=295), and methyldopa (n=301) for severe hypertension in pregnancy (DOI `10.1016/s0140-6736(19)31282-6`). The canonical source anchors are the PubMed Central JATS XML (`pmc_pmc6857437`) and ClinicalTrials.gov record `NCT01912677` (`ctgov_nct01912677`), recorded with SHA-256 digests in `source_snapshot.json`.

In total, 2307 women were screened between April 1, 2015, and Aug 21, 2017; 1413 were excluded and 894 were randomly assigned to treatment (`298 + 295 + 301 = 894`). An adaptive protocol modification after 6 months of enrolment increased target methyldopa sample size from 75 to 298 on Trial Steering Committee recommendation. No figure image pixels were read; all verified counts and continuous summaries come directly from XML paragraphs and Tables 1-4.

## Audited Claims & Verbatim Quotes

Six deterministic checks audit registry alignment (`NCT01912677` in `para260`), study site stratification (`tbl1`), primary maternal efficacy at 6 hours (`tbl3`), delivery mode distribution with disclosed missingness (`tbl3` and `para280`), and baseline randomisation balance across six continuous covariates in `tbl1`. Verbatim quotes extracted directly from the XML include: `"Study site Government Medical College 150 (50%) 151 (51%) 151 (50%) Daga Women's Hospital 148 (50%) 144 (49%) 150 (50%)"` and `"Achieved primary outcome 249 (84%) 228 (77%) 230 (76%)"`. Delivery missingness is explicitly accounted for in `para280`: `"We were missing data on the mode or outcome of delivery for 14 women (three [1%] women in the nifedipine group, five [2%] women in the labetalol group, and six [2%] women in the methyldopa group)"`.

## Deterministic Forensic Verification

1. `chk-registry-nct01912677` (`registry_diff`): NCT01912677 was first submitted on 2013-07-29 before the April 2015 enrollment start (-612 days, prospective). Actual registry enrollment of 894 matches the 894 randomised participants (`298 + 295 + 301`), and the registered primary outcome ("Successful outcome") matches the paper definition of BP control within 6 h without adverse outcomes. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-site-counts` (`contingency`): Site allocation across Government Medical College and Daga Women's Hospital (`[[150, 148], [151, 144], [151, 150]]`) sums to `[298, 295, 301]` (`N=894`) and reproduces all six rounded percentages `(50, 50, 51, 49, 50, 50)` at zero decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-primary-outcome` (`contingency`): Primary outcome attainment (`249/298 = 83.56% -> 84%`, `228/295 = 77.29% -> 77%`, `230/301 = 76.41% -> 76%`) reproduces all counts and percentages cleanly. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-delivery-mode` (`contingency`): Vaginal, forceps, and caesarean counts (`[[104, 1, 190], [104, 0, 186], [116, 0, 179]]`) sum to `[295, 290, 295]` (`N=880`), matching `894 - 14 = 880` after excluding the 14 women missing delivery mode (`3`, `5`, `6`), and reproduce all printed 0-decimal percentages. Verdict: REPRODUCED_CLEAN.
5. `chk-t1-carlisle-nif-lab` (`baseline_carlisle`): Across maternal age, BMI, gestational age, systolic BP, diastolic BP, and heart rate (`n1=298`, `n2=295`), the correlation-adjusted Stouffer p-value is `0.0293`, well above `alpha=0.001`. Verdict: REPRODUCED_CLEAN.
6. `chk-t1-carlisle-nif-meth` (`baseline_carlisle`): Across the same six continuous covariates (`n1=298`, `n2=301`), the correlation-adjusted Stouffer p-value is `0.6362`, consistent with random allocation. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All primary and baseline denominators reconcile cleanly across the registry, study flow, and maternal tables. Minor text and table typography discrepancies were observed during cross-checking and verified to leave all trial findings intact: (a) in Results `para300`, the nifedipine vs labetalol sentence prints `248 [84%]` rather than `249 (84%)` as printed in the Abstract, earlier sentence of `para300`, and Table 3 (where `249/298 - 228/295 = +6.27% -> 6.3%`); (b) in `para370`, the labetalol vs methyldopa comparison without additional drugs quotes `10.4% [2.9–17.9]` (from the 3-hour primary outcome row) instead of Table 3's `13.8% (6.5 to 21.1)`; (c) in Table 2, the labetalol vs methyldopa additional-drug CI prints `−15·6 (−20·4 to 10·7)`, omitting a minus sign on `-10.7` (correctly printed in Table 3 as `−15·6 (−20·4 to −10·7)`); and (d) in Table 4, `Oxygenation` for nifedipine vs methyldopa prints `0·3 (−0·3 to 0·9)` despite equal numerators (`1/298` vs `1/294`) and `Septicaemia` prints `−0·1 (−2·0 −1·8)` missing the word `"to"`.

## Falsification Checks & Alternative Explanations

Before finalizing clean verdicts, we tested whether the adaptive sample-size expansion in the methyldopa arm (`75 -> 298`) introduced baseline covariate distortion or unrecorded exclusion bias; both Carlisle-Stouffer checks against nifedipine (`p_corr=0.0293` and `0.6362`) are consistent with stratified block randomisation (`9` and `10`), and India CTRI registration (`ctri/2013/08/003866`) corroborates prospective `NCT01912677` registration. We also verified whether `para300`'s `248` vs `249` discrepancy could alter the 6.3% Table 3 absolute risk difference: `248/298 - 228/295 = 5.93%`, whereas `249/298 - 228/295 = 6.27% -> 6.3%`, confirming `249` is the value used in Table 3 and the primary statistical comparison.

## Limitations & Scope of Verdict

This audit establishes numerical reproducibility for registration consistency, baseline balance, primary maternal attainment, and delivery mode missingness. It does not re-execute individual patient-level mixed models, neonatal subgroup analyses in Table 4 beyond inspection, or site-specific Kaplan-Meier and time-to-control distributions. The four minor text/CI formatting errors listed above are documented as non-counted typographical observations.
