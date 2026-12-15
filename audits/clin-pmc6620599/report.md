# Audit Report: Gentamicin compared with ceftriaxone for the treatment of gonorrhoea (G-ToG): a randomised non-inferiority trial

- Work ID: `clin-pmc6620599`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32817-4`
- PMCID: `PMC6620599`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the G-ToG multicentre randomised non-inferiority trial published in The Lancet (DOI 10.1016/s0140-6736(18)32817-4), audited under the clinical-trials track. The canonical source anchor is the JATS full-text XML (`pmc_pmc6620599`, PMCID PMC6620599), with SHA-256 hash recorded in `source_snapshot.json`.

All numerical figures in this report are printed values from the JATS file unless explicitly labelled as derived. The trial enrolled 720 participants across 14 clinics in England (362 assigned to ceftriaxone, 358 to gentamicin) and assessed microbiological clearance at 2 weeks via nucleic acid amplification test (NAAT). The trial was prospectively registered on ISRCTN (ISRCTN51783227), so no ClinicalTrials.gov NCT record applies. The JATS file contains four tables and three figures; no values were read from figures.

## Audited Claims & Verbatim Quotes

Three tabular claims were audited with verbatim quotes anchored in `pmc_pmc6620599`: (1) Table 1 baseline Gram-stain positivity ("Positive diagnosis of gonorrhoea by Gram stain at baseline visit 139/224 (38%) 166/239 (46%)"), (2) Table 2 primary clearance at all sites ("Participants cleared at all sites 299/306 (98%, 95-99) 267/292 (91%, 88-94) -6·4% (-10·4 to -2·4%)"), and (3) Table 1 gender counts ("Gender Female 69 (19%) 65 (18%) Male 293 (81%) 292 (82%) Other 0 1 (<1%)").

## Deterministic Forensic Verification

1. `chk-t1-gram-stain-pct-mismatch` (contingency): Using the printed fractions 139/224 and 166/239, the exact percentages are 62.05% and 69.46% (derived), whereas Table 1 prints 38% and 46%. This produces a 24.05 percentage point mismatch for ceftriaxone and a 23.46 percentage point mismatch for gentamicin. Kernel verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t2-primary-clearance` (contingency): For the primary endpoint, 299/306 = 97.71% (rounds to 98%) and 267/292 = 91.44% (rounds to 91%), matching the printed integers and row totals (total 598 analysed). Verdict: REPRODUCED_CLEAN.
3. `chk-t1-gender` (contingency): Gender counts (`69 + 293 + 0 = 362` and `65 + 292 + 1 = 358`, total 720) reproduce all printed percentages (19%, 81%, 18%, 82%). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Table 1 Gram-stain percentage mismatch has a straightforward arithmetic explanation. Dividing the Gram-stain positive numerators by the total enrolled arm denominators yields 139/362 = 38.40% (rounds to 38%) and 166/358 = 46.37% (rounds to 46%). Thus, the row displays the tested subgroup denominators (`224` and `239`) inside the `n/N` fraction while displaying percentages calculated against the full arm denominators (`362` and `358`). By contrast, on the immediately following NAAT row (`308/358 [86%]` and `309/353 [88%]`), the printed percentages use the tested denominators (`358` and `353`; exact 86.03% and 87.54%) rather than total arm N.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes for any note indicating that Gram-stain percentages used total enrolled N as denominator. The footnote states only `"Data are n (%) unless otherwise specified"` and explains missing data for the NAAT row (`†`), with no footnote attached to the Gram-stain row. An alternative explanation that 224 and 239 were typographical errors for 362 and 358 is ruled out by the text and study design: Gram-stain microscopy was not performed on all enrolled participants (for example, pharyngeal sites and some asymptomatic visits used NAAT only). Two additional secondary observations are recorded without counting as findings: on the preceding Table 1 row (`Positive diagnosis of gonorrhoea at baseline visit`), `317 (87%)` corresponds to `317/362 = 87.57%` (consistent with truncation rather than rounding to 88%); and in Table 3 (`Intermenstrual bleeding (women only)`), the printed effect `-9.4% (-9.4 to 31.6)` sets the lower 95% CI bound equal to the point estimate.

## Limitations & Scope of Verdict

The confirmed finding (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) is confined to the baseline Table 1 Gram-stain percentage calculation and does not alter the primary non-inferiority analysis in Table 2 or the site-specific clearance outcomes, all of which reproduce cleanly. This audit did not examine individual participant records or the separate published Department of Error notices linked to licensing metadata.
