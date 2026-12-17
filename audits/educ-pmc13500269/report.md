# Psychological mechanisms linking a financial-literacy curriculum to scenario-based financial decision quality: a cluster randomized trial of financial self-efficacy and future-orientation in Chinese vocational students

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13500269/) in Frontiers in psychology (2026, [DOI 10.3389/fpsyg.2026.1906773](https://doi.org/10.3389/fpsyg.2026.1906773)) with the authors’ [public deposit](https://osf.io/ep7v4/). The files used here are `t1.csv`, `t2.csv`, `t3.csv`, `02_revision_analyses.py`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does a financial education curriculum change measures of financial knowledge and decisions? I compared changes from baseline at each of two follow-ups. Only four classes were available for assigning the curriculum. The distinction between evidence from individuals and from intact classes is particularly important here.

## Audited Claims & Verbatim Quotes

The selected passages include “Table 1 Difference-in-differences treatment effects at T2 and T3—wild cluster bootstrap (primary cluster-respecting inference) and OLS with class fixed effects and HC3 robust SE (individual-level effect-size estimates). Outcome Wave β (HC3 SE) p (robust) p (WCB) d FLS (financial literacy) T2 0.504 (0.22) 0.023 0.125 0.37 FLS T3 0.245 (0.23) 0.288 0.250 0.18 FSES (self-efficacy) T2 0.442 (0.14) 0.001 0.125 0.51 FSES T3 0.242 (0.14) 0.093 0.125 0.28 CFC (future-orientation) T2 0.300 (0.17) 0.084 0.125 0.30 CFC T3 0.101 (0.18) 0.572 0.250 0.10 DOSPERT (risk) T2 -0.302 (0.26) 0.242 0.125 -0.19 DOSPERT T3 -0.152 (0.27) 0.574 0.125 -0.10 DAS (debt attitude) T2 -0.258 (0.18) 0.141 0.125 -0.24 DAS T3 -0.189 (0.18) 0.302 0.375 -0.18 BDQ (decision quality) T2 0.125 (0.04) 0.002 0.125 0.48 BDQ T3 0.037 (0.05) 0.413 0.750 0.14 WCB = wild cluster bootstrap-t ( Cameron et al., 2008 ) with enumerated Rademacher weights across 2 4 = 16 sign combinations; p = k /16, where k is the number of enumerated draws”. The methods anchor reads “WCB constitutes the primary basis for causal inference at the unit of randomization;”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Decision quality T2 effect. The paper gives 0.125. The calculation gives 0.125417.
- Decision quality T2 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Decision quality T3 effect. The paper gives 0.037. The calculation gives 0.03706033.
- Decision quality T3 cluster p. The paper gives 0.750. The calculation gives 0.75.
- Literacy T2 effect. The paper gives 0.504. The calculation gives 0.5036972.
- Literacy T2 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Literacy T3 effect. The paper gives 0.245. The calculation gives 0.2449278.
- Literacy T3 cluster p. The paper gives 0.250. The calculation gives 0.25.
- Self-efficacy T2 effect. The paper gives 0.442. The calculation gives 0.4424086.
- Self-efficacy T2 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Self-efficacy T3 effect. The paper gives 0.242. The calculation gives 0.2421285.
- Self-efficacy T3 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Future orientation T2 effect. The paper gives 0.300. The calculation gives 0.3004473.
- Future orientation T2 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Future orientation T3 effect. The paper gives 0.101. The calculation gives 0.1005329.
- Future orientation T3 cluster p. The paper gives 0.250. The calculation gives 0.25.
- Risk T2 effect. The paper gives -0.302. The calculation gives -0.3018835.
- Risk T2 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Risk T3 effect. The paper gives -0.152. The calculation gives -0.1518682.
- Risk T3 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Debt attitude T2 effect. The paper gives -0.258. The calculation gives -0.2579167.
- Debt attitude T2 cluster p. The paper gives 0.125. The calculation gives 0.125.
- Debt attitude T3 effect. The paper gives -0.189. The calculation gives -0.1894026.
- Debt attitude T3 cluster p. The paper gives 0.375. The calculation gives 0.375.

## Deterministic Forensic Verification

I ran the scoring and bootstrap section of the authors’ Python revision script on the three files and separately fit its formulas with HC3 errors. The independent replay scores all six outcomes from individual answers, including the reversed questions. It pools the baseline with one follow-up at a time, adjusting for class, gender and wave. I compared each treatment by wave coefficient with the article and enumerated every choice of four signs for the residuals from the restricted fit.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The revision code includes historical manuscript values and an extra copy of the observed statistic in an intermediate calculation. Its final conversion uses only the sixteen sign patterns. I reproduced that final convention directly. Identity and sign reversal both tie the observed absolute statistic, so the smallest possible probability is two sixteenths. A numerical tolerance of one hundred millionth prevents floating point noise from losing those ties.

## Falsification Checks & Alternative Explanations

The individual literacy probability at the first follow-up is about .023, and decision quality gives about .002. Both come from the individual regression. Reading either one as the class-level result would overstate precision. The paper expressly separates these columns. I compared against the published table rather than against draft targets embedded in code.

## Limitations & Scope of Verdict

The fit uses the deposited scoring and observation rules. These checks do not verify mediation, the assignment procedure, the process generating missing observations, or generalization to other schools. Estimated changes with four clusters should be interpreted in light of the very coarse attainable probabilities.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
