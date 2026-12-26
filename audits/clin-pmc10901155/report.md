# Audit Report: How introduction of automated insulin delivery systems may influence psychosocial outcomes in adults with type 1 diabetes: Findings from the first investigation with the Omnipod® 5 System.

- Work ID: `clin-pmc10901155`
- Track: `clinical-trials`
- DOI: `10.1016/j.diabres.2022.109998`
- PMCID: `PMC10901155`
- Journal: Diabetes research and clinical practice

## Target Work & Canonical Source Anchors

The target is a single-arm, multicentre prospective study of a tubeless automated insulin delivery system in 115 adults with type 1 diabetes, reporting psychosocial questionnaires before and after 3 months of use. Its analysable content is the printed text, Table 1 (baseline characteristics, n = 115), Table 2 (questionnaire scores at baseline and 3 months), Table 3 (free-text response categories, n = 114 and 115) and Table 4 (regression coefficients). The canonical source is the PubMed Central JATS XML for PMC10901155, cached with the digest recorded in the source snapshot. The ClinicalTrials.gov record cited in the paper (NCT04196140) was retrieved for the snapshot. No registry comparison was run, because the paper describes its psychosocial outcomes as exploratory with no pre-specified primary or secondary outcome.

Printed values are quoted from the source. Derived values are sums, differences, quotients or rounded percentages that this report computes from printed values, and each is stated where it appears. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results state that "A total of 115 adult participants initiated use of the AID system in the trial ( Table 1 )". They also state that "Different types of standard therapy used by the participants included tubeless pump (n = 62, 53.9 %), MDI (n = 18, 15.7 %), or tubed pump (n = 35, 30.4 %)", and that 98 percent had previous CGM use and "Ninety-seven percent (n = 111) of participants completed the full study". The Methods state that "Four participants withdrew or exited early from the study partway through the AID phase but still completed the follow-up questionnaires".

Table 1 prints the same baseline split as "Baseline standard therapy, MDI - no. (%) 18 (15.7)" and "Baseline standard therapy, pump - no. (%) 97 (84.3)", with the pump subtypes "Tubeless pump 62 (53.9)" and "Tubed pump 35 (30.4)". Table 3 prints response categories with counts and percentages, with the footnote "114 and 115 participants responded to these questions, respectively". The Methods state that "Data for all questionnaires were not normally distributed so the unadjusted Wilcoxon signed rank test was used", and that Cohen's d is "defined as the mean of the change divided by the standard deviation of the change". Table 2 footnote b gives the test as "Unadjusted two-sided Wilcoxon signed rank test".

## Deterministic Forensic Verification

Four contingency checks are sealed as passing. Check chk-1 tests the standard-therapy partition: MDI 18 and pump 97 sum to 115, and their printed percentages 15.7 and 84.3 reproduce against that denominator at one decimal. Check chk-2 tests the pump-type partition: tubeless 62 and tubed 35 sum to the 97 pump users, and their printed percentages 53.9 and 30.4 reproduce against 115 at one decimal. Check chk-3 tests the five printed likes categories (25, 18, 16, 15 and 11 of 114, printed as 22, 16, 14, 13 and 10 percent) against the footnote denominator. Check chk-4 tests the four printed dislikes categories (23, 22, 17 and 15 of 115, printed as 20, 19, 15 and 13 percent). All four pass, and the verdict is clean on the basis of these four substantive checks.

The remaining percentage rows were recomputed by hand for this report, not sealed. All 21 percentage rows of Table 1 and all nine rows of Table 3 reproduce exactly from their printed counts at their printed precision: 30 rows in total, none failing. The Table 1 race and ethnicity rows are not mutually exclusive according to the footnote, so they were not treated as a partition. The sums 104 + 5 + 2 + 1 + 3 = 115 are noted but not used as a check.

For the questionnaire table, the printed change column equals the follow-up mean minus the baseline mean at printed precision for all 16 scored rows. Two rows differ in the last printed digit only because each printed mean carries rounding error: negative social perceptions (1.28 minus 1.36 gives -0.08, against a printed -0.09) and PSQI total (5.27 minus 5.53 gives -0.26, against a printed -0.25). Both printed values lie inside the rounding bounds of their means. Cohen's d, defined in the Methods as mean change divided by the standard deviation of change, reproduces for all 16 rows at two decimals. For example, the overall T1-DDS change of -0.16 over an SD of 0.39 gives 0.41 under exact arithmetic, inside the rounding range of 0.39 to 0.43 that the printed mean and SD allow, against a printed 0.42. No kernel mode tests Cohen's d, so these agreements are reported here and not sealed.

The text's p-values were compared with Table 2. The printed values 0.0372, 0.0014, 0.0036, 0.0024 and 0.0743 are reported in the text as 0.04, 0.001, 0.004, 0.002 and 0.07, and each agrees with its printed value at the text's precision. The text's sample statements also reproduce: 111 completers plus 4 early withdrawals gives 115, 111 of 115 is 96.5 percent (printed 97), 113 of 115 is 98.3 percent (printed 98), and 54 of 115 is 47.0 percent. Rows not sealed because a kernel cannot test them are listed in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks each take the printed counts and test them against one denominator. The counterfactual for a failing row would be a printed percentage that differs from count divided by denominator by more than half a unit of its last printed digit. No row produced that outcome. For the standard-therapy partition, a different denominator (for example, the 114 used in Table 3) would give 15.8 percent for MDI and 85.1 percent for pump, which do not match the printed values, so the printed denominator of 115 is the one that fits. For the pump-type partition, the denominator of 97 would give 63.9 and 36.1 percent, which also do not match, so the 115 denominator is the one that fits the printed percentages.

The Wilcoxon p-values were tested for sensitivity to the test choice. The paper names the unadjusted two-sided Wilcoxon signed-rank test, so no alternative test is admissible under the paper's own method. The change of the printed means and SDs in Table 2 cannot reproduce a Wilcoxon p-value, because the statistic depends on the ranks of the paired differences, which are not printed.

## Falsification Checks & Alternative Explanations

For each sealed contingency check, the denominator was checked against the paper's statements. The 115-participant denominator is stated in the Results sentence that introduces Table 1, and the 114 and 115 denominators for Table 3 are stated in its footnote. The Table 1 counts are not stated to be mutually exclusive by any footnote, but the standard-therapy and pump-type rows are a partition by construction, and their totals add exactly, so the partition reading is the one consistent with the printed numbers.

The Methods state that "Missing data were minimal and imputation did not lead to meaningfully different results, therefore, only the results of the analysis without imputation are presented." The printed n values in Table 2 are 115 for most rows, 114 for some, 111 for WHO-5 and SUS, and 91 for the PSQI total. The PSQI n of 91 means 24 of 115 participants (20.9 percent) are absent from that row, which the text does not quantify. The statement that missing data were minimal therefore cannot be tested against the printed n values, and it is reported here as an unquantified qualifier, not a finding.

The text states the DTSQs baseline mean as 28.4 with SD 4.8. Table 2 prints the baseline DTSQs as a dash, so the text value has no table counterpart to test, and it is recorded as untested.

## Limitations & Scope of Verdict

The verdict covers the printed text and Tables 1 to 4. It does not cover the three supplementary files, which were not retrieved, or the per-participant questionnaire data, which the paper does not publish. The Wilcoxon p-values in Table 2 could not be recomputed, and the regression coefficients in Table 4 carry significance stars but no standard errors, t statistics or confidence intervals. The regression rows are therefore untested beyond the observation that the stars are present.

Four contingency checks are the substantive basis of the clean verdict, which is the minimum the verdict requires. They test counts and percentages only. The audit makes no statement about the adequacy of the design, the handling of the four withdrawals, or whether the improvements in psychosocial scores would persist beyond 3 months. The single-arm design and the exploratory status stated in the paper also limit what any reproduced figure can show.
