# Audit Report: Treatment options to support the elimination of hepatitis C: an open-label, factorial, randomised controlled non-inferiority trial

- Work ID: `clin-pmc7619345`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(25)00097-2`
- PMCID: `PMC7619345`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is an open-label, multicentre, factorial, randomised controlled non-inferiority trial of direct-acting antiviral combinations (sofosbuvir–velpatasvir vs sofosbuvir–daclatasvir) and four treatment strategies in Viet Nam, published in The Lancet (DOI 10.1016/s0140-6736(25)00097-2). The canonical source anchor is the PMC JATS XML full text (`pmc_pmc7619345`), whose SHA-256 hash is recorded in `source_snapshot.json`.

All numerical figures are taken from the JATS full text unless labelled as derived. Between June 19, 2020, and May 10, 2023, 646 participants were randomly assigned; 22 allocated to adjunctive ribavirin before that arm was stopped were excluded, leaving 624 participants (313 sofosbuvir–velpatasvir, 311 sofosbuvir–daclatasvir; 154 standard of care, 156 induction and maintenance, 156 4-week antiviral plus interferon, 158 response-guided therapy). Bayesian credible intervals (90% CrI and 95% CrI) and one-sided Bayesian posterior probabilities (P) are disclosed in Methods and Table footnotes and were not treated as frequentist intervals or NHST discrepancies. No figure image was inspected, and precheck reference lookup returned HTTP 429.

## Audited Claims & Verbatim Quotes

Five deterministic contingency checks were run across Tables 1, 2, and 3. In Table 2 (`Efficacy outcomes`), the primary sustained virological response (SVR12) row reads "SVR 12 weeks after end of first-line treatment 292/307 (95·1%) 294/302 (97·4%) 148/150 (98·7%) 151/152 (98.7%) 143/152 (94·1%) 144/155 (92·9%)", while the secondary SVR12 row in the same table reads "151/152 (99·3%)". In Table 3 (`Safety outcomes`), under column `Sofosbuvir-velpatasvir (n=313)`, two rows read "Changed study drugs due to adverse event 4 (0·6%); 5 events" and "Grade 3 or 4 adverse events 5 (0·8%); 5 events". Table 1 baseline sex counts read "Female 80 (26%) 74 (24%) 40 (26%) 36 (23%) 38 (24%) 40 (25%) Male 233 (74%) 237 (76%) 114 (74%) 120 (77%)".

## Deterministic Forensic Verification

Five forensic kernel checks were executed against `pmc_pmc7619345`.

1. `chk-t2-indmaint-svr12-pct` (`contingency`). In Table 2, the induction and maintenance arm reports SVR12 after first-line treatment as 151/152 (98.7%). Derived arithmetic yields 151 / 152 = 99.342%, which rounds to 99.3% rather than 98.7% (a 0.642 percentage-point gap). In the same column, the genotype subgroups sum to 79/80 + 72/72 = 151/152, and the secondary SVR12 outcome row prints 151/152 (99.3%). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t3-sofvel-changed-drug-pct` (`contingency`). In Table 3 under Sofosbuvir–velpatasvir (n=313), 4 participants changed study drugs due to an adverse event, printed as 4 (0.6%). Against the column arm denominator n=313, 4 / 313 = 1.278% (rounds to 1.3%). By contrast, 4 / 624 = 0.641% (0.6%) uses the total trial N=624, whereas Serious adverse events (11 [3.5%]) and Adverse reactions (59 [18.8%]) in the same column use n=313. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t3-sofvel-grade34-pct` (`contingency`). In Table 3 under Sofosbuvir–velpatasvir (n=313), 5 participants experienced grade 3 or 4 adverse events, printed as 5 (0.8%). Against n=313, 5 / 313 = 1.597% (rounds to 1.6%), whereas 5 / 624 = 0.801% (0.8%) again uses the total trial denominator N=624 instead of n=313. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk-t2-primary-drug-pct` (`contingency`). In Table 2, the primary treatment-combination SVR12 counts are 292/307 (95.1%; derived 95.114%) for sofosbuvir–velpatasvir and 294/302 (97.4%; derived 97.351%) for sofosbuvir–daclatasvir. Both percentages reproduce cleanly at 1 decimal place. Verdict: REPRODUCED_CLEAN.
5. `chk-t1-sex-by-arm` (`contingency`). Table 1 baseline sex counts across treatment combinations (80/313 female, 233/313 male; 74/311 female, 237/311 male) sum to 313 and 311, and all four printed percentages (26%, 74%, 24%, 76%) reproduce cleanly at 0 decimals. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 2, producing 98.7% from denominator 152 requires 150 responders (150/152 = 98.684%), whereas 151 responders requires denominator 153 (151/153 = 98.693%); neither 150 nor 153 matches the printed 151/152 or the subgroup sum 79/80 + 72/72. The adjacent standard-of-care column prints 148/150 (98.7%), and the `98.7%` cell in induction and maintenance uses an ASCII period rather than The Lancet middle dot. In Table 3, all percentage discrepancies in the sofosbuvir–velpatasvir column disappear if N=624 replaces n=313 in those two rows (4/624 = 0.64%, 5/624 = 0.80%), confirming an inconsistent within-column denominator shift.

## Falsification Checks & Alternative Explanations

Table 2 and Table 3 footnotes were checked for alternative denominators or missing-data exclusions. Table 2 footnotes state no exclusion for the induction and maintenance first-line SVR12 cell beyond 152 assessable participants. Table 3 safety analysis includes all 624 randomised participants (313 sofosbuvir–velpatasvir, 311 sofosbuvir–daclatasvir), and the first two rows of the sofosbuvir–velpatasvir column (11/313 = 3.5%, 59/313 = 18.8%) confirm n=313 is the intended column denominator. Additionally, in Results prose, the 4-week RGT subgroup SVR12 is printed as 31 (80%) of 39 (derived 79.49%), and Table 2 prints a middle dot instead of a minus sign (`·4·5%`) for the 4-week plus interferon risk difference; neither is counted as a separate finding.

## Limitations & Scope of Verdict

This FINDING_CONFIRMED verdict is restricted to the three printed percentage/denominator discrepancies in Tables 2 and 3. All underlying event counts (151/152, 292/307, 294/302, 4, and 5), the Bayesian non-inferiority credible intervals, and the trial's primary clinical conclusions regarding non-inferiority of sofosbuvir–daclatasvir and high cure rates under induction–maintenance remain unaffected. The audit does not inspect the ISRCTN61522291 registry record or the supplementary appendix.
