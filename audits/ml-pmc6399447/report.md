# Audit Report: Pathologist-level classification of histologic patterns on resected lung adenocarcinoma slides with deep neural networks.

- Work ID: `ml-pmc6399447`
- Track: `ml-compbio`
- DOI: `10.1038/s41598-019-40041-7`
- PMCID: `PMC6399447`
- Journal: Scientific Reports (2019)

## Target Work & Canonical Source Anchors

The source is the PMC JATS full text (PMC6399447), read from the cached XML. The paper reports a residual network that classifies histologic patterns of lung adenocarcinoma on whole-slide images, compared with three pathologists on an independent test set of 143 whole slides. The paper has two tables. Table 1 gives the distribution of training crops, development patches and whole-slide counts by pattern. Table 2 gives average kappa, average pairwise agreement and robust agreement for the pathologists, the inter-pathologist comparison, a baseline model and the authors' model, each with 95% intervals.

The figures (Figure 3A and 3B, which hold the pairwise kappa and agreement values) were not retrieved, so the pairwise inputs to Table 2 were not available. No registry or supplement was retrieved for this bundle.

## Audited Claims & Verbatim Quotes

The checks test the printed values in Table 2. Robust agreement is defined in the table footnote as the share of slides on which an annotator agrees with at least two of the three other annotators. Average agreement and average kappa are defined as the mean over three pairwise comparisons, and the footnote states that average agreement was calculated in the same fashion as average kappa. The table caption and the Methods state the test set is 143 whole slides, and each pathologist and the model labelled all 143.

The claims in the abstract and Results text that restate Table 2 (the model's average kappa of 0.525 and average predominant agreement of 66.6%) were compared with the table. They match the printed table values. The abstract also prints an inter-pathologist kappa of 0.485 and agreement of 62.7%. The agreement matches Table 2, but the kappa does not: Table 2 prints 0.479.

## Deterministic Forensic Verification

Six checks were sealed, and all six fail. Checks 1 to 5 are GRIM checks on the robust-agreement column. Check 6 compares the abstract with Table 2.

Robust agreement, n = 143, one decimal. The footnote defines the value per annotator as agreement with at least two of the three other annotators, which is a yes or no result for each slide. A percentage of 143 slides must then equal a whole count divided by 143. The nearest attainable values are 66.4 and 67.1 (for Pathologist 1, 66.9), 72.0 and 72.7 (for Pathologist 2, 72.3), 74.8 and 75.5 (for Pathologist 3, 75.4), 68.5 and 69.2 (for the baseline model, 69.0), and 76.2 and 76.9 (for the authors' model, 76.7). None of the five printed values is attainable.

Inter-pathologist kappa. The abstract prints 0.485 and Table 2 prints 0.479 for the same comparison on the same test set. The gap of 0.006 is larger than the 0.001 that rounding allows. The other Table 2 rows support 0.479. Each average covers three pairs, so the three pathologist averages together count each pathologist pair twice and each model pair once. That gives (0.454 + 0.515 + 0.514 - 0.525) / 2 = 0.479.

Items not sealed, with reasons:

- Robust agreement, inter-pathologist (71.5%). This row summarizes three pathologists, and the mean of their printed values is 71.53%, so a single count over 143 does not apply.
- Average agreement, Pathologist 3 (63.1%) and the authors' model (66.6%). Each is a mean of three pairwise percentages, so it should equal a count over 3 x 143 = 429. The nearest counts give 62.9% and 63.2%, and 66.4% and 66.7%. However, if the three pairwise percentages were rounded before averaging, 271/429 = 63.17% can print as 63.1% and 286/429 = 66.67% can print as 66.6%. The pairwise values appear only in Figure 3B, which was not read, so these two values are not deterministic failures.
- Average agreement, inter-pathologist (62.7%). The formula used above for kappa gives (61.3 + 64.8 + 63.1 - 66.6) / 2 = 61.3%, with a rounding allowance of 0.1 point, against the printed 62.7%. The four printed values and this one do not fit together under the footnote's definition. The comparison uses a quantity derived from four cells, which the check inputs cannot bind to one printed number, so it is reported here and not sealed.
- The other average-agreement values, Pathologist 1 (61.3%, sum 263), Pathologist 2 (64.8%, sum 278) and the baseline model (60.1%, sum 258), are attainable over 429.

The Table 1 counts were also tested. The set sizes 245, 34 and 143 sum to 422 and match the text. The training crops (4,161) and development patches (1,068) equal the column sums. The row totals reconcile (for example, Lepidic 99 + 17 + 64 = 180). The per-pattern whole-slide columns sum to more than the set sizes (training 332 against 245, development 61 against 34, test 227 against 143). The Methods state that each test slide contains one or more patterns, so these columns count slide-pattern presence and are not partitions. They are recorded as explained in the examination inventory.

The 95% intervals in Table 2 were checked by hand. Each interval for the average-agreement and robust-agreement columns reproduces as the printed value plus or minus 1.96 times the square root of p(1 - p) / 143, to 0.1 (all 12 intervals). This shows that the intervals were computed with n = 143 around the printed values. The kappa intervals are symmetric around the printed values, and their pairwise inputs are not printed, so they were not tested beyond containment.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Three alternatives were rerun for the robust-agreement checks. The first is a smaller denominator. No whole number of slides from 5 to 142 reproduces all five printed values, and between 100 and 142 none reproduces even four of them. The printed confidence intervals also match n = 143.

The second is an averaging scheme. If the robust value were a mean over three yes or no results per slide (denominator 429), four of the five values would reproduce: Pathologist 1 (287/429 = 66.9%), Pathologist 2 (310/429 = 72.3%), the baseline model (296/429 = 69.0%) and the authors' model (329/429 = 76.7%). Pathologist 3 (75.4%) would still fail, because 323/429 is 75.3% and 324/429 is 75.5%. The paper describes no such averaging for this metric. The pattern suggests that the metric may have been computed differently from its printed definition.

The third is truncation instead of rounding. Over 143 slides, truncation gives 66.4, 72.0, 74.8, 68.5 and 76.2 or the next values up (67.1, 72.7, 75.5, 69.2 and 76.9), so none of the five printed values is reached.

The model's kappa of 0.525 is above both 0.485 and 0.479, and its robust agreement stays the highest in the column at any neighbouring attainable value. The headline impact is therefore recorded as not affecting the headline finding.

The GRIM proportion is the printed percentage divided by 100. The constant 100 is not printed anywhere in the paper, so the division is performed by hand and no input binding is attached to the reported mean.

## Falsification Checks & Alternative Explanations

For the robust-agreement checks, one yes or no result per slide was confirmed from the footnote and from the Results text, which says the metric indicates "the annotator's agreement with at least two of the three other annotators". The sample was confirmed from the table caption (143 slides) and from the Methods, which say the three pathologists labelled all 143 slides and the model was run on the same set. The paper reports no weighting, exclusion or missing label.

For the kappa comparison, the alternatives were rounding and a second definition. Rounding cannot produce the gap, and the abstract places 0.485 next to the 62.7% agreement that Table 2 prints on the 0.479 row.

Other text statements were compared with the tables. The abstract's model agreement of 66.6% and model kappa of 0.525 match Table 2. The Methods' counts (422 slides, 279 for training and development, 245 and 34 split, 143 test; 4,161 training crops; 1,068 development patches) match Table 1. The text's statement that the training crops average about 17 per image (4,161 / 245 = 16.98) matches. The statement that 39.5% of predominant disagreements were acinar versus lepidic cannot be recomputed, because the total number of disagreements is not printed. The statement that all pairwise predominant kappa values lie between 0.41 and 0.60 cannot be tested without Figure 3A.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 values and the Methods and Results text. The pairwise kappa and agreement values in Figure 3 were not retrieved, so the averages in Table 2 could not be recomputed from their inputs. The session-level data, the trained model and the pathologists' individual labels were not retrieved.

The robust-agreement findings depend on the paper's printed definition of the metric and on the denominator of 143 slides. If the authors used a different definition, the findings would change, and the paper does not state one.

The findings are small. The kappa values differ by 0.006, and each robust-agreement value lies 0.1 to 0.3 points from its nearest attainable value. None changes the direction of the model's comparison with the pathologists.

Counts: 6 checks sealed, all failing. Not sealed: one inter-pathologist robust value, two average-agreement values that depend on the order of rounding, one inter-pathologist average that does not fit the other rows, the attainable average-agreement values, and the intervals, which were computed by hand.
