# Audit Report: Preoperative Cannabis Use and Ankle ORIF Outcomes: Higher Risks of Infection, Nonunion, and Reoperation.

- Work ID: `nutr-pmc12754024`
- Track: `nutrition-epi`
- DOI: `10.1177/10711007251385971`
- PMCID: `PMC12754024`
- Journal: Foot & Ankle International

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study that uses the TriNetX Research Network to compare patients with documented cannabis use within 3 months before open reduction and internal fixation (ORIF) of rotational ankle fractures against propensity-score-matched patients without documented use. The paper reports 90-day and 6-month medical complications, 3-year and 5-year surgical outcomes, and a Bonferroni-adjusted significance threshold of P less than .0015 across 34 outcomes. The only canonical source anchored for this audit is the JATS XML full text of PMC12754024, cached by the desk and identified by the anchor below.

- `pmc_pmc12754024` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12754024&retmode=xml` (SHA-256: `a65ad56a9136eab02bd7f17e0dcab30d08fcd20d4adcb3cb0b73d9fde138bbe7`)

The Results report 3,140 cannabis-use patients and 122,338 non-use patients before matching, which sum to the 125,478 patients shown in the flowchart (derived). Matching produced 3,126 patients in each arm. The JATS metadata gives a published date of 2025-11-16 and no receipt or acceptance dates. The precheck extracted 30 reference DOIs. Its retraction lookup returned an HTTP 400 error and checked zero references, so reference retraction status was not assessed. The supplementary material was not in the cached source.

## Audited Claims & Verbatim Quotes

Three claims were recomputed from the printed tables. The quotes below were extracted with `desk.py quote` from the cached JATS full text.

1. Three-year nonunion, stated as significant at the paper's threshold: "At 3 years postoperatively, cannabis users demonstrated significantly higher rates of nonunion (1.30% vs 0.55%, P < .001)". The Table 3 row reads "Nonunion 30 (1.30) 13 (0.55) 2.308 (1.207, 4.413) <.001", and the table footnote marks values "bolded ( p < .0015)".
2. The significance rule: "The Bonferroni-adjusted significance threshold was calculated as 0.05 ÷ 34 = 0.00147. Accordingly, statistical significance was defined as p <.0015."
3. The printed percentages and counts for the outcome rows, which the table footnote defines as: "The values indicate the number of patients, with percentages shown in parentheses." The footnote also states: "Patient counts of ≤10 are not reported on TriNetX." Examples checked include Table 1 "Opioid use 11 (13.40) 19 (11.00) 1.221 (0.610, 2.446) .573" and "Emergency department visits 29 (3.40) 38 (3.80) 0.894 (0.556, 1.437) .643".

The Methods name the tests used: "Fisher exact test, χ² test, and Student t test were used for categorical and continuous variables, respectively."

## Deterministic Forensic Verification

Three checks were scored through `desk.py seal`. One returns a defect verdict and two return REPRODUCED_CLEAN. Three printed-percentage comparisons were also recomputed and are reported as unscored observations; an earlier draft scored them as defects, and on review they were removed from the scored checks for the reason given under Falsification Checks. Every number below was recomputed in Python from the printed counts and denominators. The labels "printed", "derived" and "read off the table" identify the source of each value.

Check chk-1 tests the three-year nonunion comparison (30 of 3,126 against 13 of 3,126, printed counts and matched size). The recomputed two-sided chi-square p is 0.0093 without continuity correction, 0.0143 with Yates correction, and 0.0134 by two-sided Fisher exact test (all derived). The one-sided Fisher p is 0.0067 (derived). Each of these exceeds the paper's threshold of 0.0015, so the printed P less than .001 and the bolded significance status are not reproduced under that threshold. The printed confidence interval gives a Wald p near 0.011 on the log scale (derived from the printed interval). The printed risk ratio 2.308 equals 30/13 (derived), so the counts and the ratio agree with each other and with the interval, while the printed p-value does not.

Observation (not scored): the printed percentages for the same row. 30 of 3,126 is 0.96%, not the printed 1.30%, and 13 of 3,126 is 0.42%, not 0.55% (derived). The percentages would correspond to denominators near 2,308 and 2,364 (derived), which differ from the stated matched size.

Two further observations (not scored) concern the 90-day percentages for opioid use and emergency department visits. Opioid use of 11 patients is printed as 13.40%, which corresponds to a denominator of about 82 (derived). Emergency department visits of 29 patients is printed as 3.40%, which corresponds to a denominator of about 853 (derived). Both fail to reproduce at 3,126.

Across all 64 printed cannabis and control percentages in Tables 1 to 3, 34 values are not reproduced from the printed counts at 3,126 under standard rounding at the printed precision (derived). The mismatches are not limited to one table, and no single denominator reproduces every row.

Check chk-5 (REPRODUCED_CLEAN) confirms that the three-year reoperation p-value of P less than .001 is consistent with the 0.0015 threshold: chi-square p 0.0010 and Fisher p 0.0014 (derived). Check chk-6 (REPRODUCED_CLEAN) confirms that the nonunion risk ratio sits at the geometric midpoint of its printed interval (derived).

Two further patterns were recorded but not counted as defects. The printed risk ratios differ from the ratio of printed counts for several rows: emergency department visits at 90 days are printed as 0.894 where 29/38 gives 0.763, and readmission at 90 days is printed as 1.724 where 82/51 gives 1.608 (both derived). The 90-day readmission p-value of less than .001 is reproduced if the printed percentages are used to infer denominators near 2,562 and 2,833, but not at 3,126 (derived). Those patterns are consistent with the printed percentages and risk ratios coming from different denominators than the printed counts, which the paper does not state.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the canonical source through the kernel checks to the verdict. It contains no values beyond its labels.

The sensitivity question for the nonunion finding is whether any reasonable denominator reproduces P less than .0015. Using the percentage-implied denominators of 2,308 and 2,364 in place of 3,126 gives a chi-square p of 0.0073 and a Fisher p of 0.0086 (derived). Both remain above 0.0015. The finding therefore does not depend on which of the two denominators is used. It does depend on the counts themselves: a p-value below 0.0015 would require a different count in one of the arms.

For the percentage observations, the counterfactual is the denominator that would reproduce each printed percentage. Opioid use implies about 82 and 173 patients per arm, and emergency department visits imply about 853 and 1,000 (derived). Because the two arms imply different denominators for the same row, a single stated matched size cannot reproduce both percentages. The mismatch is therefore a property of the printed values and not a single transcription error.

The printed risk ratios are sensitive to the counts used. The printed emergency department ratio of 0.894 would require counts closer to the percentages than to the printed counts, which is the same pattern noted above.

## Falsification Checks & Alternative Explanations

The required falsification fields were completed for each check. For the decision check (chk-1), the model field records that no adjusted regression is printed for the three-year outcomes and that the test is applied to the matched counts. The tailedness field records that the decision remains above the threshold under two-sided and one-sided tests (derived p-values above). The methods quote is the Fisher and chi-square sentence quoted above. The percentage comparisons were not scored. TriNetX outcome analyses commonly compute each outcome's risk among patients eligible for that outcome, for example after excluding those with the outcome before the index window, which gives each row and arm its own denominator. The paper does not state its denominators, so this benign explanation for the percentage mismatches cannot be excluded. It does not affect the nonunion decision, which fails at the 0.0015 threshold under both the matched size and the percentage-implied denominators, and under the printed risk ratio interval.

Alternative explanations were considered. One is that the matched counts are rounded or obfuscated by the TriNetX platform, which the footnote on counts of 10 or fewer suggests may occur. This could change individual counts by small amounts, but it would not turn a p-value of 0.009 into one below 0.0015 for counts this size, and the percentage mismatches are too large for rounding of counts to explain. A second is that a different denominator is used for each outcome, which the paper does not state and which would explain the percentages but not the printed p-value for nonunion. A third is that the printed P value is a typographical error. The audit cannot distinguish these readings from the printed text, so the findings are reported as inconsistencies and are not interpreted as intent.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one scored check (the three-year nonunion significance decision), based on the printed values only, and was reviewed by a second reviewer, who removed the percentage comparisons from the scored checks. The supplementary tables and the appendix of baseline comparisons were not in the cached source, so the outcome denominators and the matching quality could not be checked. The TriNetX query, the code lists and the exclusion criteria were not re-executed.

The finding and observations concern internal consistency of the printed numbers. They do not assess the causal interpretation, the choice of outcomes, the matching covariates, or the reported mechanisms. The discussion's statement that nonunion carries "more than twice the risk" rests on the printed ratio 2.308, which is consistent with its printed interval, but the decision that the association is significant at the paper's own threshold is the part this audit could not reproduce.

Two text-level issues were noted without being counted. The six-month wound dehiscence sentence gives "3.20% vs P = .004" without the control percentage, which is printed in Table 2 as 2.00%. The discussion gives the reoperation ratio as 2.168, while the printed counts give 2.160 (derived).
