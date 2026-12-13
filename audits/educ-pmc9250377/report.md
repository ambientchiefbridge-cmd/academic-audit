# Audit Report: A Revised Measure of Acceptance of the Theory of Evolution: Introducing the MATE 2.0

- Work ID: `educ-pmc9250377`
- Track: `education-policy`
- DOI: `10.1187/cbe.21-05-0127`
- PMCID: `PMC9250377`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc9250377` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9250377&retmode=xml` (SHA-256: `5fb8b108cc235c93a339593fa78bb8b7cdf3f24cb48580f4ed3983987525fc90`)

The target study is a 2022 instrument-development paper on the Measure of Acceptance of the Theory of Evolution (MATE). It reports qualitative cognitive interviews with 62 undergraduates on the original MATE, which the Results describe as the sample used to revise the items. It then reports cognitive interviews with 29 students on the revised instrument (MATE 2.0), and a psychometric validation with 2,881 students. The audit used only the JATS full-text XML from the anchor above. The supplemental material, including the demographic survey and interview protocol, was not reviewed. The only tabular numbers that could be recomputed are in Table 1, the demographic characteristics of the 62-person sample, which is the sole recomputable table in the paper.

## Audited Claims & Verbatim Quotes

The Methods state that the interview sample was recruited across religious affiliations, levels of acceptance and levels of evolution knowledge, and that students completed a brief demographic survey at the end of each interview. The Results state that the sample comprised 62 students (verbatim: "we interviewed a total of 62 students for this portion of the study"). Table 1 prints counts and whole-number percentages for gender identity, race and ethnicity, religious affiliation, evolution education exposure, interview-based acceptance, and academic year.

The gender block reads, verbatim from the source: "Man 19 (31) Non-religious (atheist, agnostic, nothing) 32 (52) Woman 43 (69)". The exposure and academic-year blocks read: "Rejection 5 (8) Low 18 (29) Academic year None 8 (13) Lower-level (first-year, sophomore) 27 (44) Upper-level (junior, senior) 35 (56)". Each quote was extracted with the verified quote tool. The table text is flattened by the source, so the five blocks are interleaved in the XML, and each check's quote is the verified window containing its counts.

## Deterministic Forensic Verification

Five contingency checks were run. Each check takes the printed counts of one block of Table 1 and tests whether each printed whole-number percentage equals the rounded value of count divided by 62, the sample size stated in the Results. All values below are derived by recomputation from printed counts. The printed counts and the stated N come from the paper; no figure image was used.

- chk-t1-gender-percentages: 19 of 62 = 30.65 (printed 31) and 43 of 62 = 69.35 (printed 69). Result: REPRODUCED_CLEAN.
- chk-t1-religion-percentages: eight categories sum to 62. Derived values 51.61, 3.23, 30.65, 4.84, 1.61, 1.61, 4.84 and 1.61 round to the printed 52, 3, 31, 5, 2, 2, 5 and 2. Result: REPRODUCED_CLEAN.
- chk-t1-race-percentages: seven categories sum to 62. Derived values 24.19, 4.84, 16.13, 1.61, 1.61, 45.16 and 6.45 round to the printed 24, 5, 16, 2, 2, 45 and 6. Result: REPRODUCED_CLEAN.
- chk-t1-exposure-percentages: four categories sum to 62. Derived values 32.26, 25.81, 29.03 and 12.90 round to the printed 32, 26, 29 and 13. Result: REPRODUCED_CLEAN.
- chk-t1-academic-year-percentages: 27 and 35 sum to 62. Derived values 43.55 and 56.45 round to the printed 44 and 56. Result: REPRODUCED_CLEAN.

The rounding bounds for the closest cases are shown here. The race value 4 of 62 gives 6.45, which is 0.05 below the 6.5 boundary, and the printed 6 is therefore the only admissible integer. The academic-year value 27 of 62 gives 43.55, which is 0.05 above the 43.5 boundary, so the printed 44 is the only admissible integer.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is arithmetic. If the printed percentages were computed from the printed counts and the stated N of 62, each printed integer should be the rounded quotient. That holds for all 23 printed percentages in the five blocks above. Under an alternative denominator of 63, seven printed percentages in those blocks would fail to round correctly, including gender (19 of 63 = 30.2, printed 31), so 62 is the only denominator consistent with the gender, race, religion, exposure, and academic-year blocks together.

The interview-based acceptance block is the single exception examined. Its printed percentages (75, 5, 6 and 8) round correctly from the counts 47, 3, 4 and 5 under a denominator of 63, but not under 62, for which the Full acceptance cell gives 75.81 and would print as 76. The four counts sum to 59, not 62.

## Falsification Checks & Alternative Explanations

The acceptance-block percentage is a single-cell mismatch of 0.81 point against the stated N of 62, and the other three cells of that block round correctly under 62. The text and the other cells therefore contradict the printed 75, which places it in the single-cell typo category. It was not counted as a finding.

The counts in the same block sum to 59 of 62. The table footnote states only that percentages may not add to 100 because of rounding, and it does not mention missing or unclassified interviews. Three unclassified participants would be a missing-data gap that the paper does not disclose. This is recorded as unresolved and was not counted as a finding, because the paper does not state the classification rule and no total is printed for the block.

Text statements were not counted. The Results state that five of nine non-Christian students said they would answer differently with "my religion's account of creation", but Table 1 lists ten participants with non-Christian religious affiliations. The denominator for the follow-up question is not disclosed, so the difference is not asserted. The round-two statements (for example, 10 percent of 29 students for items 3 and 8, and 14 percent for item 5) are consistent with counts of 3 and 4 of 29, but the counts themselves are not printed, so they were not checked as claims. The Cohen's kappa of 0.81 and the psychometric results from 2,881 students cannot be recomputed from the printed text.

## Limitations & Scope of Verdict

The verdict covers five percentage-rounding checks on the demographic blocks of Table 1, together with the stated N of 62 in the Results. It does not assess the qualitative coding, the interrater agreement (kappa 0.81), the round-two interview counts, the psychometric analyses, the item-level results, or the supplemental survey and protocol, none of which were available as recomputable tables in the audit inputs. The verdict is limited to internal arithmetic consistency of the printed demographic summary and makes no claim about the validity of the MATE 2.0 as a measure.
