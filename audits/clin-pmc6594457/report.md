# Audit Report: Randomized phase III KEYNOTE-045 trial of pembrolizumab versus chemotherapy in recurrent advanced urothelial cancer

- Work ID: `clin-pmc6594457`
- PMCID: `PMC6594457`
- Journal: Annals of Oncology (per the article text)

## Target Work & Canonical Source Anchors

The target is the KEYNOTE-045 phase III trial report with more than two years of follow-up. Patients with platinum-refractory urothelial cancer were randomized 1:1 to pembrolizumab (n = 270 in the intention-to-treat population) or investigator's choice of paclitaxel, docetaxel or vinflunine (n = 272). The only canonical source is the PMC JATS full text recorded in `source_snapshot.json`. The numeric content used here is Table 1 (best overall response by blinded central review, with counts, percentages and binomial exact 95% confidence intervals for each arm), Table 2 (treatment-related adverse events, all-patients-as-treated population), and the Results text. Table 1 is the only table with a complete partition of each arm into mutually exclusive categories, so it is the only table on which the count-sum check was run.

## Audited Claims & Verbatim Quotes

The Results state that the randomized population was 542 patients, with 270 on pembrolizumab and 272 on chemotherapy. The objective response rate was 21.1% with pembrolizumab and 11.0% with chemotherapy. The Results also state that treatment-related adverse events of any grade occurred in 62.0% and 90.6% of patients, and that grade 3 to 5 events occurred in 16.5% and 50.2%. The audited claims are the Table 1 response categories, the Table 1 percentages and confidence intervals, and these Results percentages. The verbatim locators are stored in `proof.json`. The population sentence is used as the methods quote for each check.

## Deterministic Forensic Verification

Two checks were run with the supplement_conservation kernel in denominator_conservation mode. Each asks whether the mutually exclusive response categories of one arm sum to the arm's randomized size.

Pembrolizumab arm (printed): objective response (CR+PR) 57, stable disease 47, progressive disease 131, no assessment 31, nonevaluable 4. The sum is 270, which equals the printed arm size of 270. Gap 0. This check reproduces.

Chemotherapy arm (printed): objective response 30, stable disease 92, progressive disease 90, no assessment 52, nonevaluable 8. The sum is 272, which equals the printed arm size of 272. Gap 0. This check reproduces.

Two further substantive reconciliations reproduce. The printed disease control rate of 104 (pembrolizumab) and 122 (chemotherapy) equals CR+PR+SD (57+47 and 30+92). The printed CR and PR counts sum to the printed objective response counts (25+32 = 57 and 8+22 = 30). These are arithmetic identities of printed cells, so they are described here and not sealed as separate checks.

Percentages were recomputed as the printed count divided by the arm size and rounded half-up to one decimal. All 16 printed percentages in Table 1 reproduce. Clopper-Pearson exact 95% intervals were recomputed from the beta distribution for each count and arm. All 16 printed interval bounds reproduce to one decimal. These values are derived from printed counts, so they are not printed quantities in the paper's own calculations.

Results-text percentages were also recomputed from printed counts. The following reproduce to the printed one decimal: 62.0% and 90.6% (165/266 and 231/255); 16.5% and 50.2% (44/266 and 128/255); 12.0% and 22.4% (32/266 and 57/255 serious treatment-related events); 6.8% and 12.5% (18/266 and 32/255 discontinuations for treatment-related adverse events); 9.8% and 90.2% (26/266 and 240/266 patients completing two years); 19.5% and 6.7% (52/266 and 17/255 immune-mediated events); 6.0% (16/266 serious treatment-related immune-mediated events) and 2.6% (7/266 patients who discontinued treatment for them).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two arms and their category partitions. Under the kernel tolerance, a partition gap flags only when the derived and printed values differ by more than one count, since each printed integer carries half a count of rounding. Both arm gaps are zero, so no sensitivity threshold is crossed. A confidence-interval or percentage would need to move by more than the one-decimal rounding interval to affect any reported value, and none does.

Two Results-text percentages were compared with the printed response-duration counts in the same sentence. Those percentages are discussed in the Falsification section. The denominators that would reproduce them under standard rounding are derived, not printed: 46 of about 55 responders for the pembrolizumab 84% figure, and 8 of 17 for the chemotherapy 47% figure. The printed responder totals are 57 and 30.

## Falsification Checks & Alternative Explanations

The text sentence "84% (n = 46) versus 47% (n = 8)" for responses lasting six months or longer cannot be reproduced from the printed responder totals. Crude proportions are 46/57 = 80.7% and 8/30 = 26.7%, which differ from the printed values by 3.3 and 20.3 points. Figure 1C is captioned as Kaplan-Meier estimates of time to response and response duration. A censoring-adjusted estimate would produce percentages that differ from crude proportions, which is one plausible explanation. The text does not state the denominator, so the figure was not counted as a finding.

The sentence "68% (n = 35) versus 35% (n = 5)" for responses lasting twelve months or longer has a similar problem. Crude proportions are 35/57 = 61.4% and 5/30 = 16.7%. Under standard half-up rounding, no integer denominator reproduces 68% from 35, since the required denominator would lie between 51.1 and 51.9. A truncation convention would give 68 from 35/51 (68.6%) and 35 from 5/14 (35.7%). A printed-truncation pattern is not treated as a finding, and the paper does not state its rounding convention, so this is recorded as unresolved.

One Table 2 cell was also noted. The pruritus row shows 8 (3.1%) for grade 3 to 5 events in the pembrolizumab arm. Eight of 266 is 3.008%, which rounds to 3.0%. The gap is 0.09 points, which is below the 0.2-point threshold for a non-finding. Table 2 was otherwise only partly checked, because the flattened table text does not assign every value in some rows unambiguously to an arm, so those rows were left unchecked.

Alternative explanations for the Table 1 results were considered. The partition check could only fail if a category were omitted or double-counted in the printed table, and the arm sums match exactly, so neither explanation is supported. The methods quote states the randomized arm sizes, which are the denominators used by the Table 1 percentages.

Falsification fields for the two clean checks are the methods quote, which states the randomized arm sizes.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic of Table 1 and the Results percentages listed above. No overall survival or progression-free survival values were recomputed, because the paper reports hazard ratios and p-values from a log-rank analysis and Kaplan-Meier estimates rather than printed event counts. The supplementary figures S1 to S3 were not inspected. The Table 2 layout in the cached full text is flattened, so the cell-level check of Table 2 is partial. The response-duration percentages were not resolved, and they are the main open item for this paper. The track label in the bundle metadata is the scaffold value and was left as provided.
