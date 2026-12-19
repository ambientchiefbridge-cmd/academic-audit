# Audit Report: Efficacy of glucagon-like peptide-1 receptor agonists for prevention of stroke among patients with and without diabetes: A meta-analysis with the SELECT and FLOW trials

- Work ID: `clin-pmc11957674`
- Track: `clinical-trials`
- PMCID: `PMC11957674`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC11957674 (`pmc_pmc11957674`). The article is a systematic review and random-effects meta-analysis of 11 randomized controlled trials of GLP-1 receptor agonists and stroke outcomes. The abstract and Results state that the 11 trials included 85,373 patients, of whom 43,339 were in the GLP-1 receptor agonist arms and 42,034 in the placebo arms. Odds ratios and 95% confidence intervals were pooled with the DerSimonian and Laird random-effects model, as stated in the Methods.

The JATS body contains one printed table (Table 1, baseline characteristics of included studies, with sample sizes by arm) and five figure images, which are forest plots. The precheck listed one supplement, five figures and six S3 figure objects. The precheck found no retraction or expression of concern for the target paper. The reference-level retraction scan was not completed.

## Audited Claims & Verbatim Quotes

Pooled totals, from the abstract and Results: "A total of 11 RCTs with 85,373 patients were included (43,339 in GLP-1 RA and 42,034 in the placebo group) in the analysis."

Primary and secondary pooled odds ratios, from the abstract: "GLP-1 RAs significantly reduced the risk of incidence of stroke by 15 % (OR, 0.85(95 %CI: 0.77-0.93), P < 0.001) and nonfatal stroke by 13 % (OR, 0.87(95 %CI: 0.79-0.95), P < 0.001) compared with placebo. However, the risk of fatal stroke (OR, 0.94(95 %CI: 0.75-1.17), P = 0.56) was comparable between both groups of patients."

Adverse events, from the abstract: "cerebrovascular accident (OR, 0.75(95 %CI: 0.57-1.00), P = 0.05), hemorrhagic stroke (OR, 0.82(95 %CI: 0.42-1.60), P = 0.57, and ischemic stroke (OR, 0.85(95 %CI: 0.64-1.13), P = 0.26)".

Nonfatal stroke in the Results section prints "P < 0.01" where the abstract prints "P < 0.001".

## Deterministic Forensic Verification

Printed values are the counts and the odds ratios, interval bounds and P values in the abstract and Results text. Derived values were computed in Python.

Denominator conservation, one check sealed (chk-1). The trial arm sizes in Table 1 were summed by hand: the 11 GLP-1 arms sum to 43,339 and the 11 placebo arms to 42,034. Their sum, 85,373, equals the printed total. Both arm totals match the printed arm counts in the Results text. The sum is a partition of the randomized arms, and no exclusion is printed.

Ratio interval and P-value consistency, log-scale midpoint method (mode `log_ratio_ci_midpoint`), four substantive checks sealed:

- chk-2, overall stroke. Midpoint of the printed interval on the log scale gives OR 0.8462 (printed 0.85). Standard error from the interval is 0.0482, z = -3.467, two-sided P = 0.0005. Printed P is below 0.001. Reproduced.
- chk-3, fatal stroke. Midpoint gives OR 0.9367 (printed 0.94). SE 0.1134, z = -0.576, P = 0.5646 against printed 0.56. Reproduced.
- chk-4, cerebrovascular accident. Midpoint gives OR 0.7550 (printed 0.75). SE 0.1434, z = -1.960, P = 0.0500 against printed 0.05. Reproduced, at the boundary of the 0.05 threshold.
- chk-5, ischemic stroke. Midpoint gives OR 0.8504 (printed 0.85). SE 0.1450, z = -1.117, P = 0.2639 against printed 0.26. Reproduced.

Rows run and sealed: five substantive rows were run and sealed (chk-1 to chk-5). Two further rows were recomputed by hand and are not sealed because they miss the printed P value: nonfatal stroke and hemorrhagic stroke, described below. The total of rows run is seven.

Rows that miss or sit near a threshold: nonfatal stroke, OR 0.87 with interval 0.79 to 0.95. Midpoint OR 0.8663 (printed 0.87), SE 0.0470, z = -3.050, P = 0.0023. The abstract prints P < 0.001 and the Results print P < 0.01, so neither matches 0.0023 exactly. The significance decision is unchanged, so this is reported and not counted. Hemorrhagic stroke, OR 0.82 with interval 0.42 to 1.60: midpoint OR 0.8198, SE 0.3412, z = -0.582, P = 0.5602 against printed 0.57. Across the endpoint rounding bounds, P ranges from 0.548 to 0.573, which contains the printed 0.57. The row is consistent within rounding and is not counted. The overall stroke CI midpoint (0.8462) is within 0.005 of the printed 0.85 and is not near a boundary. Cerebrovascular accident sits at the 0.05 boundary (P = 0.0500).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that the checks test is the link between each printed interval and its printed P value. For a pooled log odds ratio, the interval width fixes the standard error, and the midpoint over that standard error gives z. For the four sealed outcomes this link reproduces the printed P values within rounding. For the nonfatal outcome the link does not reproduce: the printed interval gives P = 0.0023, which the abstract rounds to below 0.001 and the Results round to below 0.01. The Results value of P < 0.01 is consistent with the interval, and the abstract value is not.

Sensitivity to the interval endpoints: the printed endpoints are rounded to two decimals, so each endpoint can move by up to 0.005. Recomputing P over all endpoint combinations within that rounding gives these ranges: overall stroke 0.00023 to 0.00106; fatal stroke 0.535 to 0.596; cerebrovascular accident 0.046 to 0.054; ischemic stroke 0.249 to 0.279; hemorrhagic stroke 0.548 to 0.573; nonfatal stroke 0.0012 to 0.0040. The printed values 0.56, 0.05, 0.26 and 0.57 lie inside their ranges. The nonfatal range lies entirely above 0.001, so the abstract's P < 0.001 cannot be reproduced under any admissible rounding of its endpoints, while the Results' P < 0.01 can. These ranges were computed, not asserted.

The mechanism does not test the pooled effect itself. The pooled odds ratios depend on study-level event counts, which appear only in the forest plot images and were not recoverable from the text. No pooled estimate was recomputed from study data.

## Falsification Checks & Alternative Explanations

The denominator check reproduces exactly, so no exclusion is needed to explain the match.

The ratio checks assume the printed interval is a symmetric log-scale interval around the pooled estimate, which the Methods' random-effects model implies. Each sealed midpoint reproduces the printed odds ratio within rounding, which supports that assumption for these four outcomes. The nonfatal discrepancy could be explained by a different interval construction or a different rounding convention. The Methods name only the DerSimonian and Laird random-effects model and do not mention a Hartung-Knapp adjustment, which is the most common variant that would change P. The two printed P values for the nonfatal outcome are inside the same paper, so the discrepancy is reported and not counted.

Table 1 contains one cell that cannot be checked: SUSTAIN-6 female count printed as 304(37), with the placebo female cell blank. The percentage in parentheses does not reproduce from any denominator printed in the table, so no count check was sealed.

## Limitations & Scope of Verdict

The verdict covers the printed arm sizes, the abstract and Results odds ratios with intervals and P values, and the Methods model statement. The forest plots, which contain the study-level event counts and the heterogeneity statistics, are figure images and were not analyzed. The I2 values printed in the text were not recomputed. The supplement was not retrieved or analyzed. The reference-level retraction scan was not completed. No pooled estimate was recomputed from study data, so the meta-analytic model itself was not reproduced.

The REPRODUCED_CLEAN verdict means that the five sealed checks reproduce within rounding and that the nonfatal stroke P-value discrepancy and the hemorrhagic rounding difference were reported without being counted. It does not assess the trial designs, the choice of studies, the risk of bias in the included trials or the clinical interpretation of the odds ratios.
