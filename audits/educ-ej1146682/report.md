# Audit Report: The Bridge Course Design: Formative Assessment and Student-Centered Learning in Cross-Course Classrooms

- Work ID: `educ-ej1146682`
- Track: `education-policy`
- DOI: not printed in the retrieved PDF
- PMCID: not applicable
- Journal: International Journal for the Scholarship of Teaching and Learning

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1146682` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1146682.pdf` (SHA-256: `02eefb81c513abaae0c9e04c2b453f39325e55fea105df643b249d9e804e3282`)

The target is a 2008 article by three authors describing the Bridge course design, in which assignments in two classes (a sociology summary class and a communication panel class) are linked. The authors compare survey responses from the two Bridge classes with responses from three control sections of the summary instructor's courses and one control section of the panel instructor's course. The retrieved PDF runs 19 pages and contains two tables and a term-paper comparison. The pre-screen found no count-percentage leads and no estimate-versus-interval leads. The article has no trial registration and no retraction or correction notice was found.

## Audited Claims & Verbatim Quotes

The sample description states: "The summary class (n = 19) consisted of 11 females and 7 males". The year-of-study split in the same paragraph is: "nearly equal split between seniors (n = 9) and juniors (n = 8)". For the panel class, the text states: "Data for the panel class (N = 55) was collected from 43 students for a response rate of 78%". The panel's year split is given as: "It was populated mainly with juniors (n = 33), some seniors (n = 8) and one freshman". The panel's peer-teaching comparison is reported as: "However, this difference was not significant, t = .85, df = 54, p = .36".

The comparison of panel collaboration is reported as "as revealed by a t-test, t = .90, df = 54, p = .37". The survey response rate for the summary class is given as "95%", in the paragraph that also reports the panel response rate.

One check was sealed: the panel peer-teaching t-test. It is listed with its verbatim source quote in proof.json.

## Deterministic Forensic Verification

Rows run: 9 printed p values were recomputed from their test statistics and df. One fails and is sealed (`nhst`). The other eight reproduce within rounding: the four summary-class F tests (24.65 at df 3 and 151, 14.00 at 3 and 166, 3.48 at 3 and 152, 4.07 at 3 and 156), the panel t tests for collaboration (.90), critical thinking (.70) and discourse (1.01) at df 54, and the term-paper t of 4.09 at df 13.

The peer-teaching check recomputes a two-sided p of 0.40 from t = 0.85 and df = 54. The printed p is .36. The recomputed p sits within a range of 0.396 to 0.402 when the printed t is allowed its rounding range of 0.845 to 0.855, so the mismatch is not explained by rounding of t. A one-sided test would give p = 0.20, which does not match .36 either. Reaching p = .36 under a two-sided test at df 54 would need a t of about 0.92.

Rows not sealed, with reasons. (1) Student counts. The summary-class gender counts sum to 18 and the year counts to 17, against a class of 19. The paper prints a 95% response rate for this class, and 18 of 19 is 94.7%, so the gender counts fit 18 respondents. The year counts are one below that, and the paper does not say that the two groups cover every student or that every respondent answered the item. The panel year counts are 33, 8 and "one" (printed as a word), or 42 of 43 respondents, and the same applies. The panel gender counts (31 + 12) sum to 43. (2) Panel critical-thinking survey, t = .70. The equal-variance t recomputed from the rounded Table 2 means (20.2 and 21.0) and SDs (5.2 and 3.32) with 43 and 13 students is 0.52 in size, with a rounding range of 0.45 to 0.59. The unequal-variance (Welch) t is 0.66, with a range of 0.57 to 0.75 that includes .70. The text says only "a t-test", so the printed value can be explained. (3) Sample sizes behind the summary-class F tests. Their error df (151, 152, 156, 166) imply 155 to 170 responses, which differ from the printed class sizes (19, 30, 31 and 93, totaling 173). Which responses were counted is not stated, so the df cannot be tested. Not sealed. (4) Table 2 cell sizes for the control groups are not printed, so the omnibus comparisons cannot be rebuilt.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the peer-teaching check, the printed p of .36 would reproduce at a t of about 0.92 under the same two-sided test. The printed t of 0.85 does reproduce from the Table 2 panel means and SDs (pooled t 0.85 from means 10.6 and 9.5, SDs 4.2 and 3.6, group sizes 43 and 13), so the t statistic is consistent and the p-value is the element that does not match.

The unequal-variance (Welch) version of the same comparison gives t of about 0.93, df of about 23 and p of about 0.36 (derived from the Table 2 values). The printed p may therefore come from that version while the printed t and df come from the equal-variance version. The paper does not say so, and the three printed values do not fit together as they stand.

The effect on the reported conclusions is small. The peer-teaching result is non-significant under both p values (.36 printed, .40 recomputed). The headline claims about the summary class rest on the omnibus tests and the Table 2 comparisons, which are not sealed because their error df and control sizes cannot be rebuilt from the printed text.

## Falsification Checks & Alternative Explanations

For the peer-teaching t-test, the comparison is a two-group mean comparison with df 54, which equals 43 + 13 - 2, so the df fits a pooled two-sample test with the printed group sizes. The text reports no covariate or adjustment, so a model change is not an alternative explanation. The p-value mismatch is not explained by tailedness, since neither tail gives .36.

An unequal-variance test would explain the printed p alone, but it would have a df of about 23 and a t of about 0.93, and the paper prints df = 54 and t = .85. The mismatch among the printed values remains.

The student counts that fall short of the class size are not treated as discrepancies, because the printed response rate accounts for one missing student and the paper does not describe the year groups as complete.

## Limitations & Scope of Verdict

The verdict covers the printed text, the two tables, and the statistics the article reports in its prose. It does not cover the survey instrument (referenced as footnote 1), the open-ended responses, or any raw data, none of which were available. The control-group sizes for the summary class are not fully printed, so the omnibus ANOVA results could not be rebuilt. The term-paper comparison and the panel survey comparisons were checked only against the printed values. The sealed finding is one p-value mismatch. It does not reverse a reported direction of effect, and the audit makes no claim about the validity of the design.
