# Audit Report: First known person-to-person transmission of severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2) in the USA

- Work ID: `nutr-pmc7158585`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30607-3`
- PMCID: `PMC7158585`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the public-health investigation of the first known person-to-person transmission of SARS-CoV-2 in the USA, conducted in Illinois in January–February 2020 (The Lancet, 2020, DOI `10.1016/s0140-6736(20)30607-3`, PMCID `PMC7158585`). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc7158585`), verified by SHA-256 hash in `source_snapshot.json`.

All audited values are drawn directly from Table 2 and the Results section of the JATS XML. No figure images or supplementary appendix PDFs were read. Across the contact investigation, 372 contacts were identified, of whom 347 (93%) completed active symptom monitoring (with 25 lacking sufficient contact information) and 222 (94%) of 236 contacts exposed on or after the date of first positive specimen collection were actively monitored.

## Audited Claims & Verbatim Quotes

Three deterministic checks were anchored to exact verbatim quotes from Table 2:

1. Total monitored contacts since first reported symptom onset: `"Total 152 140 12 1/12 ... Total 195 163 32 0/32 ... Total contacts 347 303 44 1"`.
2. Monitored contacts with exposure on or after date of first positive specimen collection: `"Total 152 140 12 1/12 67 62 5 1/5 ... Total 195 163 32 0/32 155 133 22 0/22 Total contacts 347 303 44 1 222 195 27 1"`.
3. Risk-stratified community and health-care personnel contact counts: `"High risk 1 ... Medium high 7 ... Medium 28 ... Low 116"` for community contacts and `"High risk 32 ... Medium high 39 ... Medium 12 ... Low 112"` for health-care personnel contacts.

## Deterministic Forensic Verification

1. `chk-t2-contacts-since-onset` (`contingency`): Community contacts (140 non-PUI, 12 PUI, total 152) and health-care personnel contacts (163 non-PUI, 32 PUI, total 195) sum exactly to 303 non-PUI, 44 PUI, and 347 total monitored contacts. All four rounded percentages stated in the Results text (44%, 56%, 87%, and 13%) match exact ratios (`152/347 = 43.8%`, `195/347 = 56.2%`, `303/347 = 87.3%`, `44/347 = 12.7%`). Verdict: clean.
2. `chk-t2-contacts-after-specimen` (`contingency`): Subgroup counts on or after the first positive specimen (62 non-PUI and 5 PUI among 67 community contacts; 133 non-PUI and 22 PUI among 155 health-care personnel contacts) sum exactly to 195 non-PUI, 27 PUI, and 222 monitored contacts, matching the printed 88% and 12% figures. Verdict: clean.
3. `chk-t2-risk-tier-conservation` (`supplement_conservation`): All eight risk-tier cells (`1 + 7 + 28 + 116 + 32 + 39 + 12 + 112`) sum to 347 with zero unexplained remainder. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All secondary prose percentages in the Results section were also cross-checked against Table 2 counts: low-risk contacts (`116 + 112 = 228`, `228/347 = 65.7% -> 66%`), medium-risk or greater contacts (`347 − 228 = 119`, `119/347 = 34.3% -> 34%`), low-risk PUIs (`5 + 13 = 18`, `18/44 = 40.9% -> 41%`), medium-or-greater PUIs (`44 − 18 = 26`, `26/44 = 59.1% -> 59%`), and actively monitored fractions (`347/372 = 93.3% -> 93%`, `222/236 = 94.1% -> 94%`). Every single count and rounded percentage agrees cleanly.

## Falsification Checks & Alternative Explanations

The 25 unmonitored contacts (`372 − 347`) and 14 unmonitored post-specimen contacts (`236 − 222`) are explicitly accounted for in the Results text as individuals with insufficient contact information to complete active monitoring, and Table 2 footnote `‡` explicitly documents that the index case (Patient 1) is excluded from the contact-transmission total of 1.

## Limitations & Scope of Verdict

This clean verdict applies strictly to the deterministic contingency, percentage, and risk-tier conservation checks on Table 2 and the Results text. Clinical laboratory values, RT-PCR cycle thresholds, and hospital surveillance records outside the published JATS XML were not independently audited.
