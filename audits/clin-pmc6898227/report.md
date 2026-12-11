# Forensic Audit Report: clin-pmc6898227

Overall Verdict: FINDING_CONFIRMED (CONTINGENCY_MARGIN_IMPOSSIBILITY)

## Target Work & Canonical Source Anchors

This audit examines Taylor et al., "Resolving the cause of recurrent Plasmodium vivax malaria probabilistically," published in Nature Communications on 2019-12-06 (DOI `10.1038/s41467-019-13412-x`, PMCID `PMC6898227`, PMID `31811128`, OpenAlex `W2993810502`). All 11 authors listed in canonical JATS XML match OpenAlex authorship records, and JATS contributor tags contain zero handling editors (`editors: []`). Timeline metadata record submission on 2019-01-18, acceptance on 2019-10-29 (turnaround 284 days), and publication on 2019-12-06, with zero retraction or post-publication correction records in Crossref or OpenAlex.

Four canonical sources anchor this verification: the live-verified NCBI PMC JATS XML (`4a65bfce7e089ccc0580c48d394695e9e89c6e2bba00441c0234b0daf9787fdd`), the ClinicalTrials.gov API v2 records for `NCT01074905` (`9fcadc72318d2e8f07183585570d3e756b65686fd271d1dcc0cc2f19e50c6759`, VivaX History trial VHX) and `NCT01640574` (`b4e7ddf6502927f98c73781f7168f2c533042d81a7412523d3884defcd753e16`, Best Primaquine Dose trial BPD), and the OpenAlex snapshot (`6ad9fe47aa770e57215df783a1ec1e9cbe0eb01ac52f4a466df1aa910b0a5944`). In addition, the authors' MIT-licensed code archive on Zenodo (`10.5281/zenodo.3368828`, `Pooled_Final_Analysis/Pooled_Analysis.Rmd` and `Pooled_Analysis.md`) provides exact computational provenance for Table 1.

Priority weights linked this article through three prior Nature Communications findings in the catalog: `clin-pmc10984970` (`10.1038/s41467-024-46259-y`, `CONTINGENCY_MARGIN_IMPOSSIBILITY` on adverse event totals and percentages), `appl-pmc7360574` (`10.1038/s41467-020-17256-8`, `ARITHMETIC_IMPOSSIBILITY` across six Fig. 8j/l GRIM summaries), and `prec-pmc9156717` (`10.1038/s41467-022-30568-1`, `UNDECLARED_SUBSET_DEPENDENCE` across Figs. 3b, 5c, and 6e-f), alongside clean association `psyc-pmc9729309` and two un-audited co-author cluster items (`appl-pmc11437083`, `ml-pmc13823327`). The defect confirmed here belongs to the same contingency-margin class previously identified in `clin-pmc10984970`.

## Audited Claims & Verbatim Quotes

Table 1 (`//table-wrap[@id='Tab1']`) summarizes patient counts, recurrence counts, and genotyping coverage across five randomized treatment arms in VHX (AS, CQ, PMQ + CQ) and BPD (PMQ + CQ, PMQ + DP), totaling 1,299 patients and 1,441 recurrences. Row 1 (`//table-wrap[@id='Tab1']//tbody/tr[1]`) states arm totals `n`:

> "224 222 198 329 326"

Directly below baseline characteristics, row 6 (`//table-wrap[@id='Tab1']//tbody/tr[6]`) labels the proportion as `nr (% of n)` and prints:

> "177 (39) 165 (36) 35 (8) 47 (10) 34 (7)"

Subsequent rows report genotyped recurrence counts (`11 (6) 88 (53) 32 (91) 46 (98) 31 (91)` as `% of nr` in row 7; `11 (2) 355 (60) 34 (85) 52 (98) 35 (90)` as `% of r` in row 9) and male patient proportions (`71 65 64 66 63` in row 2). Results prose also cites ethical approvals and registrations in `//p[contains(.,'NCT01074905') and contains(.,'NCT01640574')]`, and `//notes[@notes-type='COI-statement']` states:

> "The authors declare no competing interests."

## Deterministic Forensic Verification

Running `verify_contingency` on Table 1 row 6 against per-arm column totals `n = [224, 222, 198, 329, 326]` returns `CONTINGENCY_MARGIN_IMPOSSIBILITY` with five simultaneous percentage mismatches across all five columns:

| Trial and arm | Arm n | Recurring nr | Published % of n | True nr / n (%) | Gap (pp) | Pooled nr / 458 (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| VHX AS | 224 | 177 | 39 | 79.02 | -40.02 | 38.65 (39) |
| VHX CQ | 222 | 165 | 36 | 74.32 | -38.32 | 36.03 (36) |
| VHX PMQ + CQ | 198 | 35 | 8 | 17.68 | -9.68 | 7.64 (8) |
| BPD PMQ + CQ | 329 | 47 | 10 | 14.29 | -4.29 | 10.26 (10) |
| BPD PMQ + DP | 326 | 34 | 7 | 10.43 | -3.43 | 7.42 (7) |

Dividing `nr` by `458` instead of each arm's `n` cuts reported patient-level recurrence proportions in both non-primaquine control arms by more than half: 39% instead of 79% for artesunate monotherapy, and 36% instead of 74% for chloroquine monotherapy. Meanwhile, the paper's own abstract accurately states that without primaquine, "3 in 4 patients relapse," creating a direct internal contradiction with Table 1.

All seven control checks pass as `REPRODUCED_CLEAN`. Both downstream genotyping percentage rows in Table 1 (`% of nr` in row 7 and `% of r` in row 9) reproduce within rounding when divided by their per-arm totals `nr` and `r`, proving that the error is isolated to row 6. Baseline male percentages are GRIM-feasible across all five arms (`159/224 = 70.98%`, `144/222 = 64.86%`, `127/198 = 64.14%`, `217/329 = 65.96%`, `205/326 = 62.88%`). ClinicalTrials.gov alignment passes for both `NCT01074905` (644 analyzed vs. 655 registered, ratio 0.9832, extended follow-up disclosed as secondary analysis of ref 18) and `NCT01640574` (655 analyzed vs. 680 registered, ratio 0.9632, 52-week endpoint). Finally, `verify_undisclosed_coi` confirms no corporate FundRef omissions alongside four public and philanthropic grants (`R35GM12471502`, `PHD/0032/2556`, `U19AI110818`, `045143`).

## Counterfactual Mechanism & Sensitivity Analysis

![Table 1 denominator substitution mechanism](diagrams/mechanism.svg)

Inspection of the authors' Zenodo code archive (`10.5281/zenodo.3368828`, `Pooled_Final_Analysis/Pooled_Analysis.Rmd`, lines 151 to 188) isolates the exact coding error responsible for row 6. Line 152 tabulates per-arm patient counts `[224, 222, 198, 329, 326]`, and line 158 stores `Nr = table(recur_patient_treatment)[treatment_order]` (`[177, 165, 35, 47, 34]`). On line 161, instead of dividing `table(recur_patient_treatment)` by the per-arm vector `N`, the script executes:

```r
round(100*table(recur_patient_treatment)/length(recur_patient_treatment))[treatment_order]
```

Because `length(recur_patient_treatment)` equals the scalar sum of recurring patients (`458`), this computes each arm's share of all recurring patients across both trials (`39 + 36 + 8 + 10 + 7 = 100%`) while the table header displays `% of n`. In contrast, lines 167 and 187 in the same code chunk correctly divide by the per-arm vectors `Nr` and `R`. Sandbox execution of `repro.py` on `data/table1_counts.csv` confirms that `round(100 * nr / 458)` matches all five printed percentages (`0.0` maximum deviation) while diverging by up to 40.02 percentage points from `% of n`. Notably, lines 156, 160, 166, and 174 of `Pooled_Analysis.Rmd` contain author comments (`# XXX Why does VHX PMQ disagree????`), documenting unresolved internal awareness of a numerical mismatch during script assembly.

## Falsification Checks & Alternative Explanations

Before confirming `CONTINGENCY_MARGIN_IMPOSSIBILITY`, three alternative hypotheses were tested against Table 1 footnotes, Methods, and the Zenodo code archive.

First, missing or censored denominators cannot rescue row 6. The Table 1 footnote states that five patients had unpaired unanalyzable genetic samples and six paired recurrences were omitted from genotyping due to computational complexity; those exclusions apply to rows 7 and 9 (`nr paired` and `r paired`), not row 6, and changing arm sizes by 5 patients could not halve percentages from 79% to 39%.

Second, an intentional column-share display across arms is falsified by both the Table 1 row label `nr (% of n)` and line 160 of `Pooled_Analysis.Rmd` (`writeLines('\nPercent of N patients who recurred by treatment:')`), both of which explicitly declare arm sample size `n` as the denominator.

Third, registry divergence was tested for BPD (`NCT01640574`, 680 enrolled in Methods and ClinicalTrials.gov vs. 655 patients in Table 1) and VHX (`NCT01074905`, 655 registered vs. 644 in Table 1), plus minor Figure 2 caption differences (`130` PMQ+ recurrences vs. `132` in Tables 1 and 2). Those counts remain clean under `registry_diff` tolerances (`0.9632` and `0.9832` enrollment ratios) and are reported separately rather than conflated with row 6.

## Limitations & Scope of Verdict

This verdict strictly concerns arithmetic misreporting of `nr (% of n)` in Table 1 row 6. It does not invalidate the Bayesian time-to-event mixture model (`TimingModelStan.Rmd`), genetic identity-by-descent inference (`Table 2`), or primary trial conclusion that high-dose primaquine reduces P. vivax relapse risk relative to monotherapy. Downstream probabilities in Table 2 and Bayesian failure rate estimates (`~3%`) rely on event-level intervals rather than Table 1 summary percentages. All 25 BPD patients absent between Methods enrollment (`680`) and Table 1 (`655`) and the 2-recurrence difference between Table 2 (`132`) and Figure 2 caption (`130`) remain minor discrepancies outside the confirmed Table 1 impossibility.

## License & AI-Assistance Disclosure

Audit records, source snapshots, and the verification diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification and reproduction scripts (`repro.py`) are licensed under `Apache-2.0`. Automated evidence extraction, deterministic statistical checking, and drafting were performed with assistance from `antigravity-hourly` under human-auditor review, with every arithmetic result verified directly against canonical JATS XML and Zenodo sources.
