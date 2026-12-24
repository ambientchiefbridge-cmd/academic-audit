# Audit Report: Comparing the health of non-binary and binary transgender adults in a statewide non-probability sample.

- Work ID: `nutr-pmc6711503`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0221583`
- PMCID: `PMC6711503`
- Journal: PloS one

**Correction (2026-12-23): this audit was first published as reproducing cleanly; it now reports a finding.** The first version described most of the mismatches below but left them out of the verdict as typing errors or small differences. Twelve of them cannot be explained by rounding or by the imputation method the paper describes, and they are now sealed as checks 7 to 18. The five original clean checks still agree, and check 6 is new.

## Target Work & Canonical Source Anchors

- `pmc_pmc6711503` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6711503&retmode=xml` (SHA-256: `109fee72d790577d205c96c4e4b6d8a274bcba1b2dd9829539d77491b65a1a8d`)

The paper compares 185 non-binary and 267 binary transgender adults, 452 in total, from a 2013 survey in Massachusetts. It has five data tables and no data figures. Each table prints a count and a percentage for each group and for the total sample, so most rows can be checked against themselves.

## Audited Claims & Verbatim Quotes

- Table 4: "Yes, Sexual Abuse Only 25 13.5 28 10.6 1.18 (0.91, 1.55) 0.215 0.31 (0.98, 1.76) 0.074 53 11.8".
- Table 3: "Within 2 Years 44 25.4 30 11.5", with a total of "54 17.1".
- Table 5: "Self-Harm, Lifetime 93 50.2 152 46.8", with a total of "218 48.2".
- Table 5: "AUDIT-C Hazardous Drinking 72 44.7 92 38.3", with a total of "164 36.3".
- Table 2: "Legal Name Change 29 15.7 153 59.5", with a total of "182 40.3".
- Methods: "the data were multiply imputed", and "Five imputations with accompanying appropriate diagnostics were conducted".

## Deterministic Forensic Verification

| Check | Printed | Recomputed | Result |
| --- | --- | --- | --- |
| 1 to 3. Mean age, age of realization, family support | 32.60, 14.0, 1.72 | 32.60, 14.00, 1.72 | agree |
| 4 and 5. Sexual orientation, survey mode | all counts and shares | same | agree |
| 6. Depressive distress, aOR | 1.42 (1.14, 1.77) | midpoint 1.42 | agrees |
| 7. Sexual abuse only, aOR | 0.31 (0.98, 1.76) | midpoint 1.31 | estimate is outside its interval |
| 8. Wellness visit within 2 years, total | 54 | 44 + 30 = 74 | differs by 20 |
| 9. Self-harm, binary | 152 (46.8), total 218 | 56.9 %, sum 245 | count, share and total conflict |
| 10. Legal name change, binary | 153 (59.5) | 57.3 % | differs by 2.2 points |
| 11. Non RX hormones, total | 45 (10.7) | 10.0 % | differs by 0.7 |
| 12. Discrimination, binary | 68 (25.2) | 25.5 % | differs by 0.3 |
| 13. Current medical affirmation, total | 249 (54.9) | 55.1 % | differs by 0.2 |
| 14. Affirmation missing, total | 24 (5.5) | 5.3 % | differs by 0.2 |
| 15. AUDIT-C, total | 36.3 from 44.7 and 38.3 | 40.9 % | total is below both groups |
| 16. Social affirmation, total | 76.1 from 67.4 and 81.9 | 75.97 % | differs by 0.13 |
| 17. Moderate nonconformity, total | 29.4 from 35.2 and 25.6 | 29.53 % | differs by 0.13 |
| 18. Childhood abuse, total | 45.7 from 43.8 and 46.8 | 45.57 % | differs by 0.13 |

Checks 15 to 18 weight the two group percentages by 185 and 267 and compare the result with the total. Rounding can explain a gap of at most 0.1.

The odds ratios printed in Tables 1 to 5, 122 in all, were run through the interval test used in check 7. Only the sexual abuse row was flagged.

## Counterfactual Mechanism & Sensitivity Analysis

![Printed and recomputed values](diagrams/mechanism.svg)

In three rows, one changed number would restore agreement:

- An adjusted odds ratio of 1.31 would sit at the center of the interval 0.98 to 1.76, would fit p = 0.074, and would be close to the crude value of 1.18.
- A wellness-visit total of 74 fits the printed 17.1 %, because 74 of 433 respondents is 17.1 %. The number of missing answers would then be 19. The printed "Missing n = 39" fits a total of 54.
- A self-harm count of 125 fits both the printed total (93 + 125 = 218) and the printed 46.8 %.

The paper does not confirm these readings. For AUDIT-C, the group percentages fit bases of 161 and 240, while the total fits 452. The group shares and the total share were therefore probably not computed on the same base. With all respondents as the base, the shares would be 38.9 % and 34.5 %.

## Falsification Checks & Alternative Explanations

Multiple imputation is the main alternative. If each percentage is an average over five completed datasets and each count is that average rounded, a percentage can differ slightly from its printed count. The allowance is half a person: 0.27 points for the non-binary group, 0.19 for the binary group and 0.11 for the total, plus rounding. Every single percentage inside that allowance was left unsealed. Examples are public insurance (34, printed 18.6 against 18.4) and mental health treatment (76, printed 41.3 against 41.1). Checks 9 to 14 fall outside it. Checks 16 to 18 use only percentages, and averaging over imputations does not disturb the weighted relation between groups and total.

A smaller base was tested for legal name change. The value 59.5 % fits 153 of 257, but the total in the same row, 182 of 452, uses everyone.

The medical intervention rows have a footnote base of 50, 199 and 249. Hormones for the non-binary group (45, printed 91.8 %) would be 90.0 % on 50, and chest procedures (16, printed 33.3 %) would be 32.0 %. The printed values fit bases of 49 and 48. Averaging of both count and base over imputations could also give them, so these cells are described and not sealed. The non-prescription hormone and silicone rows sit in the same block, but their group percentages use the full 185 and 267.

The wellness-visit percentages use 173, 260 and 433 respondents, which fits the missing answers noted in that block.

## Limitations & Scope of Verdict

The verdict covers printed arithmetic. The paper's main comparisons rest on adjusted models that could not be re-estimated without the data and code. The sexual abuse estimate is not among the differences named in the abstract, and its interval and p-value both indicate no significant difference. The abstract does report higher hazardous alcohol use. Its adjusted odds ratio of 1.24 (1.01, 1.52) is consistent with its interval, and the direction is the same on either base. The crude and adjusted odds ratios were not recomputed from counts, because the crude models also include survey mode. The authors link a public dataset, which was not analysed here. This report does not state how any difference arose.
