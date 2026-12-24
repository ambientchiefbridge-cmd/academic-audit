# Audit Report: Rapid and sustained symptom reduction following psilocybin treatment for anxiety and depression in patients with life-threatening cancer: a randomized controlled trial.

- Work ID: `clin-pmc5367551`
- Track: `clinical-trials`
- DOI: `10.1177/0269881116675512`
- PMCID: `PMC5367551`
- Journal: Journal of psychopharmacology (Oxford, England)

## Target Work & Canonical Source Anchors

- `pmc_pmc5367551` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5367551&retmode=xml` (SHA-256: `301aebf7329f89beedb30156eaf45cf4bd9960ecff36726ce719f14d39028ca8`)
- `ctgov_nct00957359` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00957359` (SHA-256: `c1c666ba9453803dc30116923dcb82fd7e81eda05bca4bf608f77dcf1366f95d`)

The paper reports a double-blind, placebo-controlled crossover trial in which 29 patients were randomized to single-dose psilocybin (0.3 mg/kg) or niacin, with 14 in the psilocybin-first sequence and 15 in the niacin-first sequence (Table 1, printed). The Methods state that data were collected from 18 February 2009 to 22 October 2014 and that analysis ran from 3 November 2014 to 11 December 2015. The JATS record gives a published date of 2016-11-30. The registry record for the same identifier shows a study start of 2009-02 (month precision), an enrollment of 29 (ACTUAL), and a first submission date of 2009-08-11.

## Audited Claims & Verbatim Quotes

Claim 1 (Results, printed F-tests on change scores across the two sequence groups, df printed as 1 and 26): "BDI: F (1,26) =1.88, P =0.18", "HADS A: F (1,26) =2.59, P =0.12", "HADS D: F (1,26) =0.90, P =0.35", "HADS T: F (1,26) =2.63, P =0.12", "STAI S: F (1,26) =1.10, P =0.30", "STAI T: F (1,26) =0.58, P =0.45".

Claim 2 (Methods, test used): the change scores were compared "with one-way analysis of variance (ANOVA)".

Claim 3 (Results, primary outcomes): "For each of the six primary outcome measures (HADS T, HADS A, HADS D, BDI, STAI S, STAI T)".

Claim 4 (registry record, primary outcomes, current version): the `primaryOutcomes` list begins with "HADS Anxiety" and also contains "HADS Depression", "STAI State" and "STAI Trait" entries. No entry in the record contains the strings "BDI" or "Beck".

Claim 5 (registry record, dates): `"studyFirstSubmitDate": "2009-08-11"`. Methods: "Data were collected from 18 February 2009 to 22 October 2014".

## Deterministic Forensic Verification

Rows run and sealed:

- Six `nhst` F-tests (F(1,26), two-sided, df printed). Run and sealed. Each was run at the printed precision: `p_decimals` 2 and `stat_decimals` 2. Results: BDI F=1.88 recomputes to p=0.18205 (printed 0.18); HADS A F=2.59 to 0.11962 (printed 0.12); HADS D F=0.90 to 0.35152 (printed 0.35); HADS T F=2.63 to 0.11693 (printed 0.12); STAI S F=1.10 to 0.30392 (printed 0.30); STAI T F=0.58 to 0.45317 (printed 0.45). All six are REPRODUCED_CLEAN. The recomputed values are derived; the F statistics, p values and df are printed.
- Note on the precheck tool: `desk.py precheck` sets `p_decimals` to `len(p_string) - 1`, which yields 3 for a two-decimal value such as "0.18". At that precision BDI, HADS T and STAI T were flagged MINOR_NHST_DRIFT. At the printed two-decimal precision the half-unit tolerance is 0.005, and all three recomputed values fall inside it. The sealed checks use the printed precision, so the precheck flags are not sealed as findings.
- Six `nhst` Spearman correlations (r with printed P). Run; none sealed. The sample size for these correlations is not printed. With N=29 (df=27) as a derived binding, five rows reproduce at two decimals (HADS T 0.0365, HADS D 0.1138, BDI 0.0070, STAI S 0.0233, STAI T 0.0365). The HADS A row (r=0.36, printed P=0.07) recomputes to 0.0551 at N=29, 0.0599 at N=28 and 0.0651 at N=27. Whether the printed value reproduces depends on the unstated sample size and on the Spearman rank method, which the kernel does not model. Those values are derived. The row is therefore not sealed.
- One `registry_diff` check against the current ClinicalTrials.gov record. Run and sealed as REGISTERED_ENDPOINT_DIVERGENCE with two divergences: `primary_outcome_switch` (BDI has no token overlap with any registered primary outcome, so the minimum overlap is 0) and `retrospective_registration` (191 days from the month-level start of 2009-02 to the first submission; 174 days from the paper's stated collection start of 18 February 2009, which I computed directly).
- Registry enrollment: the current record shows 29, which matches the paper's analyzed N of 29. No divergence.
- One `contingency` check on the Table 1 employment block. Run and sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY. Full-time employed prints 6 and 5 with a total of 12 (the sum is 11), and unemployed prints 2 and 1 with a total of 2 (the sum is 3). The other five employment rows add up. The group columns sum to 14 and 15 and the total column to 29, so the two misses offset. The printed percentages 41% and 7% match the printed totals 12 and 2, not the sums. This is a two-cell table discrepancy and does not touch any outcome.
- All other Table 1 count rows. Checked by hand: every row adds up across the groups and every printed percentage reproduces from 14, 15 or 29.

Rerun under benign alternatives for the sealed registry check: dropping HADS T as a derived composite of HADS A and HADS D leaves the BDI divergence in place. Dropping both BDI and HADS T clears `primary_outcome_switch` but leaves the retrospective-registration divergence.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the BDI primary outcome were listed in the current registry record, the `primary_outcome_switch` divergence would clear. The retrospective-registration divergence depends only on the dates and would remain under any printed interpretation (191 days or 174 days, both above the 90-day threshold). The F-test rows are not sensitive to the registry question. Their verdicts depend only on the printed F statistic, df and p at two decimals. The half-unit tolerance for p is 0.005, and for F it is 0.005 at two decimals; the kernel's propagated p-interval is printed in each check's output.

Pre-publication registry snapshots (a manual reading of archived pages, not a kernel check) are described under Falsification below. They are not used in the sealed check.

## Falsification Checks & Alternative Explanations

- Amendment disclosure. I searched the paper text for "amend", "protocol", and "registr". The only registration statement is "Trial Registration: ClinicalTrials.gov Identifier: NCT00957359". The paper does not disclose a change to the primary outcome set or to the registration timing. The registry record does not show amendment history in the cached copy.
- BDI as a benign alternative. The current record contains no "BDI" or "Beck" string in its primary or secondary outcome lists. This check is therefore not cleared by any registered name.
- Pre-publication snapshots (manual reading). I retrieved archived versions of the registry page from web.archive.org: 2014-12-16, 2016-03-06, 2016-12-31 and 2019-04-19. Each lists its primary outcome entries under the single name "anxiety", with 11 to 12 time-frame entries, and none lists a depression measure as primary. The 2016-03-06 capture (record last updated June 11, 2015, after data collection ended) was re-read at review: its purpose statement gives anxiety as "the specific primary outcome variable" and it lists depression under secondary outcomes. The paper reports depression measures as primary without disclosing that difference. This is a manual reading of an archived page, not a sealed result. The current record, which does list HADS Depression as primary, was last updated in 2020, after publication. The 2014-12-16 and 2016-12-31 versions show an enrollment of 32. The kernel's historical HTML parser returned navigation text for these pages, so the kernel's historical comparison did not run and these observations are not sealed. I did not check whether the registry text is complete beyond the primary outcome block.
- Enrollment in the archived versions (32, printed as an estimate in the 2016-03-06 capture) against the paper's 29 randomized and analyzed is a ratio of 0.906. That is inside the kernel's 25% enrollment tolerance, so it is not a kernel divergence.
- Last record update. The current record was last updated 2020-10-20, which the kernel timeline reports as 775 days after the primary completion date of 2018-09-06. This is a timeline observation and is not a divergence kind.
- Degrees of freedom of the F-tests. The F-tests print df2 = 26. A between-group one-way ANOVA on 29 randomized participants would carry 27 error df. The paper does not state the analyzed sample for these tests, so one participant absent from the analysis would reproduce the printed df. That is an unstated model df, so I did not seal a DF_SAMPLE_SIZE_MISMATCH check.
- HADS T. The published list includes HADS T, which the registry does not list by that name. I read HADS T as a derived total of the registered HADS Anxiety and HADS Depression measures. Under that reading it is not a separate divergence, and the BDI divergence stands alone.

## Limitations & Scope of Verdict

This verdict covers the printed F-tests in the Results, the Table 1 counts, the current ClinicalTrials.gov record, and the dates printed in the paper and registry. It does not cover the mixed-effects, mediation, bootstrap, or supplementary analyses, which depend on data or code not in the cached record. I did not have the trial protocol or the statistical analysis plan, so I cannot say whether the depression measures were specified before data collection. The archived registry pages were read manually and the kernel's historical parser did not parse them, so their contents are not part of the sealed verdict. The registry finding is limited to the primary-outcome set and registration timing as they appear in the current record, which postdates the paper; the Table 1 finding is limited to two employment rows. Its effect on the headline claim is marked unclear because the registered outcomes still include depression and anxiety scales.
