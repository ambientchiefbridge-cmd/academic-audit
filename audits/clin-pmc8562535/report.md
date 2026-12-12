# Audit Report: Phase II, single-arm trial of preoperative short-course radiotherapy followed by chemotherapy and camrelizumab in locally advanced rectal cancer

- Work ID: `clin-pmc8562535`
- Track: `clinical-trials`
- DOI: `10.1136/jitc-2021-003554`
- PMCID: `PMC8562535`
- Journal: Journal for ImmunoTherapy of Cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc8562535` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8562535&retmode=xml` (SHA-256: `8c106c5b37677aeae8cf559d028190123d3c3bfa328e52867afecf240b92d473`)

The target is a single-centre, single-arm phase II trial published in 2021. It tested short-course radiotherapy (5 x 5 Gy), followed by CAPOX and camrelizumab, before surgery in locally advanced rectal cancer. The paper reports 30 enrolled patients (intention-to-treat population), of whom 27 received at least one dose of camrelizumab and form the full analysis set. The canonical source is the PMC JATS XML anchored above. The source lists two trial registration identifiers, NCT04231552 and NCT04928807, and it contains three tables and three figures. No value in this report was read from a figure image. Each value is labelled as printed (copied from a table or text) or derived (computed by this audit from printed counts).

## Audited Claims & Verbatim Quotes

The audit tested the printed count-based percentages in Table 1 (clinical N category, PD-L1 combined positive score, tissue-based tumour mutation burden), Table 2 (tumour regression grade, and the split of nodal status by mismatch repair status), and Table 3 (any treatment-emergent adverse event). Quotes were extracted with `desk.py quote` and are reproduced from the verified locators.

- Table 1, clinical N category (printed): "cN1 16 (53.3)"
- Table 1, PD-L1 CPS (printed): "Positive (>=1) 6 (20.0)"
- Table 1, tissue-based TMB (printed): "Tissue-based TMB" with the counts 7, 7 and 16 of 30
- Table 2, tumour regression grade (printed): "Tumor regression grade, n (%)" with counts 13, 5, 7 and 2 of 27
- Table 2, N category (printed): "ypN1 6 (22.2)" with the pMMR and dMMR split
- Table 3, any treatment-emergent AE (printed): "Any AE, n (%) 29 (96.7)"

Table 3 footnote (printed): "The frequency of immune-related AEs among 27 patients who received at least one dose of camrelizumab was calculated."

The audit tested three claims: (a) each printed percentage equals its count over the printed denominator, rounded to one decimal place; (b) the printed category counts sum to the printed denominator; (c) the pMMR and dMMR columns of Table 2 sum to the printed row and column totals.

## Deterministic Forensic Verification

Six contingency checks were run with the kernel and all six reproduced.

1. Table 1 clinical N category (4, 16, 10 of 30). Computed percentages 13.3333, 53.3333 and 33.3333 reproduce the printed values. Verdict: REPRODUCED_CLEAN.
2. Table 1 PD-L1 CPS (20, 6, 4 of 30). Computed 66.6667, 20.0000 and 13.3333 reproduce 66.7, 20.0 and 13.3. Verdict: REPRODUCED_CLEAN.
3. Table 1 tissue-based TMB (7, 7, 16 of 30). Computed 23.3333, 23.3333 and 53.3333 reproduce 23.3, 23.3 and 53.3. Verdict: REPRODUCED_CLEAN.
4. Table 2 tumour regression grade (13, 5, 7, 2 of 27). Computed 48.1481, 18.5185, 25.9259 and 7.4074 reproduce 48.1, 18.5, 25.9 and 7.4. Verdict: REPRODUCED_CLEAN.
5. Table 2 N category split by MMR status (pMMR 18, 6, 2; dMMR 1, 0, 0). The computed row totals 19, 6 and 2 and column totals 26 and 1 match the printed values. Verdict: REPRODUCED_CLEAN.
6. Table 3 any AE (29 of 30). Computed 96.6667 reproduces 96.7. Verdict: REPRODUCED_CLEAN.

All six checks reproduced, and the overall verdict is REPRODUCED_CLEAN. Each check's source locator is the verified table text returned by the quote tool.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The percentages in this paper are printed to one decimal place, so each printed value has a rounding interval of plus or minus 0.05 points, a total width of 0.1 points. For a count over 30, one patient equals 3.33 percentage points, and for a count over 27, one patient equals 3.70 percentage points. Every checked printed percentage falls within its computed rounding interval. Derived sensitivity test: changing any single count in the five checked count blocks by one patient, with the printed percentages held fixed, produced a mismatch in every case (6 of 6 for the N category, 6 of 6 for PD-L1, 6 of 6 for TMB, 8 of 8 for regression grade, and 2 of 2 for any AE), so the printed counts are not consistent with a one-patient shift in any checked cell.

Derived cross-checks were made between the narrative text and the tables. The text reports cT4 disease in 8 of 30 (26.7%), cN2 disease in 10 of 30 (33.3%) and extramural vascular invasion in 12 of 30 (40.0%), all consistent with Table 1. The text reports pCR in 13 of 27 (48.1%), 12 of 26 (46.2%) pMMR and 1 of 1 (100%) dMMR, consistent with Table 2. Negative nodes are reported as 19 of 27 (70.4%) and 18 of 26 pMMR (69.2%), also consistent. Anal preservation of 24 of 27 (88.9%) and infection in 3 of 27 (11.1%) are consistent with the 27-patient surgical denominator. Next-generation sequencing in 14 of 26 pMMR patients (53.8%) is consistent with its denominator.

The sample-size statement, a target of 24 patients with 80% power and 20% dropout giving 30, is internally consistent (24 divided by 0.8 is 30, derived). The power calculation itself was not recomputed, because the kernel does not include a power check and the assumed event rates are described only in prose.

## Falsification Checks & Alternative Explanations

- Denominator mix-up. The two analysis populations (30 enrolled and 27 in the full analysis set) are labelled in the table headers. Table 1 uses 30 and Table 2 uses 27 for the total column. Each check used the denominator printed in its own header, and the printed percentages match those denominators.
- Overlapping adverse events. Table 3 prints 8 of 30 patients with any grade 3 AE, while the individual grade 3 rows print 1 leukopenia, 4 anemia and 4 neutropenia events (9 events in total). This is consistent only if at least one patient had two grade 3 events. This is derived and is not counted as a discrepancy, because the table does not print the number of events per patient.
- Immune-related AEs. The immune-related row uses the 27-patient denominator stated in its footnote, and the 22 of 27 (81.5%) figure reproduces. The reactive cutaneous capillary endothelial proliferation row repeats the same count under both headings, which the footnote does not explain. This is a presentation observation and is not counted.
- Registration. Two registration identifiers are listed in the source. The registry records were not retrieved in this audit, so no registry comparison was made.
- Missing values. Table 1 reports 4 unknown PD-L1 values and 16 unknown TMB values. These unknown categories are included in the sums that were checked, and the sums reach the printed denominator of 30.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on six checks, which cover count-based percentages and category sums across three tables. No printed value was found outside its rounding interval. The checks do not test survival outcomes, confidence intervals (none are printed), the sample-size power calculation, the registry records, or the supplementary material listed by precheck, which was not retrieved. Figures 1 to 3 were not read and no value was taken from them. The trial is single-arm and non-comparative, so no inferential statistics are tested. The checks test internal arithmetic only and do not establish that the printed cohort is representative or that the outcomes are clinically meaningful.
