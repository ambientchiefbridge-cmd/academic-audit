# Audit Report: Differentiating Type 1 and Type 2 myocardial infarction using a machine learning algorithm and biomarkers

- Work ID: `clin-pmc13244885`
- Track: `clinical-trials`
- DOI: `10.1016/j.ajem.2025.08.019`
- PMCID: `PMC13244885`
- Journal: The American Journal of Emergency Medicine

## Target Work & Canonical Source Anchors

The canonical source is `pmc_pmc13244885` (`jats_xml`, PMC efetch record for PMC13244885), recorded in `source_snapshot.json` with the SHA-256 listed there. A second source, the ClinicalTrials.gov record for `NCT01931852` (the parent CMR-IMPACT trial), is also recorded in the snapshot.

The paper is a secondary analysis of the multisite CMR-IMPACT trial. It evaluates whether the MI 3 algorithm, alone and combined with NT-proBNP and galectin-3, can differentiate type 1 from type 2 myocardial infarction in 123 adjudicated patients. The JATS record contains four tables and three figures. Table 1 gives patient characteristics overall and by MI type. Table 2 gives AUCs with 95 percent confidence intervals. Tables 3 and 4 give cutpoint-based sensitivity, specificity, predictive values and likelihood ratios. No value in this bundle was read from a figure image.

Precheck reported four tables, three figures, one supplement file, and one trial identifier. Precheck also listed a registration-timing lead for `NCT01931852`. That lead was not compared with the paper's analyses in this bundle.

## Audited Claims & Verbatim Quotes

Claim A, cohort size and type split. The abstract states: "Among 123 patients with adjudicated MI, the mean age was 60±12 years and 37.4% (46/123) were female. Type 1 MI occurred in 58.5% (72/123) and type 2 MI in 41.5% (51/123)." This is sealed as check C01 (72 + 51 = 123).

Claim B, sex by type. Table 1 row "Sex": Female 46 (37.4 %) overall, 24 (33.3 %) type 1, 22 (43.1 %) type 2. This is sealed as check C02 (24 + 22 = 46).

Claim C, hypertension by type. Table 1 row "Hypertension": 88 (71.5 %) overall, 47 (65.3 %) type 1, 41 (80.4 %) type 2. This reconciles as a count sum and is not sealed, because the sealing gate requires two distinct anchored quotes and these counts appear only in this table row.

Claim D, AUCs and CIs. Table 2 and the abstract report AUC values such as 0.704 (0.611 to 0.797) for MI 3 baseline and 0.789 (0.709 to 0.869) with NT-proBNP and galectin-3, with DeLong p = 0.0165 for the comparison. These were examined and are not sealed (see the Deterministic Forensic Verification section).

Claim E, cutpoint performance. Table 3 and Table 4 give sensitivity, specificity, PPV, NPV and likelihood ratios for each cutpoint, with counts and percentages for the high-probability group.

## Deterministic Forensic Verification

Rows run: 22 binary rows of Table 1 (every row with an overall, type 1 and type 2 count) were run as count-sum partitions against the overall count. Sum check: all 22 rows reconcile exactly (type 1 plus type 2 equals overall). Percentage check at the printed rounding: 20 rows reproduce on every printed value. Two rows reproduce only when the footnote-disclosed denominators are used (see the Falsification section): Prior peripheral vascular disease (overall 11, printed 9.0 percent, which reproduces as 11/122 = 9.02 percent) and Family history of ACS (overall 54, printed 44.3 percent, which reproduces as 54/122 = 44.26 percent; type 1 30 over 71 = 42.25 percent, printed 42.3).

Rows sealed: two. Check C01 (type split of the N = 123 cohort) and check C02 (sex by type) are each `claim_consistency` flow partitions with the printed overall count as the reported total. Both reproduce. Derived shares: 72/123 = 58.54 percent (printed 58.5); 51/123 = 41.46 percent (printed 41.5); 24/72 = 33.33 percent (printed 33.3); 22/51 = 43.14 percent (printed 43.1); 47/72 = 65.28 percent (printed 65.3); 41/51 = 80.39 percent (printed 80.4).

Continuous rows, recomputed but not sealed. Type-weighted means were recomputed from the printed type means and the 72 and 51 type counts, with rounding bounds applied to each printed mean. Age: derived range 60.36 to 60.46, printed 60.4, so it reproduces. Weight: derived range 194.52 to 194.62, printed 194.5, so it reproduces within the bounds. Height: derived range 67.48 to 67.58, printed 67.3. This misses the printed bound (67.25 to 67.35) by about 0.13 inch, which is below the 0.2 threshold, so it is recorded here as a non-finding and not counted.

Table 2, not sealed. The printed AUC values and their 95 percent confidence intervals are symmetric around each AUC (for example, (0.611 + 0.797) / 2 = 0.704). This is containment-only and carries no substantive weight. The DeLong p-values cannot be recomputed without patient-level paired data.

Tables 3 and 4, not sealed. Cell counts are not printed. A 2x2 reconstruction using the printed group sizes and cutpoint counts reproduces the printed values. For Table 3, the baseline cutpoint 49.7 reconstructs as true positives 22, false positives 4, false negatives 50 and true negatives 47. This gives sensitivity 30.56 percent (printed 30.6), specificity 92.16 percent (printed 92.2), PPV 84.62 percent (printed 84.6), NPV 48.45 percent (printed 48.5), positive LR 3.90 (printed 3.90) and negative LR 0.75 (printed 0.75). For Table 4, the baseline logistic model at cutpoint 56.00 reconstructs as 54, 18, 18 and 33, giving sensitivity 75.0 percent, specificity 64.71 percent (printed 64.7), PPV 75.0 percent, NPV 64.71 percent (printed 64.7), positive LR 2.125 (printed 2.13) and negative LR 0.386 (printed 0.39). Because the reconstructed counts are derived rather than printed, these rows were not bound to source text.

Rows run: 22 binary Table 1 rows, 3 continuous Table 1 rows, Table 2 (10 AUC rows), Table 3 and Table 4 (cutpoint rows). Rows sealed: two.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks are count-sum partitions. Each printed count is the only integer whose share at the printed rounding matches the printed percentage. For the type split, 58.5 percent with rounding bounds of 58.45 and 58.55 applied to N = 123 gives a count range of 71.89 to 72.02, which contains only 72. For 41.5 percent the range is 50.98 to 51.11, containing only 51. For 37.4 percent of 123 the range is 45.94 to 46.06, containing only 46. For 33.3 percent of 72 the range is 23.94 to 24.01, containing only 24. For 43.1 percent of 51 the range is 21.96 to 22.01, containing only 22. These bounds were derived from the printed shares.

Sensitivity to the footnoted missing patient: if one type 1 patient is excluded from the rows marked with an asterisk, the type 1 denominator becomes 71 and the overall denominator 122. Both reproduce the printed values for the two marked rows, as shown in the falsification section. The sealed checks use no asterisked row.

Sensitivity of the height row: the printed height of 67.3 inches would require the type-specific means to differ by about 0.13 inch less than the printed values, or the type counts to differ, which the printed type counts do not allow. No count within the printed bounds of 72 and 51 reproduces 67.3.

## Falsification Checks & Alternative Explanations

Footnote-disclosed denominators. The Table 1 footnote states "* Missing for 1 patient with a Type 1 MI." Applying that disclosure, the two asterisked rows reproduce at the printed rounding. For Prior peripheral vascular disease, overall 11/122 = 9.02 percent (printed 9.0), type 1 3/71 = 4.23 percent (printed 4.2), type 2 8/51 = 15.69 percent (printed 15.7). For Family history of ACS, overall 54/122 = 44.26 percent (printed 44.3), type 1 30/71 = 42.25 percent (printed 42.3), type 2 24/51 = 47.06 percent (printed 47.1). Under the naive denominators of 123 and 72, these two overall shares would be 8.94 and 43.90 percent, which do not reproduce the printed values. The footnote explains the difference, so these are recorded as explained rather than as findings.

Sibling reconciliation. Because a count partition was sealed, all 22 binary rows of Table 1 were run. All reconcile by type. The two footnote rows above are the only rows whose printed shares depend on the disclosed denominator. No other row misses its printed rounding bound.

Alternative explanation for the height row. A denominator change does not resolve the height gap, because the footnote concerns only the binary rows. The printed height is 0.13 inch below the type-weighted value, which is inside the 0.2 non-finding band, and the paper does not disclose a height-specific exclusion.

Methods scope. The falsification field uses the methods sentence "We conducted a secondary analysis of the multisite CMR-IMPACT trial, which prospectively enrolled adults with symptoms of acute." The analyses are described as secondary analyses of a prospective trial. No inferential test is recomputed in the sealed checks.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two sealed count-sum partitions of the abstract and Table 1. It does not evaluate the AUC comparisons, because the DeLong p-values require paired patient-level data that the paper does not publish. It does not evaluate the cutpoint performance tables as sealed checks, because their cell counts are not printed; the reconstruction above is reported as derived only. The verdict does not address the trial's design, its adjudication process, or whether the MI 3 algorithm generalizes.

The supplement listed by precheck was not examined. The ClinicalTrials.gov record for NCT01931852 was not compared with the paper's analyses, so the registration-timing lead from precheck is unresolved in this bundle. Figures were not read for values. Precheck reported no retracted references and no prior scrutiny for this paper.
