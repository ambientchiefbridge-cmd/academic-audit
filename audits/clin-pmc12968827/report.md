# Audit Report: Effect of Cyclosporine Ophthalmic Solution 0.09% on Signs and Symptoms of Dry Eye Disease in Patients Inadequately Controlled on Cyclosporine Ophthalmic Emulsion 0.05%: Results from a Single-Arm, Open-Label, Phase 4 Study.

- Work ID: `clin-pmc12968827`
- Track: `clinical-trials`
- DOI: `10.2147/opth.s583071`
- PMCID: `PMC12968827`
- Journal: Clinical ophthalmology (Auckland, N.Z.)

## Target Work & Canonical Source Anchors

The audited article reports a Phase 4, multicentre, single-arm, open-label study of cyclosporine ophthalmic solution 0.09% (CsA 0.09%) in adults with dry eye disease who were inadequately controlled on cyclosporine ophthalmic emulsion 0.05% (CsA 0.05%). Patients used one drop in each eye twice daily for 12 weeks. The intent-to-treat (ITT) population is 124 patients with a mean age of 65.6 years, and the safety population is 134 patients. The primary efficacy endpoints are the mean changes from baseline in total corneal fluorescein staining (CFS) and in the modified Symptom Assessment iN Dry Eye (mSANDE) score at Week 12.

Two canonical sources were used. The first is the PMC JATS XML record for PMC12968827 (source `pmc_pmc12968827`, SHA-256 `ab17d0766e9d3f3b26254e065fcab36c92722aa6ceadc38f2818dba01348c951`). The second is the ClinicalTrials.gov record NCT04357795 (source `ctgov_nct04357795`, SHA-256 `f81a6df6ecba64703b3ea0051a09b3fa3e480fe3b49c5c209b78c8b0b8aa01ad`), retrieved on 2027-01-02. The article lists no supplementary tables. The participant-level dataset was not downloaded, and the per-visit patient counts behind the change-from-baseline values are not printed in the article.

## Audited Claims & Verbatim Quotes

The claims audited were the printed counts and percentages in Table 1 (demographics) and Table 3 (adverse events), the mean and SD values in Table 2, the Results text that restates those values, and the abstract and plain-language summary counts. The central quote used as evidence for the sealed discrepancy is the Results sentence "reaching a value of 3.0 (3.30) points by Week 12", which is set against the Table 2 row "Conjunctival staining score 6.09 (4.03) 4.53 (3.41) 3.61 (3.27) 3.15 (2.92)".

The abstract counts were compared with the tables. The ITT population of 124 equals the Table 1 N, the mean age of 65.6 matches Table 1, and the preference figure of 69.4% equals 86 of 124 patients who preferred CsA 0.09% (86 / 124 = 69.35%, printed 69.4%). The safety population of 134 equals the Table 3 N. The registry enrollment count of 135 (actual) is reported in the registry record, and the registry posted participant flow starts with 134, which agrees with the paper's safety population. The one-patient difference from the enrollment count is not explained in the article.

## Deterministic Forensic Verification

Every printed percentage in Tables 1 and 3 was recomputed on its printed denominator. Table 1 has 13 percentage cells, all of which reproduce to the printed decimal on N = 124, and its sex and race and ethnicity blocks each sum to 124. Table 3 has 9 percentage cells on denominators of 134 patients and 84 adverse events, and all reproduce; the severity counts sum to 84. The text percentages (69.4%, 21.8% and 8.9% of preferences, and 42.9% of adverse events related to treatment) also reproduce on 124 and 84.

Counted by the script after the last change: 22 table percentage cells were recomputed. Of these, 22 pass and none fail. Table 2 was checked for internal consistency: for each visit, the OU mean of total CFS and tear osmolarity equals the average of the OD and OS means within the printed rounding, with the week-12 CFS OU value of 2.70 resulting from 2.705 (an exact midpoint within rounding). Two matched comparisons between the Results text and Table 2 failed and are sealed. Both concern the Week 12 total conjunctival staining score: the text gives a mean of 3.0 and an SD of 3.30, whereas Table 2 prints 3.15 and 2.92. Sealed checks: 2.

The registered primary outcomes (total CFS and mSANDE at Week 12) and the registered secondary outcomes (conjunctival staining, central CFS, tear osmolarity, artificial tear frequency, Schirmer test, and treatment preference) match the article's endpoints by name and timeframe. A structured value comparison against the registry is not sealed, because the registry posts its change scores on 125 participants for most outcomes and the paper's ITT population is 124. The total CFS change (-3.1), central CFS change (-0.5), right-eye osmolarity change (-4.0) and artificial tear change (-1.5) agree with the text. Two do not. The paper gives a maximal mSANDE change of 29.5 (26.38) by Week 12, and the registry posts -29.14 (26.220) on 125 participants. The paper gives a left-eye tear osmolarity fall of 1.7 (18.54), and the registry posts -11.7 (18.54) on 125 participants, with the same SD and P value (0.3447); the Table 2 means support the paper's value. The registry's posted conjunctival result is a mean change from baseline of -2.35 (SD 2.918) for 124 participants, which is a different statistic from the article's Table 2 means, so the two sources cannot be compared as matched quantities.

Several Results-text changes from baseline were compared with the printed Table 2 means and are not sealed. The largest gap is in a coprimary measure at a secondary time point. The Results text gives a Week 4 reduction in total CFS (OU) of 2.8 (SD 2.70) points, while the printed Table 2 means differ by 1.73 (5.71 - 3.98). The Week 8 means differ by 2.80 (5.71 - 2.91). The Week 12 text value of 3.1 compares with a difference of 3.01. The article states that missing data were not imputed and prints no per-visit patient count, so a mean change need not equal the difference of the printed means. The text reports tear osmolarity falls of 4.0 (OD), 1.7 (OS) and 2.8 (OU), artificial tear use falling by 1.5 applications per day, and a central CFS fall of 0.5. The printed differences are 3.9, 1.3, 2.6, 1.8 and 0.5. The central CFS value agrees, and the OD value lies within the rounding of the printed means. The OS, OU and artificial-tear values differ from the printed differences by more than the rounding bounds, but without per-visit counts they cannot be shown to be a deterministic discrepancy, so they are listed as inconclusive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the mean, the text's 3.0 at one decimal covers the interval 2.95 to 3.05, and the table's 3.15 at two decimals covers 3.145 to 3.155. These intervals do not overlap, so no rounding of either printed value can reconcile them. The difference is 0.15 points, against a tolerance of 0.055 from the two half-units. The text's baseline of 6.1 agrees with the table's 6.09 on the same row, so the two sources share a baseline basis, and only the Week 12 value differs.

For the SD, the text's 3.30 covers 3.295 to 3.305 and the table's 2.92 covers 2.915 to 2.925. The gap is 0.38, against a tolerance of 0.01. No printed SD on the row equals 3.30: the baseline SD is 4.03, the Week 4 SD 3.41, the Week 8 SD 3.27, and the Week 12 SD 2.92.

Derived quantities: the printed baseline and Week 12 means imply a reduction of 2.94 points (6.09 - 3.15). The text's figures imply a reduction of 3.1 points (6.1 - 3.0). The text therefore describes a larger reduction than the table, although both describe a decrease, and both show significance at the level reported for the secondary endpoints.

## Falsification Checks & Alternative Explanations

Alternative time point. The text sentence refers to Week 12. The Week 8 value on the same row is 3.61 (SD 3.27), which does not match the text value of 3.0 or the text SD of 3.30, so the text is not describing Week 8.

Alternative population. Table 2 carries the ITT note. The article prints no completer or per-visit count for this row, and the text names no subset. A different population cannot be supported from the source.

Alternative statistic. Both the text and the table describe the same absolute Week 12 score (not a change from baseline), so the endpoint is like for like. The registry's posted result is a change from baseline and is not used to resolve the sealed discrepancy.

Rounding. The two half-unit bounds are added together in the matched rule. The mean gap (0.15) and the SD gap (0.38) both exceed the combined bounds, so rounding does not explain either.

Not sealed: the Week 4 and Week 12 total CFS, tear-osmolarity, artificial-tear and central-CFS change values. The article states that missing data were not imputed and gives no per-visit counts, so the difference of the printed means is not the change the text reports. These values are listed as inconclusive, not as findings.

Not sealed: the registry enrollment count of 135 against 134 analysed. The article does not state its enrollment, and the one-patient difference is not an inconsistency between two printed statements of the same population.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because two matched comparisons between the Results text and Table 2 fail for the Week 12 total conjunctival staining score. Both discrepancies concern one secondary endpoint. They do not affect the coprimary endpoints, the direction of the reported results, or the safety tables, so the headline impact is stated as not affecting the headline.

The audit covers the article's main text and tables, and the cached ClinicalTrials.gov record. No supplementary tables are listed. The figures (Figure 1 study design, Figure 6 secondary endpoints, Figure 7 preference) were not tested as images. The article's P values for the primary endpoints are printed without test statistics or per-visit counts, so they cannot be recomputed.

The audit does not test the design, the choice of a single-arm open-label comparison, or the clinical interpretation in the Discussion. The registry's posted result for the conjunctival endpoint is a change from baseline and uses a different population count, so it is reported but not used to decide which printed value is correct.
