## Target Work & Canonical Source Anchors

This audit examines Larwin K and Larwin D (2011), "A Meta-Analysis Examining the Impact of Computer-Assisted Instruction on Postsecondary Statistics Education: 40 Years of Research," published in Journal of Research on Technology in Education (Vol. 43, No. 3, pp. 253 to 278; ERIC EJ918907; Crossref DOI 10.1080/15391523.2011.10782572). The canonical source pinned in source_snapshot.json is the 26-page archival ERIC full-text PDF (source_id pdf_educ-ej918907). Crossref lookup on 10.1080/15391523.2011.10782572 confirms zero retraction, correction, or update notices as of December 17, 2026.

## Audited Claims & Verbatim Quotes

Eighteen deterministic checks anchor directly to extracted PDF text across Pages 1, 10, 14, and 16:

1. Decade-period heterogeneity test (chk_01_q_period_comparison_nhst, nhst): Page 10 (journal p. 262) states: "An examination of the mean effect-size measure for the studies from 1969 through 1989 (d = 0.447) relative to the mean effect-size measure for studies from 1990 through 2010 (d = 0.596) indicates a significant change in effect-size measures (Q [218] = 8.713, p < 0.001)."

2. Table 2 (p. 266, PDF p. 14) versus Implications prose (p. 268, PDF p. 16) moderator effect sizes across Focus of CAI Use, Location of CAI Use, and Supplement or Replacement (chk_02 through chk_12, claim_consistency mode matched): Page 14 lists Focus of CAI Use ("Tutorial 32 1.670* Drill and Practice 39 0.478* Online Delivery 37 -0.156 Computation 37 0.514* Simulation 48 0.579* Enhanced Lecture 26 0.441*"), Supplement or Replacement ("Supplemental 154 0.795* Replacement 65 0.060"), and Location of CAI Use ("In Class 165 0.738* Online Delivery 44 0.033 Homework 5 0.011 In Class and Homework 5 0.370"). Page 16 reports conflicting values for eleven of those twelve categories: Tutorial (d = 0.849), Computation (d = 0.525), Simulation (d = 0.461), Drill and Practice (d = 0.361), Enhanced Lecture (d = 0.372), Online Focus (d = -0.035), Online Location (d = 0.052), Homework (d = 0.066), In-Class Location (d = 0.509), In-Class and Homework (d = 0.379), and Supplemental (d = 0.539).

3. Clean baselines (chk_clean_01 through chk_clean_06): Overall heterogeneity Q(218) = 3539.70, p < 0.001 on Page 10 (nhst); four Table 2 moderator effect-size counts on Page 14 summing to exact N = 219 (Year of Study [6, 7, 36, 75, 95], Focus of CAI Use [32, 39, 37, 37, 48, 26], Location of CAI Use [165, 44, 5, 5], Course Delivery [183, 34, 2]); and Replacement effect size matching identically between Table 2 (0.060) and Page 16 (0.06).

## Deterministic Forensic Verification

![Audit Mechanism Diagram](diagrams/mechanism.svg)

Under the printed chi-square parameters chi2(218) = 8.713, exact recalculation yields p = 1.000 (interval [1.0, 1.0]), reversing the printed p < 0.001 threshold and producing DECISION_P_MISMATCH.

Across the twelve moderator categories discussed on Page 16, eleven paired comparisons return CLAIM_CONSISTENCY_MISMATCH because Table 2 (p. 266) and Page 16 text (p. 268) give non-overlapping effect sizes for identical categories without any second estimation model disclosed. The largest gap occurs for Tutorial CAI (1.670 in Table 2 versus 0.849 in prose, diff = 0.821), followed by Supplemental CAI (0.795 vs. 0.539) and In-Class Location (0.738 vs. 0.509). In Focus of CAI Use, the text also reverses the ordinal rank between Simulation and Computation (0.579 vs. 0.514 in Table 2 against 0.461 vs. 0.525 on Page 16). Meanwhile, all seven remaining moderator groups discussed on Pages 16 to 18 (Year of Study, Course Delivery, Duration, Discipline, Level of Statistics Class, Number of Instructors, Outcome Measures, and Sample Size) match Table 2 to three decimals.

Additional arithmetic checks outside the fixed kernel modes are recorded in examination_inventory:

- All 70 rows of Table 1 (pp. 264 to 265) match the 70 asterisked references (pp. 274 to 278) and sum to exactly 219 effect sizes, and all 15 Table 2 moderator partitions sum to 219 with all 13 starred Q-tests below p = 0.006 (chi2(k - 1)) and both unstarred Q-tests non-significant (p = 0.443 and p = 0.549).
- Page 1 and Page 10 interpret grand mean d = 0.566 as the 73rd percentile, whereas the standard normal CDF Phi(0.566) equals 0.7143 (71st percentile; 73rd requires d = 0.613).
- Page 7 reports 44 studies (20.1%, i.e., 44 / 219) did not show a positive impact, whereas Page 10 reports 168 positive (76.7%) and 51 negative effect sizes (23.3%, i.e., 51 / 219). Page 10 reports 98 of 219 effect sizes >= 0.50 as 44.9% (exact 98 / 219 = 44.75%), and Page 18 reports n = 41 of 52 multiple-instructor measures as 72% (exact 41 / 52 = 78.85%).
- Page 9 states that after removing Hilton and Christensen (2002, N = 5,603), the 70 study sample sizes ranged from 16 to 480 (M = 90.70, SD = 83.61), which gives 70 * 90.70 = 6,349 (or upper bound 70 * 480 = 33,600; 219 * 90.70 = 19,863) relative to n = 40,125 reported in the Abstract and Discussion.

## Counterfactual Mechanism & Sensitivity Analysis

For Q[218] = 8.713, replacing the erroneous total degree of freedom df = 218 with the two-period contrast df = k - 1 = 1 changes recomputed p from 1.000 to 0.003159 (interval [0.003159, 0.003160]). While significant at alpha = 0.05, p = 0.00316 remains above the reported p < 0.001 cutoff.

On Page 16, eleven moderator means for Focus, Location, and Supplemental CAI reflect smaller values (0.849, 0.525, 0.461, 0.361, 0.372, -0.035, 0.052, 0.066, 0.509, 0.379, 0.539) than those printed in Table 2 (p. 266), whereas Replacement (0.060 vs. 0.06) and all other Page 16 to 18 subsections match Table 2 exactly. Because overall d = 0.566 (95% CI 0.437 to 0.694), Q(218) = 3539.70, and the qualitative advantage of Tutorial and Supplemental face-to-face CAI over standalone Online delivery hold across both sets of numbers, the findings do not overturn the article's main headline conclusion (headline_finding_impact: does_not_affect_headline).

## Falsification Checks & Alternative Explanations

Rounding intervals were checked for every reported threshold. For Q(1) = 8.713, [8.7125, 8.7135] yields p in [0.003159, 0.003160], staying strictly above 0.001. For Table 2 vs. Page 16, every mismatched pair exceeds combined three-decimal rounding tolerance (min diff = 0.009 > 0.001). An alternative random-effects versus fixed-effects model split cannot explain Page 16 without disclosure because Table 2's adjacent moderators (Year, Course Delivery, Duration, Discipline, Instructors, Outcomes, Sample Size) match Page 16 to three decimals and the text cites no secondary estimator. No claim of author intent is made; the divergence between Table 2 and Page 16 prose is consistent with un-updated draft text alongside a revised Table 2.

## Limitations & Scope of Verdict

Because Table 1 reports only per-study effect-size ranges and counts without individual effect sizes or study variances, neither the grand mean d = 0.566 nor individual moderator weighted means could be re-estimated from study-level inputs. All deterministic findings rest strictly on internal numerical and cross-section checks in the published 26-page PDF.

## License & AI-Assistance Disclosure

This audit report is released under CC0-1.0, and accompanying verification schemas and tooling in this repository are licensed under Apache-2.0. Extraction, deterministic recalculation, and report drafting were assisted by antigravity-hourly, with every quoted string, page citation, and statistic verified deterministically against pdf_educ-ej918907.pdf.
