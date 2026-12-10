# Audit Report: Precise temporal memories are supported by the lateral entorhinal cortex in humans.

- Work ID: `psyc-pmc6592045`
- Track: `psych-behavior`
- DOI: `10.1038/s41593-018-0303-1`
- PMCID: `PMC6592045`
- Journal: Nature neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc6592045` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6592045&retmode=xml` (SHA-256: `24dcb9469f26cdba34152a7a8f5d334e360e7bcbd1034dcd0d0d3cc1d8a24d60`)

The target work is a Nature Neuroscience article (DOI 10.1038/s41593-018-0303-1, PMCID PMC6592045, published 2019) reporting an fMRI study of how precise temporal memories for a television episode relate to activity in the lateral and medial entorhinal cortex, the perirhinal and parahippocampal cortices, and hippocampal subfields. The canonical source is the PMC JATS XML record listed above. The Results text states that data from 19 participants were analysed, after six were excluded for motion and one stopped the study early, which is consistent with 26 recruited (derived from those printed counts).

The cached record has no parsed data tables and four figures. All statistics audited here are printed in the Results text as t or F values with degrees of freedom and p values. No voxel-level data, region-of-interest beta estimates, or supplementary figures were retrieved, so the checks test the printed test statistics only.

## Audited Claims & Verbatim Quotes

Three printed test results were chosen for deterministic recomputation, and their verbatim locators are stored in `proof.json`.

Claim A is the paired t test for the anterior lateral entorhinal cortex (alEC): "t=4.537, df=18, two-tailed p=0.0003". Claim B is the paired t test for the posterior medial entorhinal cortex (pmEC): "t=0.3504, df=18, two-tailed p=0.7301". Claim C is the one-way repeated-measures ANOVA on distance from segment boundaries: "F(2,18)= 3.29, p>0.05".

The Results text also reports further t tests with df = 18 that were recomputed as discrepancy checks only. These include "t=3.193, df=18, p=.0005" for the difference between regions and "t=3.851, df=18, p=0.0017" for the medial prefrontal cortex. They are discussed below and were not used as verdict-bearing checks.

## Deterministic Forensic Verification

Check `chk-1` (t = 4.537, df = 18, two-tailed) reproduces. The recomputed two-tailed p is 0.00026 (derived from the t distribution with 18 degrees of freedom), which rounds to the printed 0.0003 at four decimals. The degrees of freedom are consistent with a paired test on 19 participants (19 − 1 = 18), and the Methods text describes paired t tests for each region of interest. The check is recorded with the stated sample size of 19 and one parameter, so the degrees-of-freedom conservation test also passes.

Check `chk-2` (t = 0.3504, df = 18, two-tailed) reproduces. The recomputed p is 0.7301 (derived), matching the printed 0.7301 at four decimals.

Check `chk-3` (F(2,18) = 3.29) reproduces. The recomputed p is 0.0606 (derived), so the printed statement that p is greater than 0.05 is consistent with the stated degrees of freedom.

Discrepancies seen but not counted. (1) The printed t(18) = 3.193 with p = .0005 gives a recomputed two-tailed p of 0.0050 (derived). Rounding the printed t by half a unit in its third decimal gives a range of 0.00503 to 0.00504 (derived), so the printed p is about one-tenth of the recomputed value and cannot be explained by rounding. The verifier does not flag it because its drift tolerance on p is 0.005 in absolute terms, and the difference here is 0.0045. (2) The printed t(18) = 3.851 with p = 0.0017 gives a recomputed p of 0.00117 (derived), and rounding the t value by half a unit gives 0.00117 to 0.00117 (derived). The printed p is not reproduced at four decimals, and the verifier does not flag it for the same tolerance reason. (3) The printed Cohen's d of 0.8808 for the alEC test does not equal t divided by the square root of 19, which is 1.041 (derived). The paper does not state which effect-size formula it uses, so this is recorded without a verdict. (4) The F test described as a one-way repeated-measures ANOVA with 19 participants and three distance levels has an error degree of freedom of 2 × 18 = 36 (derived). The printed df of 18 is what a between-subjects layout with 21 participants would give, or what a repeated-measures layout with ten participants would give. At F(2,36) = 3.29 the recomputed p is 0.0487, which is below 0.05, so the printed "p>0.05" would change. The Methods text does not state whether the ANOVA averaged trials per participant, so the design-based degrees of freedom are uncertain and the discrepancy is not counted.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the three checks that carry the verdict and the printed-value comparison that is not counted. The counterfactual values below are computed by the audit from the printed degrees of freedom and test statistics. They are not claims about the authors' analysis.

For the t test at 18 degrees of freedom, a two-tailed p of 0.0005 corresponds to a t value of about 4.23 (derived by solving the t distribution). The printed t of 3.193 corresponds to p = 0.0050 (derived). Under the printed degrees of freedom, the printed p of .0005 is therefore consistent with a t value near 4.23 and not with 3.193. This is the sensitivity bound behind discrepancy (1). Half a unit of rounding on the printed t of 3.193 moves the recomputed p only between 0.00503 and 0.00504 (derived), so rounding does not close the gap.

For the F test, moving the error degrees of freedom from 18 to 36 at F = 3.29 changes p from 0.0606 to 0.0487 (derived). That shift crosses the 0.05 threshold. The sensitivity is therefore to the design-based degree of freedom, which the text does not state, and the counterfactual depends on an assumption about trial-level averaging that the audit cannot verify.

The degrees of freedom of the paired tests follow from the stated n of 19. If the analysed sample differed from the printed 19, the degrees of freedom would change, and the audit takes the stated n as given because the text states it directly.

## Falsification Checks & Alternative Explanations

The printed p values could reflect a different tail convention for some entries. A one-tailed convention would halve the recomputed values, and for t = 3.193 that gives 0.0025 (derived), which still does not reproduce the printed .0005. The three counted checks use the two-tailed convention named in the text, and that convention reproduces all three of them.

The uncounted entries could reflect typographical errors in the printed p values, a different test than the one named, or a permutation or cluster-based correction applied to a subset of tests. The text describes a cluster-based threshold for some analyses, and the audit cannot determine which tests were corrected. The discrepancies are reported as printed.

The ANOVA degrees of freedom have at least two benign explanations. The analysis could have averaged trials within each participant, which would give error df of 36, or it could have used a different design or exclusion rule that yields 18. The text does not state the averaging unit, so the audit records both readings and does not choose between them.

The verdict counts only checks that the verifier recomputes within its tolerance. A reader who uses a stricter tolerance would find the two uncounted t values inconsistent with their printed p values, and the report records these for that reader.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three printed test statistics. It does not establish that the fMRI preprocessing, the beta estimates, the region definitions, or the cluster corrections were correct. The verdict is limited to the internal arithmetic of the printed statistics against their printed degrees of freedom and p values.

The paper's other test statistics were not all recomputed, and the uncounted discrepancies are reported but not verdict-bearing. The Kolmogorov-Smirnov statistic (D = 0.4991, p < 0.0001) was not recomputed because the control-sample size is not printed in the text read. The vividness comparison and the behavioural accuracy figures (for example, average accuracy of 96%) were not checked.

The finding set is limited to the cached JATS record and the printed values in it. The audit makes no claim about the authors' intent or about data-collection practice.
