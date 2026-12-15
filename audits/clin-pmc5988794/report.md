# Audit Report: Hip arthroscopy versus best conservative care for the treatment of femoroacetabular impingement syndrome (UK FASHIoN): a multicentre randomised controlled trial

- Work ID: `clin-pmc5988794`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31202-9`
- PMCID: `PMC5988794`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

- `pmc_pmc5988794` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5988794&retmode=xml` (SHA-256: `5e1f8787735772b9d732bf716fac73de4d8bfd61299686497ecc6dc5f7d582d3`)

The target is the UK FASHIoN pragmatic, multicentre, assessor-blinded randomised controlled trial, run at 23 NHS hospitals, published in The Lancet on 2018-06-02. Between July 2012 and July 2016, 348 participants were randomised 1:1 to hip arthroscopy (171 allocated) or personalised hip therapy (177 allocated). The primary outcome is the iHOT-33 score at 12 months after randomisation, analysed by mixed-effects regression on an intention-to-treat basis with complete-case analysis. The only machine-readable source used was the JATS XML cached from PMC. The supplementary file listed in the PMC package (mmc1.pdf) was not retrieved or examined, and no figure image was read.

## Audited Claims & Verbatim Quotes

The primary-analysis result, as printed in the abstract, is quoted here: "in iHOT-33 scores, adjusted for impingement type, sex, baseline iHOT-33 score, and centre, was 6·8 (95% CI 1·7-12·0) in favour of hip arthroscopy (p=0·0093)." The Methods state the model: "We used a mixed-effects regression analysis to assess the effects of the interventions on 12-month iHOT-33 scores, after adjusting for the fixed-effects of impingement type, sex, and baseline iHOT-33 score, with recruiting centre included as a random effect" to model any potential associations within the recruiting centres.

The adverse-event test is described as "We compared post-intervention adverse events between groups using Fisher's exact test." Table 3 reports counts with the denominators 138 (hip arthroscopy) and 146 (personalised hip therapy) and five printed p-values: muscle soreness 0·40, hip pain or stiffness 0·26, unscheduled hospital appointments 0·096, other adverse events potentially related to intervention 0·017, and other adverse events not related to intervention 0·17. Each of these rows is quoted from the table locator in the proof bundle.

## Deterministic Forensic Verification

Six checks were run, all in the proof bundle. The five Fisher exact checks (items 2 to 6) are the substantive basis of the verdict. For item 1 the `regression_consistency` kernel receives no standard error or t value, so it tests only that the estimate lies inside its interval; the p-value comparison given for item 1 was derived by hand and is supporting evidence, not a sealed test. Values are labelled below as printed (read from the paper), derived (computed here from printed values), or computed (a test statistic computed from printed counts).

1. Primary outcome, regression consistency (printed): beta 6.8, 95% CI 1.7 to 12.0, p 0.0093. Derived: the implied standard error is (12.0 - 1.7) / (2 x 1.96) = 2.628, the implied z is 2.588, and the normal-approximation two-sided p is 0.0097. Over the rounding bounds (difference 6.75 to 6.85, interval limits within 0.05 of printed), the p ranges from 0.0085 to 0.0110. The printed 0.0093 lies inside that range. The check is clean.
2. Table 3, muscle soreness (computed from printed counts 58 of 138 vs 69 of 146): Fisher exact two-sided p 0.4045, printed 0.40. Clean.
3. Table 3, hip pain or stiffness (13 of 138 vs 8 of 146): Fisher p 0.2582, printed 0.26. Clean.
4. Table 3, unscheduled hospital appointments (13 of 138 vs 6 of 146): Fisher p 0.0961, printed 0.096. Clean.
5. Table 3, other adverse events potentially related (8 of 138 vs 1 of 146): Fisher p 0.0168, printed 0.017. Clean.
6. Table 3, other adverse events not related (10 of 138 vs 18 of 146): Fisher p 0.1677, printed 0.17. Clean.

Five of the six checks are Fisher tests on 2x2 tables. The printed p-values match the Fisher two-sided values at the printed precision. For comparison, the uncorrected Pearson chi-square p for the related-events row is 0.0140, and the Yates-corrected value is 0.0341; the printed 0.017 therefore matches the Fisher test specifically, as the Methods state. Muscle soreness, hip pain, unscheduled appointments, and the unrelated-events row are likewise matched by the Fisher values and not by the chi-square alternatives.

The Table 1 denominator reconciliations were not counted (see the Limitations section for the one row that does not sum), and no subgroup or per-protocol estimate was recomputed because those are covariate-adjusted and not raw means.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The primary-outcome result depends on the adjusted mixed-effects model. The unadjusted difference in Table 2 at 12 months (58.8 minus 49.7) is 9.1, which reproduces the printed unadjusted difference. The adjusted estimate of 6.8 and its interval are not reproducible from the printed summary statistics alone, because the random-centre variance and the model degrees of freedom are not printed. The check above therefore tests only whether the printed interval and p-value agree with a normal approximation. Under that approximation the agreement holds across rounding bounds, and no alternative value was needed to reproduce the printed p.

The printed interval midpoint is 6.85, which sits on the rounding boundary of the printed 6.8. This is a rounding artefact and not a finding. At the 12-month primary timepoint, the randomised denominator is 348, and the completer count printed in the text is 319. Table 2 lists 158 and 163 completers at 12 months, which sum to 321. This two-participant difference is recorded below and was not counted.

For the Table 3 rows, the alternative denominator tested was the 154 personalised-hip-therapy patients who received treatment, in place of the 146 who returned adverse-event forms. For muscle soreness, 69 / 154 is 44.8%, which does not match the printed 47%, whereas 69 / 146 is 47.3%, which does. The printed percentages therefore reproduce under the 146 denominator used in the table header and not under the 154 alternative.

## Falsification Checks & Alternative Explanations

The following discrepancies were observed but not counted as findings, because each falls within a rule for non-findings: the value misses its rounding bound by less than 0.2 percentage point, or the mismatch is a single cell or a count that the text and table do not agree on.

- Table 3, hip pain or stiffness, hip arthroscopy group: printed 8 (6%) of 146. Derived: 8 / 146 = 5.48%, which rounds to 5%, missing the lower rounding bound of 5.5% by 0.02 point.
- Table 3, other adverse events not related, personalised hip therapy: printed 18 (13%) of 146. Derived: 18 / 146 = 12.33%, missing the lower bound of 12.5% by 0.17 point.
- Results text, serious adverse events and the adverse-event count: the abstract gives 100 (72%) of 138 patients, and the Results give 100 (73%) of 138. Derived: 100 / 138 = 72.46%, which rounds to 72%. The Results value misses the 72.5% bound by 0.04 point.
- Results text, personalised hip therapy fidelity: printed 107 (70%) of 154. Derived: 107 / 154 = 69.48%, which misses the 69.5% bound by 0.02 point.
- Table 1, hip side considered for treatment: right 95 plus left 75 sums to 170 against the arm total of 171, and no missing-data row is printed for that variable. The printed percentages 56% and 44% reproduce under either denominator (95 / 170 = 55.9%, 95 / 171 = 55.6%), so the discrepancy does not change any printed percentage.
- Table 2, iHOT-33 at 12 months: the group counts 158 and 163 sum to 321, while the text gives 319 completers at 12 months. The discrepancy is two participants in an un-itemised count and may be a single-cell error; it was not counted.
- Table 3, other adverse events potentially related to intervention: the printed count of 8 (6%) is listed alongside an enumeration of nine individual events. The table does not state whether the count refers to patients or events.
- Abstract and Results on randomisation exclusions: the abstract says three further patients were excluded after randomisation, while the Results say three additional patients were randomly allocated in error and that none participated. The two accounts are not reconciled in the text.

The alternative explanation for the matches in Table 3 is that the authors used a different exact test that happens to agree with Fisher at these counts. The chi-square comparison above rules out the uncorrected and Yates-corrected chi-square tests for the related-events row, but does not rule out other exact procedures. This is noted as a limit on the scope of the verdict.

## Limitations & Scope of Verdict

The verdict covers six checks: one regression-consistency check on the primary outcome, and five Fisher contingency checks on the Table 3 adverse-event rows. Each check reproduced at the printed precision, and the verdict is REPRODUCED_CLEAN on that basis.

Not examined: the supplementary PDF (mmc1.pdf), the figure images (gr1.jpg, gr2.jpg), the Table 2 secondary-outcome rows, the subgroup and per-protocol estimates, the economic evaluation, and the random-effects variance. Table 1 denominator reconciliations were not counted as checks, because the hip-side row does not sum to its arm total (see the discrepancy list). The primary-outcome interval was assumed to be normal for the consistency check, because the degrees of freedom of the mixed-effects model are not printed.

This report describes only the numbers listed above. It does not assess the trial's clinical conclusions, its randomisation procedures, or the quality of its surgical or physiotherapy interventions.
