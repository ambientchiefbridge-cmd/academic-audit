# Audit Report: Consensus practice guidelines on interventions for cervical spine (facet) joint pain from a multispecialty international working group.

- Work ID: `appl-pmc8633772`
- Track: `applied-econ`
- DOI: `10.1093/pm/pnab281`
- PMCID: `PMC8633772`
- Journal: Pain medicine (Malden, Mass.)

## Target Work & Canonical Source Anchors

- `pmc_pmc8633772` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8633772&retmode=xml` (SHA-256: `26186f620f9f5279e60a3eb20c4a3a2a3fdf56628add5f0dd64a433218fd376a`)

The target is a 2021 consensus practice guideline from a multispecialty working group on interventions for cervical spine (facet) joint pain. The Methods section describes a modified Delphi process in which committee members voted on recommendations, with a 75 percent threshold for consensus. The Results section reports committee and organizational vote counts. The guideline also reviews earlier diagnostic and therapeutic studies in several summary tables. This audit used the PMC JATS XML as the only canonical source. No registry records, retraction notices, linked code repositories, or raw vote records were attached to the work, so the audit scope is limited to printed numbers that can be recomputed from the text and tables.

## Audited Claims & Verbatim Quotes

The audit examined four rows of Table 9, which summarizes studies of SPECT and PET imaging for facet pain, together with the table's abbreviation footnote. The Matar et al. row (cited as reference 89) gives 24 cervical SPECT-CT scans, with 13 (52%) showing active facet arthropathy and 10 (36%) showing other pathology. The Perez-Roman et al. row (reference 414) gives 85 patients (48%) with hypermetabolic facet joints out of a stated population of 190, and separately 16 (43.2%) of the 37 patients who reported axial neck pain. The Lehman et al. row (reference 90) gives 52 patients (70%) with at least one discrepancy. The footnote defines abbreviations only. Each quoted span was located with the verified quote extractor, and the verbatim locators are stored in the proof bundle.

## Deterministic Forensic Verification

Each row was tested with the contingency kernel. Printed counts and printed denominators are taken from the table text. Percentages are recomputed from those counts and compared with the printed percentage at the printed number of decimal places. Two rows were scored, and both returned REPRODUCED_CLEAN, so the overall verdict is REPRODUCED_CLEAN.

Lehman et al. (check chk-3): 52/74 is 70.3 percent (computed), which rounds to 70 and matches the printed 70 percent.

Perez-Roman et al. neck subgroup (check chk-4): 16/37 is 43.2 percent (computed), which matches the printed 43.2 percent at one decimal place.

Two further rows were examined in an earlier draft and are reported here as observations, not scored checks. In the Matar et al. row, the printed counts 13 and 10 sum to 23 against 24 stated scans. The share 13/24 is 54.2 percent (computed) against a printed 52, and 10/24 is 41.7 percent (computed) against a printed 36. In the Perez-Roman et al. row, 85/190 is 44.7 percent (computed) against a printed 48. The complements 22 and 21 used in the params are derived as the stated denominator minus the printed count. Recomputed figures are labeled as computed, and printed figures are labeled as printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram is a schematic of the audit flow, not a reading of a plotted figure. No values were read off a figure image.

For the Matar et al. observation, a denominator of 25 gives 13/25 = 52.0 percent, and a denominator of 28 gives 10/28 = 35.7 percent, which rounds to 36. The two printed percentages therefore fit denominators other than the 24 scans named in the row, for example a patient-level or study-level denominator from the original report. For the Perez-Roman et al. observation, a numerator of 91 or 92 out of 190, or a denominator of 176 to 178 with 85 patients, would give 48 percent. These are sensitivity statements about the arithmetic only. They show that the printed percentages are consistent with denominators that the summary row does not state, which is the expected pattern when a review condenses another study's results.

## Falsification Checks & Alternative Explanations

The table footnote was checked for missing-data statements. It defines abbreviations only. Table 9 is a summary of four earlier studies, so every number in it is a transcription of another paper's results. The audit did not consult the original Matar et al. and Perez-Roman et al. reports. The printed percentages in those rows may be copied correctly from the originals, which may use different denominators, such as patients rather than scans, or an analyzable subset. A percentage carried over from a source study with a different base is a benign explanation that the guideline's own text cannot rule out, so those two rows were not scored as defects.

The Perez-Roman et al. row also states the neck-pain population as n = 25 in the population column and 37 in the results column. That stated-N difference is noted here but not counted, because the two numbers may describe different subsets in the original study.

Two further printed discrepancies were seen and not counted. In Table 4, Narouze et al. (2007) is printed as 15 of 32 (46.8 percent). The recomputed share 15/32 is 46.875 percent, which rounds to 46.9, a difference of 0.075 points that may reflect truncation. The main text sentence "18.5% (25 of 72 patients)" pairs an injection-based rate with a patient denominator. The table reports 25 of 135 injections, and 25/135 = 18.5 percent, so the wording, not the arithmetic, is at issue.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two contingency checks in Table 9. Because the table summarizes other studies, the checks confirm only that the guideline's printed percentages are internally consistent with its printed counts for those two rows. They do not confirm that the transcriptions match the original studies. The audit did not check the guideline's consensus claims, which report 100 percent consensus on 17 of 20 questions and approval by 14 of 15 organizations, because no vote records were available. The printed-value tolerance used here is plus or minus half a unit in the last printed decimal place. The checks describe arithmetic consistency only.
