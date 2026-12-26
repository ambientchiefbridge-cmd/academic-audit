# Audit Report: Dorsal root ganglion stimulation versus spinal cord stimulation for CRPS and causalgia (ACCURATE randomized trial)

- Work ID: `clin-pmc5359787`
- Track: `clinical-trials`
- DOI: `10.1097/j.pain.0000000000000814`
- PMCID: `PMC5359787`
- Registry: `NCT01923285`
- Journal: Pain (2017)

## Target Work & Canonical Source Anchors

The audited article reports ACCURATE, a multicenter randomized comparative trial of dorsal root ganglion (DRG) stimulation against spinal cord stimulation (SCS) in 152 subjects with complex regional pain syndrome (CRPS) or causalgia of the lower extremities. The canonical source is the full-text JATS XML from PubMed Central, anchored as `pmc_pmc5359787`. The article's ten tables are embedded as image files only. Their image files were not downloaded, so no value that appears only inside a table was checked. The audit reads the Abstract, Methods, Results and Discussion text. The registry record for NCT01923285 was not compared.

## Audited Claims & Verbatim Quotes

The Results state that 56 of 69 DRG subjects (81.2%) and 39 of 70 SCS subjects (55.7%) met the composite success criterion at 3 months, and that 49 of 66 DRG subjects (74.2%) and 35 of 66 SCS subjects (53.0%) did so at 12 months. The Abstract repeats the 3-month SCS figure as 55.7%. The Discussion gives the 3-month SCS figure as 56.7%. The Results give 44 of 76 (57.9%) and 43 of 76 (56.6%) for CRPS, and 32 of 76 (42.1%) and 33 of 76 (43.4%) for causalgia. The baseline CRPS symptom categories are 82 of 87 (94.3%), 57 of 87 (65.5%) and 58 of 87 (66.7%), with 79 of 87 subjects in three categories and 8 in two. The enrollment sentence gives 320 consented, 168 screen failures and 152 randomized, 76 per arm, with 73 per arm in the MITT population.

Adverse-event counts were checked against the 76-per-arm denominator: SAEs 8 (10.5%) and 11 (14.5%); procedure-related patients 35 (46.1%) and 20 (26.3%); incision-site pain 6 (7.9%) and 5 (6.6%); device-related patients 28 (36.8%) and 20 (26.3%); IPG pocket pain 10 (13.2%); lead migration 8 (10.5%); stimulation-related patients 8 (10.5%) and 10 (13.2%); overstimulation 3 (3.9%) and 5 (6.6%). Ten of 61 DRG subjects (16.4%) had three or four leads. Each between-arm P value printed in the text was also tested. Each quotation was taken from the PubMed Central text with the source tool and bound to its printed token in `proof.json`.

## Deterministic Forensic Verification

Twenty-three checks were sealed. Twenty-one reproduce: 3-month and 12-month success (chk-1, chk-2), the diagnosis-by-arm and symptom blocks (chk-3, chk-4), all eight adverse-event proportion blocks (chk-5 to chk-11), the lead count (chk-12), the enrollment sums (chk-17 to chk-20), the SAE, procedure-related, device-related and stimulation-related P values (chk-13 to chk-16), and the 3-month SCS figure in the Abstract against the Results (chk-22).

Two checks fail. The first is a text-to-text mismatch (chk-21): the Results and Abstract print 55.7% (39/70) for the SCS 3-month rate, and the Discussion prints 56.7%. The gap is 1.0 percentage point, while the printed values carry one decimal place. The second is a P-value mismatch (chk-23): the Results print the 12-month superiority P as below 0.0004 for 49/66 against 35/66. Recomputation gives a Pearson chi-square two-sided p of 0.0113 and a one-sided Blackwelder z-test p of 0.0047. Neither reproduces the printed bound. Other choices do not either: the one-sided pooled z-test gives 0.0057, and Fisher's exact test gives 0.0091 one-sided and 0.018 two-sided. The Figure 3 caption supports the recomputation: it prints superiority levels of P < 0.001, 0.04, 0.02 and 0.005 across the visits, and the last value fits 0.0047. The 3-month superiority bound does reproduce under the one-sided Blackwelder test (p = 0.00039), so the 12-month result is the only one of the reported superiority bounds that does not.

## Counterfactual Mechanism & Sensitivity Analysis

![Trial reporting flow and checked quantities](diagrams/mechanism.svg)

The DRG 3-month rate of 81.2% and the SCS rate of 55.7% are each exact counts divided by 69 and 70. A rate that rounds to 56.7% with denominator 70 would need between 39.66 and 39.73 successes, which is not a whole number, so the Discussion's value cannot be produced from the printed denominator. The nearest whole counts give 40 of 70 (57.1%) or 39 of 69 (56.5%). The 12-month superiority bound is more sensitive to test choice. Under the printed Blackwelder noninferiority margin of 10 points, the 12-month noninferiority P below 0.0001 reproduces (one-sided p = 0.00007). A one-sided p of 0.0004 would need a Blackwelder z near 3.35, while the printed counts give about 2.60.

The four between-arm P values for adverse events reproduce only under Fisher's exact test, which the Methods permit for categorical outcomes. Under uncorrected Pearson chi-square, the SAE comparison gives p = 0.46 rather than 0.62, and the procedure-related comparison gives p = 0.011 rather than 0.018. The Methods say the test used is reported with each result, but the text does not name the test for these comparisons, so this is recorded as a test-choice question rather than a sealed discrepancy.

## Falsification Checks & Alternative Explanations

Each failing check was rerun under the alternative test choices above and under the Blackwelder test the Methods name for the primary end point. The 3-month SCS discrepancy persists under every test, because it is a difference between two printed values in different sections, not a computed statistic. The 12-month superiority discrepancy persists under the Pearson and Blackwelder tests, one-sided and two-sided. No footnote, erratum or methods sentence in the text explains a different denominator for either figure. The denominators used here are the printed ones: 69 and 70 at 3 months and 66 at 12 months.

The Abstract defines the composite success criterion as a 50 percent or greater decrease in visual analog scale score with no stimulation-related neurological deficit. The counts in chk-1 and chk-2 are used exactly as printed; the audit does not reconstruct success from pain scores.

## Limitations & Scope of Verdict

The verdict covers the text and the Abstract only. The ten table images and five figure images were not downloaded, so the audit makes no claim about values that appear only in tables, such as the baseline characteristics in Table 1, the programming parameters in Table 2, or the Short-Form 36, Brief Pain Inventory, Profile of Mood States and visual analog scale results. Those sections were read as text, and the numbers in them were not recomputed. The registry record was not compared. The adverse-event P values reproduce under Fisher's exact test, and the audit does not determine which test the authors applied. The sealed findings concern a single 1.0-point text mismatch and one superiority P value. Neither changes the noninferiority conclusion, which holds at both time points.
