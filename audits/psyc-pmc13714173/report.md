# Audit Report: Breaking the Silence: A Mixed Methods Analysis Unveiling Barriers to Mental Health Service Use in Breast Cancer Survivors With Clinically Significant Distress

- Work ID: `psyc-pmc13714173`
- Track: `psych-behavior`
- DOI: `10.1002/pon.70599`
- PMCID: `PMC13714173`
- Journal: Psycho-oncology

## Target Work & Canonical Source Anchors

The target is a mixed-methods paper in Psycho-oncology. Its quantitative phase is a secondary analysis of baseline survey data from 384 early-stage breast cancer survivors who had clinically significant fear of cancer recurrence and were enrolled in a randomized trial (NCT05364450). Its qualitative phase is eight focus groups with 24 survivors who reported persistent distress and no mental health service use. The paper reports the prevalence of distress, the use of mental health services in the prior three months, and survivor-informed barriers and suggestions.

The canonical source anchors used for this audit are listed below. The PMC full text supplied every printed number that was checked. The ClinicalTrials.gov record supplied the registration dates used in the registry-timing note.

- `pmc_pmc13714173` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13714173&retmode=xml` (SHA-256: `f3b811382bb610677f79ea8addc58bc4bc64b3ab6d3904a0b0a274bd55e1d889`)
- `ctgov_nct05364450` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05364450` (SHA-256: `aa94444e7271977d63dd11a20775502c8f65ab82be1359913c86f1ecd0b0b594`)

The anchors were fetched and hashed at scaffold time, and this audit did not re-fetch them. The Supporting Information tables (S1 Tables 1A to 12A) were not present in the cache, so the test statistics that the text cites from those tables could not be recomputed. Figure images were not opened, and the paper contains no figure elements in its JATS file.

## Audited Claims & Verbatim Quotes

The audit tested the printed counts and percentages in the baseline demographic table (Table 2), the focus-group demographic table (Table 3), and the mental-health service use figure in the Results text. Each quoted passage below was extracted with the repository quote tool.

- Table 2, race block, with the header "Race (n = 378), n (%)": "White 309 (81.75%)" and "Black or African American 53 (14.02%)".
- Table 2, ethnicity block: "Hispanic or Latino/a 6 (1.63%)".
- Table 2, cancer stage block with footnote a: "IA/IB (stage 1) 234 (60.16%)", "IIA/IIB (stage 2) 123 (32.03%)", and "IIIA (stage 3) 30 (7.81%)". Footnote a reads: "Study inclusion criteria limited participants to Stage I-IIIA breast cancer; therefore, Stage 0, Stage IIIB/IIIC, and Stage IV categories were not represented and are omitted from the table."
- Results, mental health service use: "Of the 298 (77.81%) survivors who reported at least one clinically significant distress score (including FCR) at baseline" and "only 61 (20.47%) used any MHS in the preceding 3 months".
- Table 3, focus-group demographics with header "N = 24": "Unable to work due to health/disability 2 (8.33)" and "Partnered 13 (54.17)".
- Methods: "categorical variables were summarized by frequencies (relative frequencies in percentage)".

## Deterministic Forensic Verification

Eight deterministic checks are recorded in proof.json, and all eight reproduced at the printed precision, so the overall verdict is REPRODUCED_CLEAN. A ninth comparison, on the cancer-stage row, does not reconcile and is reported below as an uncounted discrepancy.

The eight clean checks were these. Race in Table 2 (309, 53 and 16 of 378) reproduced as 81.75, 14.02 and 4.23 percent, and the three counts sum to 378. Ethnicity (6 and 362 of 368) reproduced as 1.63 and 98.37 percent. Partner status (262 and 121 of 383) reproduced as 68.41 and 31.59 percent. Employment (185, 29, 88, 30 and 52 of 384) reproduced as 48.18, 7.55, 22.92, 7.81 and 13.54 percent, and the five counts sum to 384. Income (254, 100 and 27 of 381) reproduced as 66.67, 26.25 and 7.09 percent, and the three counts sum to 381. In Table 3, employment (15, 1, 3, 2 and 3 of 24) reproduced as 62.50, 4.17, 12.50, 8.33 and 12.50 percent, and partner status (13 and 11 of 24) reproduced as 54.17 and 45.83 percent. The text figure of 61 of 298 reproduced as 20.47 percent.

The uncounted discrepancy concerns the cancer-stage row of Table 2. The three printed counts sum to 387 (234 + 123 + 30), which exceeds the stated total N of 384 by 3, a ratio of 1.0078. The printed 60.16 percent for stage I does not match its count: 234 of 384 is exactly 60.94 percent. The kernel also reports that no integer denominator makes a count of 234 round to 60.16 at two decimals. The other two printed percentages are consistent with a denominator of 384 (123 of 384 is 32.03 percent; 30 of 384 is 7.81 percent).

The printed values are the numbers in the paper. The derived values are my computations from the printed counts. The rounding bounds stated here were computed, not asserted: a count of 234 would need a denominator between 388.93 and 388.99 to yield 60.16 percent at two decimals, and no whole number falls in that range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path each comparison follows. A printed count and its stated denominator give an exact percentage. The printed percentage is compared with that exact value at the printed number of decimals, and the counts are compared with the stated total.

For the stage row, the printed 60.16 percent would be reproduced by a count of 231 out of 384, since 231 divided by 384 is 60.156 percent. A count of 231 would also make the three stage counts sum to 384, which matches the stated N. This is a derived observation. It identifies one value that would reproduce both printed quantities, and it does not establish which value the authors intended. The value that reproduces the printed count of 234 at the printed denominator would be 60.94 percent, which the paper does not print.

Sensitivity to the denominator was checked. If the stage row used the 383 partner-status denominator, 234 of 383 would be 61.10 percent, which also differs from 60.16. The 384 denominator is the one that reproduces two of the three printed stage percentages, and it is the N printed in the table header. Under that denominator the stage row cannot be reconciled with its printed count without a change in the count, and no whole-number denominator reconciles the count with the printed percentage.

## Falsification Checks & Alternative Explanations

The footnote a of Table 2 states that Stage 0, Stage IIIB/IIIC and Stage IV were not represented and are omitted. This footnote removes the possibility that the stage row was meant to be incomplete because of unlisted categories, since the inclusion criteria restricted participants to stages I to IIIA. The footnote therefore supports an expectation that the stage counts should total the stated N. The table abbreviations define n as a frequency count or a variable-specific sample size if less than N, which means that a variable with missing responses would show a smaller n in its header. The stage row is not labeled with a variable-specific n, so the row is expected to sum to 384.

The most direct alternative explanation is that one of the printed counts was mis-transcribed. A count of 231 reproduces both the printed 60.16 percent and the stated total of 384, so a single-digit transcription slip explains the whole row. Because that benign explanation cannot be excluded, the stage row is not counted as a finding. The data do not decide between a count of 234 and a count of 231, and the audit does not choose between them. A second alternative is that some participants were counted in more than one stage, which would require a footnote the paper does not contain. A third is that the percentage was computed from a different denominator. The denominator 383 gives 61.10 percent, and no integer denominator gives 60.16 percent for the count of 234.

The clean checks also carry falsification weight. The denominators used in the Table 2 and Table 3 rows match the n printed in each block header or the table N, and every complete row sums to its denominator. The text figure of 61 of 298 uses the denominator printed in the same paragraph.

Two additional values were examined and not counted. The months-since-diagnosis mean in Table 3, 34.59 (SD 18.12) with N = 24, is not reproducible if months are whole numbers: the two candidate sums give 34.58 (830 over 24) and 34.63 (831 over 24), and the GRIM test returns an arithmetic impossibility under that assumption. The paper does not state whether months are whole numbers or computed from dates, so this is recorded as an uncounted discrepancy. The same variable in Table 2, 35.98 (SD 66.35) with n = 369, is consistent with integer sums from 13,275 to 13,278.

The second uncounted group concerns statistics that cannot be recomputed from the cached material. The Spearman correlation of 0.631 between FCR and psychological inflexibility, the chi-square and Fisher p-values for the associations with service use (anxiety p = 0.0030, depression p = 0.0015, PTS p = 0.0387), and the Poisson rate ratios are cited from Supporting Information tables. Those tables were not in the cache, and the main text does not print the counts or the sample sizes needed to recompute them. The percentages for anxiety (22.28), depression (23.32) and PTS (25.64) do not state their denominators in the text, so they were not checked.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers that were recomputed from the cached PMC full text. It does not evaluate the study design, the qualitative coding, the choice of measures, or the interpretation of the findings. The quantitative phase is a secondary analysis of a trial's baseline survey, and the qualitative phase used a purposive subset of 24 participants.

The registration timing was recorded for context. The ClinicalTrials.gov record lists a study start date of 2021-08-17 and a first submission date of 2022-05-03. The interval from start to first submission is 259 days, which matches the precheck figure. The paper does not state its registration date, so this is recorded and not counted as a check.

The REPRODUCED_CLEAN verdict rests on the eight counted checks. The cancer-stage row is an arithmetic inconsistency between printed counts and the stated total that is consistent with a single transcription slip; it is disclosed here and not counted. No intent is inferred from it, and the audit does not establish which value the authors intended.
