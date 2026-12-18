# Audit Report: Oxytocin neurons signal state-dependent transitions from rest to thermogenesis and behavioral arousal.

- Work ID: `psyc-pmc13722414`
- Track: `psych-behavior`
- DOI: `10.7554/elife.108212`
- PMCID: `PMC13722414`
- Journal: eLife
- `pmc_pmc13722414` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13722414&retmode=xml` (SHA-256: `093026506ffa283712fe52b8d29b7dbdb7f53afd91cd50e47a69d2e3e57dbe5b`)

## Target Work & Canonical Source Anchors

The target is the eLife research article "Oxytocin neurons signal state-dependent transitions from rest to thermogenesis and behavioral arousal" (DOI 10.7554/elife.108212, PMCID PMC13722414). The JATS metadata gives a published date of 2026-10-30. The article contains one table, a key resources table of reagents with no test statistics, and 16 figures. The canonical source is the PMC JATS XML at the efetch URL listed in the snapshot, with SHA-256 093026506ffa283712fe52b8d29b7dbdb7f53afd91cd50e47a69d2e3e57dbe5b. The study design is an in-vivo fiber photometry and thermography study in mice. The figure legends print N=8 mice with 50 recordings for the solo photometry analysis, N=7 paired animals, and N=50 recordings. The analysis is built largely on linear mixed-effects models with mouse identity as a random effect. The article refers to a Supplementary file 1 that holds the full statistical analysis. That file is outside the canonical source and was not checked.

## Audited Claims & Verbatim Quotes

Two printed F-tests in the Results text were audited. The first reads, verbatim, "PeakPlus effect: F(1, 161)=4.60, p=0.033" for quiescence transitions. The second reads "F(1, 113)=5.64, p=0.019" for quiescent huddling transitions. Both come from the sentence stating that transitions preceded by PVN OT peaks show larger post-offset increases in body temperature than transitions lacking peaks. The methods sentence used as the methods quote states that separate linear mixed models were fit for quiescence and quiescent huddle offsets, with mouse identity as a random effect.

Printed statistics that were read but not counted are listed in the falsification section. They include the likelihood ratio statistic "likelihood ratio test, χ²=7.15, p=0.0056" for the stimulation term, and 19 printed t-statistics with p-values from linear mixed models, none of which print a degrees-of-freedom value.

## Deterministic Forensic Verification

The precheck scanner found two candidate F-statistics in the text (nhst_scanned=2). The scanner flagged the F(1, 113) statistic as MINOR_NHST_DRIFT. That flag came from a decimal-inference step in the precheck, which set p_decimals to 4 for the printed value "0.019". The printed value has three decimals, so the decimal count is three. Rerunning the same kernel with p_decimals=3 and stat_decimals=2 returns REPRODUCED_CLEAN for both F-tests. Both F-tests are therefore counted as substantive checks.

Rows run: 2 nhst rows (both F-tests). Rows sealed: 2. Both rows are REPRODUCED_CLEAN.

Recomputed values, all derived from the printed F and df: for F(1, 161) = 4.60, p = 0.03347; for F(1, 113) = 5.64, p = 0.01924. The printed p-values are 0.033 and 0.019. No value was read from a figure image. The printed F values, df values and p values are printed values, and the recomputed p-values are derived values.

Rows that sit near a threshold: the F(1, 161) row. Its recomputed p of 0.03347 lies 0.00003 below the 0.0335 rounding boundary, and the printed value of 0.033 requires F of at least 4.5985 under df2 = 161. The F(1, 113) row sits comfortably inside its rounding window.

Discrepancy seen but not counted: the likelihood ratio statistic "χ²=7.15, p=0.0056" for the stimulation term. With one added fixed-effect term, the recomputed p is 0.00750 (derived), against the printed 0.0056. The printed p does not reproduce at df=1 or df=2 (df=2 gives 0.02802, derived). Both the printed and recomputed p-values are below 0.01 and below 0.05, so the significance decision does not change. This is a p mismatch that does not change the decision, so it is recorded here and not sealed as a check.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism under test is the reported association between a burst of PVN oxytocin-neuron activity before a rest offset and a larger subsequent rise in body temperature. The diagram below shows the structure of the audited statistics.

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity of the first F-test to the denominator degrees of freedom: at F = 4.60, the recomputed p is 0.03358 at df2 = 150, 0.03353 at df2 = 155, 0.03348 at df2 = 160, 0.03347 at df2 = 161, 0.03344 at df2 = 165, and 0.03339 at df2 = 170 (all derived). The printed p of 0.033 holds at the printed df2 of 161, and it fails at df2 of 150 or 155. The paper does not state how the denominator degrees of freedom were obtained, so the agreement with the printed value depends on the printed df2 being the one used.

Sensitivity of the second F-test: at F = 5.64 with df2 = 113, the recomputed p is 0.01924 (derived). Across the printed F rounding window the p runs from 0.01919 to 0.01929 (derived). This range sits well inside the window implied by the printed 0.019.

## Falsification Checks & Alternative Explanations

The benign alternative that a different denominator method produced the printed p-values was tested for the first F-test as described above. Under the printed df2 the values reproduce; under nearby denominators they cross the printed rounding boundary. The verdict therefore rests on the printed df2.

The methods quote states that separate linear mixed models were fit with mouse identity as a random effect. It does not name the test that produced the F-statistics, nor the denominator method. The F-tests are counted because the statistic, both degrees of freedom and the p-value are printed together, so the p-value can be recomputed without any unstated assumption beyond the printed df2.

The likelihood ratio statistic was not counted, for the reason given in the verification section. Its degrees of freedom are not printed. The stimulation term adds one parameter under the methods description, which implies df=1, and the printed p does not match that value.

The 19 linear mixed-model t-statistics printed in the Results text were not counted. Their degrees of freedom are not printed, and an implied degrees-of-freedom value cannot be fixed from the text alone. Several are printed as inequalities (p<0.025, p<0.0065), which constrain them but do not test them.

Precheck note: the decimal-inference rule that produced the spurious MINOR_NHST_DRIFT flag assigns p_decimals = max(2, len(p) - 1). For "0.019" this yields 4 instead of 3. This is a tooling observation, not a finding about the paper.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the two printed F-tests in the Results text, which is the minimum number of substantive checks the verdict requires. It states that these two printed F-statistics, degrees of freedom and p-values are arithmetically consistent under the printed rounding. It makes no claim about the other statistics in the article, the linear mixed-model t-tests, the likelihood ratio statistic, the figure data, the biological interpretation, or the paper's conclusions. Supplementary file 1, which the article names as holding the full statistical analysis, was not available in the canonical source and was not checked. The figures were not read for numerical content. No conservation or subgroup-sum check applies, since the article prints no count tables. The F-test recomputations rest on the printed degrees of freedom; the denominator method is not stated in the paper. Nothing in this report characterizes the authors' intent or the quality of the work.
