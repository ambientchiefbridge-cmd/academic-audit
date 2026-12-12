# Audit Report: Levels of Nature and Stress Response.

- Work ID: `psyc-pmc5981243`
- Track: `psych-behavior`
- DOI: `10.3390/bs8050049`
- PMCID: `PMC5981243`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc5981243` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5981243&retmode=xml` (SHA-256: `83cfc83298e6db3cae5ed013a187645aac4b7f8c809bab2cc37d94e0cac91db1`)

The target is a 2018 field study of three visit settings: Site A (natural), Site B (municipal park) and Site C (built, indoor exercise facility). Participants gave saliva samples before and after a visit, and completed a psychological stress questionnaire (PSQ) measuring demands, worries, tension and joy. Table 1 reports 105 recruited subjects. Table 2 (cortisol) reports n = 98, Table 3 (amylase) reports n = 104, and Tables 4 to 7 report n = 101 for the questionnaire subscales. The canonical source is the PMC JATS XML pinned in `source_snapshot.json`. The paper states that the study should be considered exploratory because of its sample size. Every number in this report is either printed in the paper or derived by the auditor from printed values. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Claim A (Results, printed). The pre-test cortisol comparison across sites is reported as "F(2,101) = 0.67, p = 0.51", and Table 2 is titled with "(n = 98)".

Claim B (Results, printed). The between-site comparison of cortisol change is reported as "F(2,95) = 1.86, p = 0.16".

Claim C (Results and Table 3, printed). The pre-test amylase comparison is reported as "F(2,101) = 2.33, p = 0.10", and Table 3 is titled with "(n = 104)". The change comparison is reported as "F(2,101) = 3.36, p < 0.05", with 0.04 in the table.

Claim D (Table 1, printed). Male and female counts by site are printed as "Male 18 19 26" and "Female 17 16 9". Visit frequency counts are printed as "30 17 31" and "5 18 4". The table title gives n = 105.

## Deterministic Forensic Verification

Six checks were run. Four are `nhst` checks on the F tests stated in the text, and two are `contingency` checks on the Table 1 counts.

Check 1 (`nhst`, pre-test cortisol). Stat 0.67 with df (2, 101) and printed p 0.51. The recomputed p is 0.5140 (derived), which rounds to the printed value. Result: REPRODUCED_CLEAN. The analysed sample for this test is not stated, so no sample size was passed to the kernel. As an uncounted observation, the n = 98 printed in the Table 2 title would imply df2 = 98 - 3 = 95 (derived), a difference of 6 from the printed label; because the pre-test sample can legitimately be larger than the paired sample in Table 2, this was not recorded as a defect.

Check 2 (`nhst`, cortisol change). Stat 1.86 with df (2, 95) and printed p 0.16. The recomputed p is 0.1613 (derived), and the stated n = 98 gives df2 = 95, which matches. Result: REPRODUCED_CLEAN.

Check 3 (`nhst`, pre-test amylase). Stat 2.33 with df (2, 101) and printed p 0.10. The recomputed p is 0.1025 (derived), and the stated n = 104 gives df2 = 101, which matches. Result: REPRODUCED_CLEAN.

Check 4 (`nhst`, amylase change). Stat 3.36 with df (2, 101) and printed p 0.04. The recomputed p is 0.0387 (derived), which is below 0.05, consistent with the text. Result: REPRODUCED_CLEAN.

Check 5 (`contingency`, gender by site). Column sums are 35, 35 and 35 (derived), each equal to the site sample size. Row totals are 63 male and 42 female (derived), summing to 105 (derived), equal to the printed n = 105. Result: REPRODUCED_CLEAN.

Check 6 (`contingency`, visit frequency by site). Column sums are 35, 35 and 35 (derived). Row totals are 78 and 27 (derived), summing to 105 (derived). Result: REPRODUCED_CLEAN.

Reconstruction from summary statistics (derived, not counted as kernel checks). Each one-way ANOVA F in Tables 2 to 7 was recomputed from the printed group means, standard deviations and site sizes, and the rounding range was computed by varying each printed mean and SD by 0.005. Every printed F lies inside its rounding range. The cortisol pre-test F of 0.67 reconstructs to 0.617 (derived) with a range of 0.459 to 0.803, computed at n = 98. The amylase change F of 3.36 reconstructs to 3.552 (derived) with a range of 3.063 to 4.098, computed at n = 104. The F values are therefore compatible with the table sample sizes, and the df label in the text for the cortisol pre-test is the element that does not match.

Discrepancy observed but not counted. The effect sizes printed for the amylase change comparison in Table 3 are eta-squared 0.04 and omega-squared 0.03. From F = 3.36 with df (2, 101), eta-squared is 0.0624 (derived; range 0.0623 to 0.0625) and omega-squared is 0.0434 (derived). The Table 3 baseline omega-squared of 0.03 corresponds to 0.0249 (derived), which rounds to 0.02. No kernel verdict covers effect sizes, so these were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path for the cortisol pre-test check: printed F and df, then the recomputed p value, then the comparison with the stated sample size. For Check 1, the printed p is insensitive to the df label. At F = 0.67 the p value is 0.5141 with df2 = 95 and 0.5140 with df2 = 101 (derived). Varying F across its printed rounding interval of 0.665 to 0.675 moves the p value from 0.5167 to 0.5116 (derived) at df2 = 95. The printed p of 0.51 is therefore consistent under either df, and the only open question is the df label relative to the Table 2 n.

Two counterfactuals are consistent with the printed values. If the pre-test ANOVA used the 98 participants of Table 2, the printed df should read 95. If it used the 104 participants that the amylase ANOVA and Table 3 imply, the printed df of 101 is correct, and the Table 2 n of 98 describes a different subset. The paper does not state which subset was used, so this report does not assign a cause.

No counterfactual value is asserted for the effect sizes in Table 3.

## Falsification Checks & Alternative Explanations

The df observation for Check 1 was examined against the text. The text that the text describes a one-way ANOVA with no stated covariate or adjustment. The methods quote is the sentence describing the pre-test cortisol ANOVA. The exclusion search covered the Methods, Results and table footnotes. It found the recruitment total of 105 and an eligibility rule for cortisol sampling, under which only respondents arriving after 3:00 p.m. and without food within two hours were tested. That rule is a plausible reason for a cortisol subset, but it does not by itself yield a df of 101, which implies 104 participants. No sentence reconciles the three sample sizes (105, 98 and 104) with the df values in the text.

Alternative explanations considered. First, the pre-test ANOVA may have used all participants with a pre-test cortisol value, while Table 2 reports the subset with paired pre and post values. Second, the df label may be a typographical error for 95. Third, the eligibility rule may define a sample that differs from the one used for the ANOVA. The printed F value reproduces from the Table 2 summary statistics at n = 98, with df2 = 95. That is evidence that the F value was computed on the Table 2 sample, which points to the df label as the element that differs, but it does not exclude a 104-participant sample for the ANOVA if the F value was computed from other data. The paper does not distinguish these explanations. Because a subset or eligibility explanation and a typographical slip are both benign and plausible, the df label is reported as an observation and not as a finding.

The other three F tests and the two count tables have no df inconsistency, and their falsification fields are limited to the methods quotes recorded in proof.json.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN. The clean checks cover all four F tests stated in the text, recomputed at their printed degrees of freedom, and the two Table 1 count distributions. The df label of the pre-test cortisol ANOVA relative to the Table 2 n is an uncounted observation. The Table 2 to 7 ANOVA values were checked only by summary-statistic reconstruction, which is not a kernel verdict. Not covered are the within-group paired t tests, the Scheffe post hoc analysis, the PSQ scale scores, the assay procedures and the effect sizes discussed above. The raw data were not available. The verdict states only what the printed numbers permit, and it does not evaluate measurement validity, the choice of comparison sites or the interpretation of the stress outcomes.
