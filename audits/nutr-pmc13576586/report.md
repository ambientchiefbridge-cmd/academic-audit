# Audit Report: The Unfinished Journey After Major Surgery: Interhospital Transfer and Care Fragmentation

- Work ID: `nutr-pmc13576586`
- Track: `nutrition-epi`
- DOI: `10.1002/wjs.70502`
- PMCID: `PMC13576586`
- Journal: World journal of surgery

## Target Work & Canonical Source Anchors

- `pmc_pmc13576586` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13576586&retmode=xml` (SHA-256: `f3a08372edb254e3166133cd2d427010e48f414316decb7250269e4d0d4caf44`)

The target paper is a retrospective cohort study of adults aged 18 or older who underwent one of eight major operations between 2016 and 2020, drawn from the Nationwide Readmissions Database. Patients who were transferred into the index surgical hospitalization (IHTR, n = 77,498) are compared with non-transfer patients (NTR, n = 1,753,952), for a total of 1,831,450. The outcome of interest is care fragmentation, defined as a 30-day readmission to a hospital different from the index surgical hospital, analysed among 224,054 readmitted patients. The source is a single JATS XML file, and all numbers audited here come from its three main tables and the footnotes of Table 4.

## Audited Claims & Verbatim Quotes

The audited claims are the printed denominators that the results text and Tables 1, 2 and 4 use to support the headline comparison. Each check below is anchored to a verbatim quote returned by `desk.py quote`.

- Table 1 sex block: "Male 1,055,020 (57.61) 1,004,008 (57.24) 51,012 (65.82) Female 776,430 (42.39) 749,944 (42.76) 26,486 (34.18)". This is check C01.
- Table 1 urgency block: "Nonelective surgery 755,986 (41.28) 688,802 (39.27) 67,184 (86.69) ... Elective surgery 1,075,464 (58.72) 1,065,150 (60.73) 10,314 (13.31)". This is check C02.
- Table 2 care fragmentation row: "Care fragmentation a 46,751 (20.87) 40,327 (19.08) 6424 (50.41)". This is check C03.
- Table 2 readmission row, with the Table 4 footnotes: "30-day readmission 224,054 (12.23) 211,311 (12.05) 12,743 (16.44)" and "total n = 113,938" and "total n = 110,116". This is check C04.

The methods text states that adults were "identified from the Nationwide Readmissions Database", which is the methods quote carried in every check.

## Deterministic Forensic Verification

Four `claim_consistency` checks in `flow` mode were run and sealed. Each tests whether disjoint, exhaustive printed counts sum to the printed total in the same unit (people). All four reproduce, so the verdict is REPRODUCED_CLEAN. Rows run: four sealed. Rows recomputed but not sealed as checks: the full Table 1 count-sum reconciliation across eight partition blocks (sex, insurance, ZIP income quartile, urgency, surgery type, bed size, ownership, teaching status), and all 21 printed percentages in Table 2.

The Table 1 partition blocks sum exactly to N in both the NTR and IHTR columns, and every printed percentage in those blocks reproduces to two decimals when recomputed from the counts. The surgery-type block sums to N in all three columns, which is consistent with the eight procedures being disjoint. The Table 2 percentages all reproduce to two decimals. For example, 40,327 divided by 211,311 is 19.08 percent, and 6,424 divided by 12,743 is 50.41 percent. Failure-to-rescue sums to 45,652 (41,766 + 3,886), and in-hospital mortality sums to 48,598 (44,598 + 4,000). The Table 1 "Metropolitan hospital" row is a single non-partition row and was not used as a conservation check. The "Rural" row sits in the teaching-status block, and its three teaching rows sum to N, so it was not treated as an error.

The sensitivity rows in the results text cite Supporting Information tables that are not in the JATS file, so none of them were audited.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism described in the paper is a denominator structure: transfer status is associated with readmission destination only among the readmitted subset. The diagram illustrates that subset and the four flow checks. No counterfactual value was derived and no rounding bound was asserted as a finding. Every number in this report is either printed in the source (for example 1,055,020 and 46,751) or derived by addition or division of printed values (for example the 224,054 urgency sum and the recomputed percentages). No value was read from a figure image; Figure 1 was not used.

For the adjusted odds ratios, the rounded confidence intervals were tested for feasibility against their printed p values. For the 30-day readmission aOR of 1.02 (1.00 to 1.05, p = 0.043), a grid over the rounding intervals of the printed estimate and bounds gives an implied p between roughly 0.01 and 0.32. The printed p of 0.043 is therefore inside what the rounded interval allows. Because the standard errors are not printed, this was not sealed as a regression check.

## Falsification Checks & Alternative Explanations

The first alternative explanation for a count mismatch would be an undisclosed denominator, for example a subgroup excluded from the readmission cohort. None of the four sealed flow checks required one: each sum closes exactly without any exclusion. The second alternative is a percentage computed on a different base. Recomputing the Table 2 percentages on the subgroup denominators reproduces the printed values, so the bases are the stated ones.

The following observed discrepancies are recorded here only and are kept out of the sealed checks:

- The results text gives the non-transfer 30-day readmission as 12.1 percent, while Table 2 prints 12.05. The recomputed value is 12.048, so the table is correct to two decimals and the text value differs by about 0.05 point. This is within the 0.2 point tolerance and is recorded here only.
- The hospital-level odds ratio of 1.08 (95% CI 1.08 to 1.09) sits at the lower bound of its own interval after rounding. This is containment only and not a substantive check.
- The Table 1 "Rural" row is placed in the hospital teaching-status block. The labelling is unusual, but the block still sums to N, so no count is affected.

No finding was confirmed, and no check was dropped to force the verdict. The four sealed checks all pass and exceed the two-check minimum for REPRODUCED_CLEAN.

## Limitations & Scope of Verdict

This audit covers only the printed counts and percentages in Tables 1 to 4 and the Table 4 footnotes of the JATS XML. It does not reproduce the logistic models or the Supporting Information tables, which are not in the file. The regression odds ratios were not re-estimated, because the source contains no microdata and the NRD is licensed and not available for rerun. The verdict is therefore limited to internal arithmetic consistency of the printed denominators and percentages. It makes no statement about whether the adjusted estimates are correct or about causal interpretation of transfer status.
