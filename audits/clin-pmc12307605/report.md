# Audit Report: Intermittent fasting and a no-sugar diet for Long COVID symptoms: a randomized crossover trial

- Work ID: `clin-pmc12307605`
- Track: `clinical-trials`
- DOI: `10.1038/s41598-025-07461-0`
- PMCID: `PMC12307605`
- Journal: Scientific Reports (2025)

## Target Work & Canonical Source Anchors

The audited text is the PMC JATS XML of the article (PMC12307605), cached for this audit. The trial registration is ClinicalTrials.gov NCT06214455, whose current record was cached. The design is a randomized crossover trial with a 2-week run-in, then 4 weeks of a time-restricted eating (TRE) regimen and 4 weeks of a more restrictive regimen with a once-weekly 23 to 60 hour water-only fast, in participants with Long COVID. Participants were assigned to sequence by REDCap identifier parity. Of 96 enrolled participants, 77 attempted treatment and 58 completed the protocol; the 58 form the analytic sample.

The statistics audited are descriptive counts and percentages (Table 1, the participant flow, the flare-up and adverse-event sections and Figure 7), and the paired summary statistics reported for the two primary outcomes. The supplementary tables and figures were not retrieved.

The precheck found no Crossref update notices for the DOI. Its reference-integrity check returned an error, so the retraction status of cited references was not checked. The change history lists only an affiliation correction dated 2025-10-22. The registry record for the trial was cached and shows a post-completion update 682 days after completion; archived registry versions were not retrieved.

## Audited Claims & Verbatim Quotes

The abstract states that the fasting regimen decreased LC-Score more than TRE (p = 0.008) and that the number of symptoms fell by 5.0 versus 1.4 (p = 0.002). Across the full trial, the LC-Score fell from 37.8 to 18.2 (51.8%) and the symptom count from 20.5 to 12.2 (40.6%).

The Figure 7 caption reads: “32 of 58 participants (58%) reported one or more fasting related flare-up.” The Conclusions state that “55% of participants reported one or more transient treatment-related flare-up.” The adverse-event section reads: “Altogether, 14 of 47 (29.7%) adverse events were probably or possibly related to Fasting.” The participant flow states that “58 participants (75%) successfully completed the 10-week study as designed and, thus, comprised the analytic sample.” The flare-up section states that “52 of 58 subjects (90%) reported at least one symptom flare-up.”

## Deterministic Forensic Verification

Four kernel checks were run. Every binding names the printed cell or sentence it came from, and the verify output lists the verdicts.

Check chk-1 (`contingency`, fasting-related flare-ups): 32 of 58 is 55.2%. The Figure 7 caption prints 58%. The gap of 2.8 percentage points is well beyond the half-unit tolerance for a whole-number percentage. The Conclusions print 55%, which matches 32 of 58.

Check chk-2 (`contingency`, adverse events related to fasting): 14 of 47 is 29.79%, which rounds to 29.8% at one decimal. The text prints 29.7%. The gap of 0.09 percentage points is larger than the half-unit tolerance at one decimal.

Check chk-3 (`contingency`, completion of the study): 58 of 77 is 75.3%, matching the printed 75%. Check chk-4 (`contingency`, participants with at least one flare-up): 52 of 58 is 89.7%, matching the printed 90%. Both reproduce.

Rows run: 4 kernel checks. Rows passed: 2 (chk-3, chk-4). Rows sealed as discrepancy: 2 (chk-1, chk-2). Checks sealed in total: 4.

Recomputed values that were not sealed. The decrease in LC-Score, 37.8 to 18.2, is 51.85%; across the printed one-decimal range it lies between 51.66% and 52.05%, which contains the printed 51.8%. The symptom-count decrease, 20.5 to 12.2, is 40.49%; across its range it lies between 40.10% and 40.88%, which contains the printed 40.6%. The Table 1(a) sex-split means reproduce the all-subjects values: for example (40.5 × 42 + 30.8 × 16) / 58 = 37.8 for initial LC-Score and (21.6 × 42 + 17.6 × 16) / 58 = 20.5 for initial symptom count. The Table 1(b) arm counts and percentages are consistent, and the supplement arm means of 4.0 and 5.0 average to the printed 4.5 for two arms of 29. The race and employment categories each sum to 58. The adverse-event split (8 probably related and 6 possibly related, totalling 14) and the flare-up attribution shares (18.6%, 47.0% and 34.4%) are internally consistent.

Not sealed, with reasons. The paired p values of 0.008 and 0.002 cannot be recomputed from the printed arm summaries, because the correlation between paired changes is not printed. The BMI sentence in the adverse-event section gives an initial mean of 25.9 kg/m² and a decrease of 4.6%. Table 1(a) prints 25.9 as the male mean and 25.5 for all subjects, and Table 1(b) also prints 25.5 for all subjects. The 4.6% matches 25.9 as the denominator; with 25.5 the decrease would be 4.7%. The sentence names no subgroup, so whether it refers to the whole cohort is a population-label question, and it is not sealed as an arithmetic error.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed 58% would be reproduced by 32 of 55 (58.2%). No sentence in the paper refers to 55 participants. The paper's own counts use 58: the analytic sample is 58, 52 of 58 had a flare-up, and 56 completed all four fasts and 2 completed three. The Conclusions print 55%, which is 32 of 58. The printed 58% therefore differs from the paper's own denominator, and the discrepancy is one value in a figure caption. The same section also prints 58% for a different quantity, the share of flare-ups during the fasting weeks that were attributed to fasting, so the caption may carry that figure.

For chk-2, the printed 29.7% is what truncation, rather than rounding, of the exact 29.79% would give. Truncation is therefore the one benign alternative that reproduces the printed figure. It is a rounding convention rather than a different count, and the two components (8 probably related and 6 possibly related) sum to the printed 14, so the numerator is not in question. The discrepancy is at the rounding scale and does not change any statement about safety in the paper.

The sealed gaps are 2.8 percentage points (chk-1) and 0.09 percentage points (chk-2). Neither discrepancy changes the direction or significance of the primary comparisons, which rest on paired summary statistics that the kernel checks did not use.

## Falsification Checks & Alternative Explanations

For chk-1, the alternatives tested were a different denominator (55 gives 58.2%, but no sentence describes 55 participants and the paper's own counts use 58) and a different numerator (the Conclusions' 55% implies 32, so the numerator is consistent with the text). No printed count or denominator reproduces 58%.

For chk-2, the alternatives tested were truncation (reproduces 29.7%, as described above) and a different denominator. The total of 47 adverse events matches the text. The 26 participants who reported any adverse event are a different quantity and do not give the printed figure (26 of 58 is 44.8%).

For chk-3 and chk-4, the printed percentages reproduce from the printed counts without alternatives. The denominator of 77 is the attempted-treatment sample that the paper states.

Statements the paper makes about its design, which are not kernel checks. Randomization used REDCap identifier parity, and the paper states it did not stratify. The trial was not blinded. The paper reports a two-way ANOVA with p = 0.268 for the sequence by treatment term and p = 0.303 for sequence or order. It reports correlations of 0.883 across the fasting weeks and 0.843 across the TRE weeks between changes in LC-Score and symptom count, and states that no correction of the p-value was made for the primary outcome analyses because of that concordance. Table 1 labels the age row as "median (SD)", but the text and the values are means; this labelling issue is recorded here and not sealed.

## Limitations & Scope of Verdict

The verdict covers the text, Table 1, the participant flow counts, the flare-up and adverse-event sections, the Figure 7 caption and the Conclusions as printed in the cached article. The supplementary tables and figures were not retrieved, so the symptom-level and subgroup results they hold were not checked. The paired standard deviations needed to recompute the two primary p values are not printed, so those p values are not tested. Individual-level scores and the de-identified analytic dataset were not available. The trial is small, the participants self-selected, and the trial was not blinded. These design features bear on how the symptom outcomes should be read, but this verdict is confined to the arithmetic consistency of the printed numbers. The two sealed discrepancies are recorded as FINDING_CONFIRMED, chk-1 at tier 2 and chk-2 at tier 3, with no headline impact. The unsealed items are recorded by hand and are not counted as verified checks.
