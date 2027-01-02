# Audit Report: FinnGen provides genetic insights from a well-phenotyped isolated population

- Work ID: `psyc-pmc9849126`
- Track: `psych-behavior`
- DOI: `10.1038/s41586-022-05473-8`
- PMCID: `PMC9849126`
- Journal: Nature (published 2023-01-18)

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central full-text XML for PMC9849126, cached on the audit host and read through the JATS text. The article reports a genome-wide association study of 224,737 FinnGen release 5 participants, a replication in Estonian and UK biobank data, and a fine-mapping analysis of 1,932 end points. Table 1 lists 30 previously unreported associations. Figure 3 and the coding-variant paragraphs report counts and percentages over the 493 unique associations that carry a lead variant. Crossref lists a correction to this article dated 2023-02-24 (DOI 10.1038/s41586-023-05837-8); it is recorded in the prior scrutiny field and was not examined for content. The supplementary tables and Supplementary Methods were not retrieved, so nothing in them was checked. Table 1 is the only printed table.

## Audited Claims & Verbatim Quotes

The audited statements are the percentages and counts in the Results text that can be recomputed from printed numbers. The enrichment figure used to support the paper's conclusion is "We observed that 82 (57.3%) of the 143 low-frequency (MAF < 5%) lead variants were enriched by more than twofold in Finland compared with NFSEE populations." The PIP 0.2 sensitivity sentence reads "enriched, 30 out of 77 (35.8%); non-enriched, 11 out of 58 (18.9%)". The ancestry paragraph reads "3,676 out of 224,737 (1.63%) outliers were removed". The coding-variant paragraph reads "we observed a coding variant in 42% (34 out of 89) of the associations" and, for the non-enriched group, "21.7% (13 out of 60)". The previously unreported count reads "702 out of 841 (84%)". Each quotation is stored in the check records with its source locator.

## Deterministic Forensic Verification

Percentage and count rows were recomputed by script. 17 rows were run, 12 matched their printed value at the printed decimals, and 5 missed. The 5 misses are 702 of 841 printed as 84% (computed 83.47%), 30 of 77 printed as 35.8% (computed 38.96%), 34 of 89 printed as 42% (computed 38.20%), 11 of 58 printed as 18.9% (computed 18.97%, which rounds to 19.0), and 3,676 of 224,737 printed as 1.63% (computed 1.6357%, which rounds to 1.64). All values above were computed from printed counts. The printed percentages are taken as printed; none of them is a weighted or adjusted estimate.

10 checks were sealed. 7 fail: chk-01 (702 of 841, 84%), chk-02 (30 of 77, 35.8%), chk-03 (34 of 89, 42%), chk-04 (11 of 58, 18.9%), chk-05 (3,676 of 224,737, 1.63%), and chk-06, a count sum in which the two low-frequency subgroups 89 and 60 total 149 against the stated base of 143, and chk-10, a text value against Table 1. 3 pass: chk-07 (82 of 143, 57.3%), chk-08 (864 of 1,838, 47%), and chk-09 (13 of 60, 21.7%). The 1-decimal half unit is 0.05 and the 0-decimal half unit is 0.5; a computed value more than one half unit from its printed value is a miss.

Check chk-10 compares the Results text with Table 1 for rs748670681, the intron variant in TNRC18. The text says "The variant is enriched by 114-fold in the Finnish population compared with the NFSEE population." Table 1 prints 115.0 for the same ratio. The gap is 1 and the combined tolerance is 0.55. The odds ratios and P values that the text gives for this variant in inflammatory bowel disease and ankylosing spondylitis match Table 1. The psoriasis P value is 1.1 x 10^-13 in the text and 1.2 x 10^-13 in Table 1, which is inside the rounding tolerance.

The rows that matched and were not sealed are 73 of 493 (14.8%), 369 of 2,733 (13.5%), 75 of 493 (15%), 69 of 143 (48%), 19 of 38 (50%), 6 of 15 (40%), 4 of 27 (14.8%), 123,579 of 218,792 (56.5%), and 165,448 of 224,737 (73.6%). Each matched the printed value, so each is recorded as explained in the inventory rather than sealed.

Items that could not be tested as checks are listed in the inventory with their reasons. The 88% and 11% comparison of novel and known loci has no printed base. The Fisher exact P of 4.29 x 10^-17 has no printed two-by-two counts. The sentence on 44 coding variants gives 18.7% of "the 95% credible sets". 44 of the 235 loci is 18.72%, which matches, while 44 of the 298 credible sets named in the same paragraph is 14.77%, which does not. The number of 95% credible sets is not printed, so the base is not stated and the row is not sealed. Table 1 prints no confidence intervals, so its odds ratios could not be tested against one.

## Counterfactual Mechanism & Sensitivity Analysis

For chk-01, the printed 84% is reproduced by any count from 703 to 710 of 841. The printed 702 is therefore one count short of the rounding boundary. For chk-02, no whole count over 77 gives 35.8% at one decimal; a base of 67 with 24 counts or a base of 53 with 19 counts gives 35.8%. For chk-03, the printed 42% is reproduced by 37 of 89 (41.6%, which rounds to 42). For chk-04, no whole count over 58 gives 18.9%. For chk-05, the printed 1.63% is reproduced by counts from 3,652 to 3,674 of 224,737; the printed count 3,676 is two counts above that range. These are the counts that the printed percentages imply, computed from the rounding bounds of each printed value.

The kernel tolerance sets the sensitivity thresholds. A percentage at 0 decimals is a miss beyond 0.5, at 1 decimal beyond 0.05, and at 2 decimals beyond 0.005. Under a truncation convention instead of rounding, chk-01 would read 83% and chk-05 would read 1.63%. Under truncation chk-05 would pass, which is why it is reported as a rounding slip and not a larger defect. The sums in chk-06 depend on the base of 143, which is the count of low-frequency lead variants stated in the preceding paragraph. If the base were 149, the sum would close, but the paper prints 143 in that sentence and 82 enriched of those 143 in the preceding paragraph, which does not match 89 enriched.

The headline of the paper rests on the 30 associations in Table 1 and on the enrichment of low-frequency variants. The enrichment figure (82 of 143, 57.3%) reproduces, and the non-enriched figure (13 of 60, 21.7%) reproduces. The failing items are narrative percentages and counts in the Results text, so the headline conclusions are not affected by the checks recorded here, and the headline_finding_impact is set to does_not_affect_headline. The figure in the diagram shows this flow.

The mechanism diagram is at `diagrams/mechanism.svg`.

## Falsification Checks & Alternative Explanations

For the five percentage failures, the Results paragraphs and the Fig. 3 note were read for a footnote, a missing-data rule, or an adjustment. None was found. The text prints no table for these counts, and the Fig. 3 note concerns removal from plots only.

For chk-06, the Fig. 3 note says that 25 associations with a coding variant at PIP below 0.05 were removed from the plots. Removal lowers plotted counts. It cannot produce a plotted sum of 149 against a base of 143, so it does not explain the gap. No missing-data rule is stated for the low-frequency subset.

For chk-01, a denominator change would need to be stated in the paper to be a benign explanation. The paper states 841 as the genome-wide significant count, and the count 702 is the unreported subset, so the pair is the same population. No other denominator is stated.

For chk-05, the base of 224,737 is the printed post-quality-control count. The sentence also says 3,676 outliers were removed from that count, and 224,737 minus 3,676 minus 5,780 equals 215,281, not 218,957. The paper does not state whether the outliers lie inside the 5,780 removed, so the base is ambiguous. The printed percentage was tested against the printed base as stated, and the result is reported as a rounding slip.

Several quantities were left unsealed because the text does not fix them: the 88% base, the Fisher exact P, the 1 x 10^-16 permutation P, and the abstract's 148 coding variants. Each is listed in the inventory with its reason. No claim in this report depends on them.

## Limitations & Scope of Verdict

The verdict covers the Results text percentages and counts that could be recomputed from printed numbers, and the Table 1 values for rs748670681 that the text repeats. The other Table 1 odds ratios and P values cannot be recomputed from printed numbers, so they are not verified. The Supplementary Tables and Supplementary Methods were not retrieved. The correction listed by Crossref was recorded but its content was not examined. No claim about the genetic findings themselves, their biology, or their replication was tested. The seal covers the checks listed in the proof, and the counts in this report come from the check script after its last run: 17 percentage rows run, 12 matched, 5 missed, 10 checks sealed, 7 failing, 3 passing.
