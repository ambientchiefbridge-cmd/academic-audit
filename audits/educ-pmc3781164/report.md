# Audit Report: Adolescent health and high school dropout: a prospective cohort study of 9000 Norwegian adolescents (the Young-HUNT)

- Work ID: `educ-pmc3781164`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0074954`
- PMCID: `PMC3781164`
- Journal: PloS one (2013)

**Correction (2026-12-23): this audit was first published as reproducing cleanly; it now reports a finding.** The first version listed several Table 1 percentages that did not match their counts but left them out of the verdict as typing errors. Two of them have no explanation in the paper and are now sealed as checks 7 and 8. The first version also read the Missing lines in Table 1 as counts of 0 to 7 participants. They are percentages, and that reading has been corrected below.

## Target Work & Canonical Source Anchors

The target is a cohort analysis of 8,873 adolescents from the Young-HUNT 1 survey (1995 to 1997) linked to the Norwegian National Education Database, with a secondary analysis of 698 siblings whose school outcomes differed. The source is the PMC JATS full text, `pmc_pmc3781164`, with SHA-256 `648a13e1d53ba15db346daf6d0716c5986c949063563c2243bcbd29d96bdb29e`. All tables were read from the structured XML.

The cohort counts agree with one another. The Methods state that 8,949 adolescents completed the questionnaire and that 76 were excluded (8, 4, 4, 30 and 30, which sum to 76). That leaves 8,873, the Table 1 total. The abstract gives the population as 8950, which fits 8,949 rounded to the nearest ten.

## Audited Claims & Verbatim Quotes

- Table 1, Male row: "Male 4463 (50) 1628 (50) 330 (53)". The columns are the total cohort, all siblings, and siblings with different outcome.
- Table 1, somatic disease: "1 or more 1813 (20) 676 (21) 160 (22) Missing (0) (0) (0)".
- Table 1, column sizes: "Observations 8873 3256 698".
- Table 1 footnote: "Figures are numbers (percentages), unless stated otherwise."
- Table 2 odds ratios: "2.20 (1.64 to 2.95)", "4.18 (1.11 to 15.7)", "1.42 (1.25 to 1.62)" and "2.13 (1.88 to 2.43)".

## Deterministic Forensic Verification

| Check | Printed | Recomputed | Result |
| --- | --- | --- | --- |
| 1. Adjusted OR, obesity | 2.20 (1.64 to 2.95) | midpoint 2.1995 | agrees |
| 2. Within-family OR, obesity | 4.18 (1.11 to 15.7) | midpoint 4.1746 | agrees within rounding |
| 3. Adjusted OR, somatic symptoms | 1.42 (1.25 to 1.62) | midpoint 1.4230 | agrees |
| 4. Crude OR, concentration | 2.13 (1.88 to 2.43) | midpoint 2.1374 | agrees within rounding |
| 5. Dropout, total cohort | 1488 (17) | 16.77 % | agrees |
| 6. Male, total cohort | 4463 (50) | 50.30 % | agrees |
| 7. Male, discordant siblings | 330 (53) | 47.28 % | differs by 5.7 points |
| 8. Somatic disease, discordant siblings | 160 (22) | 22.92 %, rounds to 23 | differs by 1 after rounding |

Checks 1 to 4 test whether the printed ratio is the geometric midpoint of its interval. All 24 odds ratios in Table 2 were run through the same test and none was flagged. Checks 5 to 8 divide the printed count by the printed column size.

## Counterfactual Mechanism & Sensitivity Analysis

![Printed and recomputed values](diagrams/mechanism.svg)

For check 7, a printed 53 % of 698 siblings requires 367 to 373 males. The printed count is 330. If 330 is right, the percentage should read 47. The other 368 siblings make up 52.7 %, which rounds to 53, so the printed percentage matches the share of females. That is one possible source of the mismatch. The paper does not confirm it.

For check 8, a printed 22 % requires 151 to 157 siblings. The printed count is 160, and the correct rounding is 23 %.

## Falsification Checks & Alternative Explanations

A smaller denominator from missing answers was tested first. The Male row has no Missing line, and the total cohort and all-sibling cells in that row match their full column sizes. For 330 to be 53 %, the denominator would have to be 617 to 628, which would mean at least 70 siblings of unknown sex in a register-linked cohort. The Missing line for somatic disease is 0 in all three columns. Removing participants would also raise 22.9 %, not lower it.

Four other cells do not match the full column size, but the printed table leaves room for an explanation, so they are described here and are not sealed:

- Somatic symptoms, all siblings: "1118 (35)" is 34.3 % of 3,256. The Missing line is 3 %. Leaving those siblings out gives about 35.4 %, which rounds to 35.
- Traditional family, total cohort: "6418 (74)" is 72.3 % of 8,873. The Missing line is 2 %. Leaving those participants out gives about 73.8 %, which rounds to 74.
- Maternal education: "4404 (49.5)" is 49.63 %, and "835 (25.5)" is 25.64 %. Both fit rounding to the nearest half point, as does the Missing entry of 0.5.

The first explanation is not used evenly. Other cells in the same rows match only the full column size, and the table does not say which denominator applies to which cell.

## Limitations & Scope of Verdict

The verdict covers printed arithmetic in Tables 1 and 2. Both sealed differences are in a descriptive table for the sibling subsample. The regression results, including the headline risk differences of 3.6 % to 11.7 %, are not computed from these percentages, and nothing here shows that they are wrong. The models could not be re-estimated without individual data.

The Table 4 median odds ratios are within 0.03 of the values given by the usual latent-variable formula. The paper does not print its variance formula, so that comparison is not a test. This report does not state how any difference arose.
