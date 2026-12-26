# Audit Report: The menin inhibitor revumenib in KMT2A-rearranged or NPM1-mutant leukaemia.

- Work ID: `clin-pmc10060155`
- Track: `clinical-trials`
- DOI: `10.1038/s41586-023-05812-3`
- PMCID: `PMC10060155`
- Journal: Nature

## Target Work & Canonical Source Anchors

The audited article reports a phase 1, open-label, dose-escalation study of the oral menin inhibitor revumenib in relapsed or refractory acute leukaemia, registered as NCT04065399. The two canonical sources are the JATS full-text XML for PMC10060155 and the ClinicalTrials.gov record for NCT04065399, both listed in the source snapshot with their SHA-256 digests. The study enrolled and treated 68 patients (37 in Arm A and 31 in Arm B). The efficacy population was 60 patients: 46 with KMT2Ar and 14 with mutated NPM1. Extended Data Tables 1, 2 and 3 have no table body in the cached full text and were not retrieved. Supplementary files were not downloaded.

## Audited Claims & Verbatim Quotes

Table 1 reports any-grade treatment-related and treatment-emergent adverse events for the overall population, n = 68, with counts and percentages. Table 2 reports response counts for the efficacy population (n = 60), the KMT2Ar group (n = 46) and the mutated NPM1 group (n = 14), with a footnote stating that responses and MRD-negative rates are shown as n (%). The Results text states: "There were 56 patients (82%) with relapsed or refractory AML, 11 (16%) with ALL and one with mixed-phenotype acute leukaemia (2%)." It also states: "Forty-six patients (68%) had KMT2Ar, 14 (21%) had mutated NPM1 and eight (12%) had neither KMT2Ar nor NPM1 mutations." The adverse-events paragraph states: "Other grade 3 TRAEs included diarrhoea (3%), hypercalcaemia (2%), tumour lysis syndrome (2%), anaemia (3%), asthenia (2%), fatigue (2%), neutropenia (2%), thrombocytopenia (2%), and hypokalaemia (2%). Grade 4 TRAEs included neutropenia (2%) and thrombocytopenia (2%), with one event each." The 2% values in these two passages are the claims that do not reproduce; see the findings below.

## Deterministic Forensic Verification

Printed values are taken from the cached full-text XML of the tables and text. Derived values (percentages, confidence intervals and rounding bounds) were computed from those printed counts. No value was read off a figure image.

Seventeen checks were sealed: seven contingency checks that reproduce and ten grim checks that do not. Table 1 contributed 23 rows (8 in the treatment-related block and 15 in the 20% or over block), each checked against n = 68 at one decimal. Every printed percentage in Table 1 reproduces at its printed precision. The closest case is 5 of 68, which is 7.353% and prints as 7.4%.

Table 2 was checked as a best-response partition by column. The printed counts sum to 60 in the efficacy population, 46 in the KMT2Ar group and 14 in the mutated NPM1 group. All printed percentages in the partition reproduce at zero decimals. The overall response row (32, 27 and 5), the CR and CRh rows, and the MRD-negative row (14 of 18, 11 of 15 and 3 of 3) also reproduce. The MRD-negative row is 14 of 18 (77.8%, printed 78%), 11 of 15 (73.3%, printed 73%) and 3 of 3 (100%).

The Results text percentages with counts were checked against n = 68. The KMT2Ar and mutated NPM1 counts reproduce as 67.6% (printed 68%) and 20.6% (printed 21%). The AML and ALL counts reproduce as 82.4% (printed 82%) and 16.2% (printed 16%). The count of eight patients with neither mutation is printed as a word and was checked by hand: 8 of 68 is 11.8%, printed 12%. The word-printed counts in the text were bound to digits elsewhere in the paper where possible. The count of 46 was bound to the Table 2 header, where the KMT2Ar group is printed as n = 46.

The mixed-phenotype group is printed as one patient, 2%, of 68 (check chk-8). The count is printed as the word one, so the percentage was tested with the grim check at n = 68 and a printed value of 0.02 at two decimals. No whole-number count gives this value: one of 68 is 1.47% and two of 68 is 2.94%. The check therefore reports an arithmetic impossibility. The printed count of one matches the printed denominator only at 1.5%, which rounds to 1%. This is recorded as a finding of tier 3, minor rounding, with no effect on the headline result.

Confidence intervals printed in the text were recomputed by hand with the exact binomial (Clopper-Pearson, 95%) method. The overall CR/CRh interval of 18 of 60 (18.8 to 43.2%) reproduces. The AML group interval of 27 of 49 (40.2 to 69.3%), the ALL interval of 4 of 10 (12.2 to 73.8%), the paediatric interval of 4 of 8 (15.7 to 84.3%) and the adult interval of 28 of 52 (39.5 to 67.8%) reproduce. No kernel mode tests single-rate intervals, so these are reported as hand computations.

The automated candidate screen returned four count-percentage candidates. Each was resolved by recomputation: the MRD-negative cells 14 of 18, 11 of 15 and 3 of 3 (printed 78%, 73% and 100%) are the sealed MRD check, and the text counts 14 of 68 (printed 21%) and 8 of 68 (printed 12%) reproduce at 20.6% and 11.8%.

The nine grade 3 and grade 4 treatment-related percentages printed as 2% (checks chk-9 to chk-17) fail in the same way. Seven are grade 3 (hypercalcaemia, tumour lysis syndrome, asthenia, fatigue, neutropenia, thrombocytopenia and hypokalaemia) and two are grade 4 (neutropenia and thrombocytopenia, "with one event each"). The paper states that all patients who received at least one dose were in the safety analysis, and 68 patients were treated. No whole-number count of 68 gives 2%. The two 3% values in the same list, diarrhoea and anaemia, fit two of 68 (2.94%). Each finding is tier 3, minor rounding, with no effect on the headline result.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the printed 2% corresponds to exact values from 1.5% to 2.5%, or 1.02 to 1.70 patients out of 68. No integer falls in that range. A count of one gives 2% only for denominators of about 40 to 66. A two-step rounding would also produce the printed value: 1 of 68 is 1.47%, which is 1.5% at one decimal, and 1.5% rounds to 2%. That single mechanism accounts for all ten rows without changing any count or denominator, but the paper does not describe its rounding, so it is recorded as a possible cause only.

The adverse-event list was also tested against a smaller denominator. The eleven listed values taken alone would fit any denominator from 58 to 66. The same paragraph, however, prints grade 3 QT prolongation in nine patients (13%) and grade 3 or 4 events in eleven patients (16%). Nine patients give 13% only for denominators from 67 to 72, and eleven give 16% only for denominators from 67 to 70. No denominator of 66 or below fits the grade 3 and 4 block as a whole, and 68 is the stated safety population.

## Falsification Checks & Alternative Explanations

The alternative explanation tested for the mixed-phenotype group is a different denominator. The stated denominator, 68, reproduces the other percentages in the same passage and in Table 1. A denominator of 60, the efficacy population, would reproduce the 2% value, but 56 patients (82%) and 11 patients (16%) in the same sentence do not fit 60. The three groups in that sentence sum to 68.

For the grade 3 and grade 4 percentages, the text prints no counts except the grade 4 statement of one event each. A smaller evaluable group was considered and does not fit the counts printed in the same paragraph, as shown above. Extended Data Table 2, which the paper cites for these events, has no table body in the cached text, so its counts were not compared.

Other values were checked and are not sealed. The grade 3 or 4 treatment-related count of 11 (16%) reproduces at 16.2%. The grade 3 QT prolongation count of nine (13%) reproduces at 13.2%. The relapsed post-transplant count of 31 (46%) reproduces at 45.6%. The Table 1 percentages in the text at zero decimals (56%, 50%, 40%, 31%, 53%, 78%) reproduce from Table 1. The dose-limiting toxicity rate of 10% is not sealed: the text lists six events at dose levels at or below the maximum tolerated dose, but the denominator for the 10% figure is not printed. Table 2 prints the value 50 for seven of 14 patients without a percent sign; the value reproduces as 50%.

The median time to first morphologic response in the mutated NPM1 group is printed as 0.99 with a minimum of 1.0. The two values are consistent once printed rounding is allowed: a minimum of 0.95 to 1.05 and a median of 0.985 to 0.995 can co-occur. This is not a kernel check and is not sealed.

## Limitations & Scope of Verdict

This verdict covers the printed arithmetic of Tables 1 and 2 and the numerical claims in the Results text that can be tested against those denominators. It does not assess the trial design, the safety assessment, the choice of response criteria or the interpretation of the findings. The Extended Data Tables (1, 2 and 3) were not present in the cached full text, so the grade 3 or higher table, the baseline table and the cytogenetic table were not checked. Supplementary files were not downloaded. The abstract was not compared line by line in this pass. The ClinicalTrials.gov record was checked only in its current version; no archived versions were retrieved, so no registry history comparison was made.

The overall verdict is FINDING_CONFIRMED because ten grim checks fail with a deterministic arithmetic impossibility. The verdict does not depend on any unsealed value. Headline impact is recorded as does_not_affect_headline because the discrepant values are small percentages of one patient or event each, and the overall efficacy and safety counts reproduce.
