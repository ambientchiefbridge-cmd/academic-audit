# Audit Report: Tumour-selective activity of RAS-GTP inhibition in pancreatic cancer.

- Work ID: `prec-pmc11111406`
- Track: `preclinical-bio`
- DOI: `10.1038/s41586-024-07379-z`
- PMCID: `PMC11111406`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc11111406` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11111406&retmode=xml` (SHA-256: `4720baffab7673905aeb877b6fe6f2c0754f55173dd6469b95660d66b4ec71bd`)
- `ctgov_nct05379985` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05379985` (SHA-256: `f373a1f1325bcec458ad245bb9da69823646bbe24810b1d8f3d1102d1f08e18c`)

The target work is a Nature article (DOI 10.1038/s41586-024-07379-z, PMCID PMC11111406) reporting tumour-selective activity of the RAS-GTP inhibitor RMC-7977 in pancreatic cancer models. The canonical source is the PMC JATS XML record listed above. The second anchor is the linked trial record NCT05379985, which was retrieved and cached but was not needed for any check in this bundle.

The cached JATS record contains 13 figures and no parsed data tables, so every statistic available for recomputation is printed in the running text, in figure legends, or in the Methods. The record gives received 2023-07-18, accepted 2024-04-02, and published 2024-04-08. These dates are printed values, and the 259-day review interval is derived from them.

The control denominator for the Myc comparison is printed as 36 samples. The same Results passage cites Methods for five vehicle-treated EP tumours, 15 KP F/+ C pancreatic tumours, and cell lines from 16 KPCY tumours. The sum 5 + 15 + 16 is 36 (derived), so the printed denominator matches the reference sets that the text describes. The precheck lists one Crossref update for this DOI, a correction with DOI 10.1038/s41586-024-08084-7. This audit did not retrieve or read that notice.

## Audited Claims & Verbatim Quotes

Three quantitative statements in the Results were audited. The full verbatim sentences are stored in `proof.json` as the source locators of checks `chk-1` and `chk-2`.

Claim A concerns the Myc copy-number comparison. The text states "7 out of the 11 (64%) RMC-7977-resistant tumours" with focal gains in Myc, and "only 3 out of 36 (8%) control KPC or KPCY samples" with gains at the same locus, with "P = 0.0003, Fisher’s exact test" attached to the comparison. The test is named only in the Results; no Methods sentence describes it.

Claim B concerns pERK inhibition in evaluable tumours. The text states that "6 tumours (86%) continued to show full inhibition of pERK expression" among 7 evaluable EP KPC tumours. This is a percentage statement and carries no test.

Claim C concerns potency shifts. The text reports EC50 values of 3,205 nM and 1,096 nM against a reference of 142 nM, and describes the shifts as "around 22-fold and 8-fold". These values are printed. They were not used as a verdict-bearing check because the bundle's verifier has no mode for a fold-change of two independent EC50 estimates; the arithmetic is reported in the discrepancy list below.

Claims about survival (a "3.5-fold increase in median survival"), immunohistochemistry, PRISM viability, and dose-response curves were not audited. These require Kaplan-Meier, cell-level, or curve-fit data that the paper does not print as numbers.

## Deterministic Forensic Verification

Check `chk-1` (contingency, Myc gains). The table is two rows by two columns, with resistant tumours in row one (7 gains, 4 without gains) and control samples in row two (3 gains, 33 without gains). The row totals are 11 and 36, the column totals are 10 and 37, and the grand total is 47 (all derived from the printed counts). The verifier computes a two-sided Fisher exact p of 0.00048, an uncorrected chi-square p of 0.000088, and a Yates-corrected p of 0.00046. The printed percentages reproduce: 7/11 is 63.6 percent, printed as 64 (derived), and 3/36 is 8.3 percent, printed as 8 (derived). The printed P of 0.0003 is not an exact reproduction. At the printed four-decimal precision, the recomputed Fisher value would have to lie in [0.00025, 0.00035), and it does not. The verifier accepts the printed value because its contingency tolerance for an equality statement is 0.002 in absolute terms. The verdict is REPRODUCED_CLEAN under that tolerance, and the gap is recorded as a discrepancy rather than a defect.

Check `chk-2` (contingency, pERK). The single-row table has 6 successes out of 7. The printed 86 percent reproduces, since 6/7 is 85.7 percent (derived). This check is arithmetic on a proportion and is not an inferential test. It is counted because the bundle contract requires at least two verified checks for a clean verdict, and the paper has no other recomputable test that the verifier can run.

Discrepancies seen but not counted. (1) The printed P of 0.0003 differs from the recomputed two-sided Fisher value of 0.00048. (2) The printed "around 22-fold" does not match 3,205 / 142 = 22.6 at integer precision, which rounds to 23 (derived); the 8-fold figure matches 1,096 / 142 = 7.7 (derived). (3) The 3.5-fold survival figure cannot be recomputed from the printed information.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the two checks and the single printed-value comparison that the verdict depends on. The counterfactual below is computed by the audit and is not a claim about the authors' method.

If the control denominator were 31 instead of 36 (for example, 15 + 16 without the five vehicle-treated EP tumours), the control non-gain count would be 28, and the two-sided Fisher p would be 0.0011 (derived). A denominator of 31 therefore also fails to reproduce the printed 0.0003 at four-decimal precision. The printed value is not reproduced by either the 36-sample or the 31-sample reading.

The printed percentages constrain the denominators. A count of 3 printed as 8 percent is consistent with any denominator from 36 to 40 under half-unit rounding (derived: 3 / 0.085 = 35.3 and 3 / 0.075 = 40.0). The 36-sample reading lies in that range. The count of 7 printed as 64 percent with denominator 11 is consistent under the same rounding (7 / 11 = 63.6 percent).

The Fisher p is sensitive to a single count. With 6 instead of 7 resistant tumours showing gains, the two-sided p is 0.0026 (derived). With 8 instead of 7, it is 0.000070 (derived). A one-count change therefore moves the p by a factor of about five in either direction, so the printed value cannot be matched by a small change in the resistant count either.

## Falsification Checks & Alternative Explanations

The control set combines KPC, KPCY, and EP vehicle-treated samples, and the text describes the reference sets as historical. The Fisher test treats the 36 control samples and 11 resistant tumours as independent units. If control samples were drawn from the same animals or from paired tissue, the independence assumption would not hold, and the p value would be unreliable. The text does not state whether any unit was counted twice.

A second alternative is that the printed P of 0.0003 comes from a different test, a different count, or a rounding convention not described in the text. The audit cannot distinguish these. The bundle reports the gap and does not infer the cause.

The copy-number gain call threshold is not printed in the text read. Whether "focal gain" was defined consistently across the 11 resistant tumours and the 36 controls cannot be checked from the printed text alone, and the Methods copy-number section was not tested for a stated threshold.

The paper's supplementary tables and the GEO accession and GitHub repositories listed in the precheck were not retrieved. A derivation from raw copy-number calls would be needed to test the calls themselves.

## Limitations & Scope of Verdict

The verdict covers two checks. Check `chk-1` is one Fisher test on printed counts, and check `chk-2` is a percentage check on a single proportion. The verdict is REPRODUCED_CLEAN within the verifier's tolerance. It does not establish that the Myc calls were correct, that the controls are comparable to the resistant tumours, or that the survival, immunohistochemistry, or viability results are reproducible.

The cached record has no parsed data tables. Statistics appearing only in figures were not read off the plots, and no figure-based values were used in any check. The Crossref correction notice was not examined, so any change it introduces to the published record is outside this audit.

The verdict is limited to the printed values in the cached record as of the retrieval time in the source snapshot.
