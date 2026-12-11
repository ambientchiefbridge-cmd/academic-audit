# Audit Report: Impact of point-of-care ultrasound on clinical decision-making at an urban emergency department in Tanzania.

- Work ID: `nutr-pmc5918616`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0194774`
- PMCID: `PMC5918616`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5918616` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5918616&retmode=xml` (SHA-256: `45d444cd276c46340bb7ae86279183483d0da3076943ba42c8f23067e4484ddf`)

The target work is a prospective descriptive cross-sectional study of point-of-care ultrasound (PoCUS) at the Emergency Medical Department of Muhimbili National Hospital in Dar es Salaam, Tanzania, published in PLoS One in 2018. Data were collected on consecutive patients over ten months, August 2014 to May 2015, during periods when research assistants were present. The printed totals are 986 ultrasound studies on 784 patients. Of the 784 patients, 761 had a diagnostic study, 23 had only procedural ultrasound, and 753 had recorded diagnosis and disposition data for the impact analysis, with 8 missing (printed). The canonical source is the PMC JATS XML record named above. The audit used the main text and Tables 1 to 8; the data deposit on Dryad was not retrieved. The track field in proof.json lists nutrition-epidemiology, which does not match the clinical subject of the paper. This mismatch was noted and is not a finding about the study.

## Audited Claims & Verbatim Quotes

The audit covers the impact tables, which are the basis for the headline result that PoCUS changed diagnostic impression or disposition plan in 28.8 percent of patients, and for the statement that renal and thoracic study types had significantly higher impact among all patients. The Table 5 row for renal studies reads "Renal 46.2 (18/39) 6.026 (0.014)*", and the thoracic row reads "Thoracic 45.2 (28/62) 8.797 (0.003)*". The Table 6 row for three studies reads "3 47.1 (16/34) 29.8-64.9 5.776 (0.016)". The Methods state the test used: "A Pearson chi squared test was utilized to examine whether there was a difference in impact on clinical decision-making between different". Each quote was extracted with the verified quote tool, and the XPath is recorded in proof.json.

## Deterministic Forensic Verification

Three contingency checks were run on 2 by 2 tables built from the printed counts. Each compares patients with a given study type, or with a given number of studies, against all other patients among the 753 with recorded impact data. In each case the uncorrected Pearson chi-square reproduces the printed statistic and p-value. The renal table is [[18, 21], [199, 515]], with statistic 6.026 and p = 0.014. The thoracic table is [[28, 34], [189, 502]], with statistic 8.797 and p = 0.003. The three-study table is [[16, 18], [201, 518]], with statistic 5.776 and p = 0.016. All three returned REPRODUCED_CLEAN.

Outside the tool, I verified several printed sums and percentages. The Table 2 indication counts sum to the printed 1024, and the abnormal column sums to the printed 571. The Table 3 study-type counts sum to the printed 986. The Table 5 one-study columns sum to 614 patients and 154 changes across eight study types, matching the Table 6 one-study row. The Table 6 rows sum to 753 patients and 217 changes. The Table 8 disposition percentages are computed on 750 patients, which is the 784 total minus 34 missing, and the 756 printed disposition entries equal 750 plus the six patients the text reports as having multiple dispositions. Exact Clopper-Pearson intervals reproduce the printed intervals for 217 of 753, 154 of 614, 47 of 104, 16 of 34, and 99 of 753.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the counting chain for the impact measure: patients with a diagnostic study, then patients with recorded impact data, then patients whose diagnostic impression or disposition changed. The denominators in the chain match the printed totals of 761, 753, and 217.

The sensitivity of the renal and thoracic conclusions to the test choice was computed. The printed statistics correspond to the uncorrected Pearson test. With Yates continuity correction, the renal statistic would be 5.167 (p = 0.023) and the thoracic statistic would be 7.951 (p = 0.005). Both remain below 0.05, so the significance statements for those two study types do not depend on the correction. The correction changes the nominal result only for the obstetric and gynaecologic row, which is discussed in the falsification section.

The printed exact interval for 203 of 753 (27.0 percent) is 23.9 to 30.4 percent. The exact Clopper-Pearson interval for 203 of 753 is 23.8 to 30.3 percent. The printed interval is reproduced exactly by 204 of 753, or by 203 of 749, 750, or 751. The difference is 0.1 percentage point at each bound, and it does not change any conclusion. A count of 204 would print as 27.1 percent, so the printed percentage and the printed count of 203 agree with each other, and the interval alone is the value that differs.

## Falsification Checks & Alternative Explanations

The asterisks in Table 5 mark the renal and thoracic rows as significant. The obstetric and gynaecologic row has a printed chi-square of 4.302 with p = 0.038. That p-value reproduces under the uncorrected test, but it has no asterisk and the text does not name it. With Yates correction the p-value would be 0.052. The text therefore describes two significant study types where the printed table contains a third row below 0.05 under the uncorrected test. No multiple-comparison adjustment is reported for the eight study-type tests, so this row was noted and not counted.

The Table 3 total for abnormal scans reads 534 (54.2 percent). The eight non-procedure rows sum to 534, and the nine rows including procedure sum to 555. The total scan count of 986 includes the 45 procedure scans. The printed abnormal total therefore appears to exclude procedure scans while the scan total includes them. The scope is not stated. The percentage 54.2 is consistent with 534 of 986, and the difference does not appear in the text. This scope difference was noted and not counted.

The rows for musculoskeletal and LE Doppler studies in Table 5 and Table 3 are identical in every printed column, with 10 scans, 8 abnormal, and identical impact counts. Identical small-count rows can arise by chance, but the duplication was noted and not counted.

The Table 1 percentage for adults, 79.3 percent, uses 784 as its denominator even though 55 patients have no recorded age. The percentage is printed consistently with that denominator, and the note was recorded without a count.

## Limitations & Scope of Verdict

The verdict covers the chi-square statistics and p-values for three study-type and study-number rows, and the internal arithmetic of the printed totals listed above. It does not assess whether the provider-reported impacts are accurate, which the paper itself states it did not evaluate. The impact measure relies on provider-reported pre- and post-ultrasound impressions, and the study acknowledges that the pre-ultrasound protocol could not be ensured in all cases. The analysis is descriptive and no adjusted model was fitted, so no adjusted estimate was recomputed.

The raw data deposit at Dryad was not retrieved, so the individual-level counts could not be checked against the printed tables. Every value above is either printed in the paper or derived from printed values. No figure is included in the paper, so no figure image was read. The verdict is REPRODUCED_CLEAN for the three checks listed in proof.json.
