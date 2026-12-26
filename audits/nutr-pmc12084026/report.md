# Audit Report: Microbes with higher metabolic independence are enriched in human gut microbiomes under stress.

- Work ID: `nutr-pmc12084026`
- Track: `nutrition-epi`
- DOI: `10.7554/elife.89862`
- PMCID: `PMC12084026`
- Journal: eLife

## Target Work & Canonical Source Anchors

The target is the eLife version of record on high metabolic independence (HMI) in gut metagenomes from healthy people and people with inflammatory bowel disease (IBD), with the author-response material that the article XML carries. The canonical source is the PubMed Central JATS XML for PMC12084026, cached with the digest recorded in the source snapshot. The analysis rests on printed text, Appendix 2 tables 1 and 2 (correlation labels), and the two author-response tables (Author response table 1, the Bacteroides genomes classified as HMI at each threshold; Author response table 2, genome-level results at each threshold). The 28 figures were not used for any value. The per-sample copy-number matrices and the Supplementary files were not retrieved, so no enrichment p-value or classifier metric was recomputed from raw data.

Printed values are quoted from the source. Derived values are sums, products, quotients or rounded ratios that this report computes from printed values, and each is stated where it appears. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Methods metagenome-selection paragraph states that "There are 100 distinct individuals represented in the 150 HMP gut metagenomes - 56 of which were sampled just once and 46 of which were sampled at 2 or 3 time points". The Results and Data availability text give deeply sequenced sample sizes for the healthy group (n = 229), the IBD group (n = 101) and the non-IBD group (n = 78), and state 330 deeply sequenced healthy and IBD samples and 408 deeply sequenced metagenomes overall. The text states that the HMI score threshold of 24.75 "corresponds to an average of 75% completeness in the 33 IBD-enriched modules".

The appendix on batch effects states that "Le Chatelier et al., 2013 contributes 151 (52.8%) of the healthy samples, and Vineis et al., 2016 contributes 64 (63.4%) of the IBD samples". A later appendix passage prints the same two counts against the combined healthy and IBD set: "n = 151 out of 330 or 45.8%, all of which were healthy samples" and "n = 64 out of 330 or 19.4%". The Results give the group sizes as healthy "(n = 229)" and IBD "(n = 101)".

The text also reports a classifier with "76.8%" sensitivity, "89.5%" specificity, "85.6%" accuracy and "0.832" AUROC over the 330 samples, and two author-response tables print thresholds for the HMI score.

## Deterministic Forensic Verification

Three checks are sealed: two fail and one reproduces. The first (chk-1) is a sample-composition conservation check. The printed total of 100 individuals is divided by the text into 56 sampled once and 46 sampled at 2 or 3 time points. These two printed counts sum to 102, which is 2 more than the total, with no declared exclusion. A one-digit change (100 to 102, 56 to 54, or 46 to 44) would close the gap; the check is sealed as printed.

The second (chk-2) is the share of healthy samples from one study. The text prints 151 (52.8%) of the healthy samples. The printed healthy n is 229, and 151/229 is 65.94% (derived), which prints as 65.9. The count is supported elsewhere: the paper prints 151 out of 330 as 45.8%, which reproduces, and it prints 78 healthy samples left after that study is removed, which equals 229 minus 151 (derived). The percentage is therefore the value that does not fit. A count of 121 would give 52.84% (derived).

The third (chk-3) covers three sibling percentages, and all reproduce: 64/101 = 63.37% (printed 63.4), 151/330 = 45.76% (printed 45.8) and 64/330 = 19.39% (printed 19.4). The first of these is in the same sentence as the failing value and uses the deeply sequenced IBD group as its denominator, which supports reading the healthy percentage on the deeply sequenced healthy group.

Rows run and their results follow. Sum and count checks run: 229 + 101 + 78 = 408 reproduces (count-only, pass); 229 + 101 = 330 reproduces (pass); 24 of 338 genomes equals 7.1% (the text states 7%, pass); 7 of 330 is 2.1%, above the stated "over 2% (n > 6)" (pass). Author response table 1 percentages: 6/20 = 30%, 4/20 = 20%, 3/20 = 15% and 0/20 = 0% all reproduce (pass). Author response table 2 thresholds reproduce 0.01 times 33 times the completeness percentage for the rows 75 to 80 (pass). The 85.6% accuracy equals the sample-weighted combination of the printed sensitivity and specificity, (0.768 x 101 + 0.895 x 229) / 330 = 0.8561, which is a consistency check only, because the printed values are means over 25 folds and the pooled rate cannot be recomputed from them.

Rows not sealed, each with its reason. Author response table 1 appears one line out of step with its row labels: the score 24.75 sits in the header cell, the row labelled 75 shows 25.08, and the row labelled 80 is empty. Read in order, its six scores (24.75, 25.08, 25.41, 25.74, 26.07 and 26.4) are the same six that Author response table 2 prints for 75 to 80, and they equal 0.01 times 33 times the completeness percentage. This is a layout offset with no conflicting value, so it is not a finding. The classifier sensitivity, specificity and AUROC are means over folds and cannot be recomputed without the fold-level predictions. The 33 modules split across categories (33%, 21%, 15%, 12%, 6% and 6%) sum to 93%; read against 33 modules these percentages imply 11, 7, 5, 4, 2 and 2 modules, which total 31 and exceed the 23 biosynthetic modules stated in the text, so the category partition is not stated and the row cannot be tested. The statement that 98 of 117 modules have a higher normalized copy number in IBD depends on the per-sample copy-number matrices, which were not retrieved, so it is untested here. The text's 304 genomes annotated in "at least 90%" of the 338 genomes equals 89.9% (304 / 338 = 0.8994), which rounds to the printed 90% at whole-number precision, so it is inside rounding and not a finding. Appendix 2 table 1 labels the Community size PPCN-error entry SOME with an upper bound of +R <= 0.16; under the table's own definition, SOME needs |R| above 0.19, so the label does not match the printed bound. No kernel mode tests bin labels, so this is reported for review. Author response table 2 p-values (Wilcoxon and Kruskal-Wallis) need the per-genome data and were not recomputed.

The automated precheck found no p-value statistics that a kernel could recompute, so the enrichment tests in the main Results are untested here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sample composition, the printed total of 100 would reproduce from its two subgroups only if one of the printed counts were 2 lower (54 or 44) or the total were 102. For the healthy share, the printed count of 151 reproduces with a percentage of 65.9, and the printed percentage of 52.8 reproduces with a count of 121.

Sensitivity to the choice of denominator was checked for the healthy share. With a count of 151, a percentage of 52.8 needs a denominator of 286 (151/286 = 52.80%, derived), and the paper prints no such number. On the combined set of 330 the share is 45.8%, which the paper prints separately. On all 408 deeply sequenced samples it is 37.0% (derived). No printed group size reproduces 52.8.

## Falsification Checks & Alternative Explanations

For the sample composition check, the Methods paragraph and the Data availability section were read for any exclusion, missing-data rule or subsampling statement that would explain 2 persons. None is printed, so the declared exclusion is zero. One alternative is that two people were counted in both subgroups, but "sampled just once" and "sampled at 2 or 3 time points" exclude each other, so an overlap contradicts the wording. The gap of 2 therefore stands as printed.

For the healthy share, the alternatives are a different healthy group or a different count. The sentence cites Supplementary file 1b, which was not retrieved, so a healthy group of another size could in principle be listed there. The same sentence uses the deeply sequenced IBD group of 101 for its other percentage, and the paper elsewhere places all 151 samples in the deeply sequenced set, so the printed healthy n of 229 is the matching denominator.

## Limitations & Scope of Verdict

The verdict covers the printed text, the Appendix 2 tables and the two author-response tables. It does not cover the 28 figures, the Supplementary files, the per-sample copy-number matrices or the registered analysis code, none of which were retrieved. The enrichment p-values, the classifier metrics and the module-level statistics were not recomputed from raw data, so the audit makes no statement about whether the enrichment results or the classifier performance reproduce.

The two sealed findings are arithmetic discrepancies in printed counts. The headline impact is recorded as absent: the count of 102 concerns a sample-composition sentence, and the 52.8% figure is a description of one study's share in an appendix. The unsealed rows listed above are not findings under this verdict; their denominators or methods are not stated in the paper, or the table layout accounts for them.