# Audit Report: Effects of COVID-19 on College Students' Mental Health in the United States: Interview Survey Study.

- Work ID: `psyc-pmc7473764`
- Track: `psych-behavior`
- DOI: `10.2196/21279`
- PMCID: `PMC7473764`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc7473764` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7473764&retmode=xml` (SHA-256: `43e4dbb0ad21ece9e793ec0c388558362dcba5fa8aa10e9b4a2585ff319aba2d`)

The target is a 2020 interview-survey study of undergraduate students at one Texas university system. The Results state that 266 students were recruited, 17 withdrew, and 249 participated. Three graduate students and 51 participants with missing data were excluded, leaving 195 analysed participants. Table 1 (demographics), Table 2 (Perceived Stress Scale-10 item means) and Table 3 (qualitative theme counts) are present in the canonical JATS XML as text tables, so their printed values were read directly from the source. The precheck found no supplement files, no trial registration, no retraction flag, and no correlation matrix. The editorial metadata lists three handling editors.

## Audited Claims & Verbatim Quotes

Claim A, Table 1 composition (locator `.//table-wrap[@id='table1']`): "Participants (N=195)"; "Male 84 (43.1) Female 111 (56.9)"; "Freshmen 24 (12.3) Sophomore 33 (16.9) Junior 70 (35.9) Senior 68 (34.9)"; and the ten-row major block from "Agriculture & life science 10 (5.1)" to "Not specified 4 (2.1)".

Claim B, participant flow (`.//body`): "Of the 266 university students initially recruited by the undergraduate researchers, 17 retreated and 249 participated in this study"; and "data from 195 participants were used in the analysis".

Claim C, PSS scoring rule (`.//body`): "A total PSS score per participant was calculated by first reversing the scores of the positive items (4-7, 9, and 10) and then adding all the ten scores."

Claim D, PSS totals (`.//table-wrap[@id='table2']` and `.//body`): "Overall PSS scores 18.8 (4.9)"; "The mean PSS score for the 195 participants was 18.8 (SD 4.9)".

Claim E, counseling use (`.//body`): "Among those who perceived increased stress and anxiety, only 10 (5%) used mental health counseling services."

## Deterministic Forensic Verification

Rows run: 3. Rows sealed: 3. The three rows are the categorical variables of Table 1: sex (chk-1), academic year (chk-2) and college major (chk-3). Each row is a contingency check that confirms the printed counts sum to the stated N of 195 and that each printed percentage reproduces from its count and denominator at one decimal. All three sum to 195. Sibling-variable rule: all three Table 1 variables were run, and no sibling fails its count sum.

Outside the kernel I computed 82 count-and-percentage pairs drawn from Table 1, Table 3 and the Results text. 79 reproduce at the printed precision. Three do not reproduce under the strict one-decimal rule, and they are listed below. Also reproduced by arithmetic but not sealed, because they are text reconciliations rather than Table 1 count sums: participant flow (266 minus 17 is 249; 249 minus 3 minus 51 is 195); the text split 138 + 39 + 18 = 195 with 71%, 20% and 9%; and 106 + 70 + 19 = 195 with 54%, 36% and 10%.

Near-threshold rows, listed for review. (a) College major, "Education and human development 12 (6.1)": 12/195 is 6.154, which lies 0.004 point outside the one-decimal interval for 6.1. (b) College major, "School of public health 5 (2.5)" and "Science 5 (2.5)": 5/195 is 2.564, which lies 0.014 point outside the interval for 2.5. These three values fit the printed-truncation pattern and are below the 0.2-point threshold, so they are not counted as findings. They are omitted from the percentage list of chk-3 so the strict comparison does not flag them; their counts remain in the sum. (c) Suicidal thoughts, "6 participants (38%)" of 16: 6/16 is exactly 37.5, printed as 38; this is consistent with round-half-up. (d) Text "54%": 91/167 is 54.49, which reproduces as 54 but sits 0.01 below the rounding threshold.

Table 2, PSS scoring, not counted. The ten printed item means, scored as the Data Analysis section states (items 4 to 7, 9 and 10 reversed as 4 minus score), sum to 23.4. Each printed item mean carries a rounding half-width of 0.05, so the stated-scheme sum lies between 22.9 and 23.9. The printed overall mean of 18.8 lies at least 4.1 points below that range. The unreversed sum of the printed item means is 18.6, which lies within rounding of 18.8. The printed overall value is therefore reproduced only if the table displays the positive items after reversal, or if the total was summed without reversal. The paper states neither. Under the brief's rule for mismatches that disappear under a scheme the paper does not rule out, this is recorded here and not counted as a finding.

Table 3, not sealed. Subtheme counts reproduce against their stated denominators of 177 (own health) and 173 (concentration). Examples: 76/177 is 42.9 (printed 43%); 79/173 is 45.7 (printed 46%); 5/173 is 2.9 (printed 3%). These are frequency counts with no inferential statistic.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a printed count n with denominator 195, the derived percentage is 100n/195. A printed one-decimal value is inside rounding tolerance when the derived value lies within 0.05 of it. The kernel's flag rule requires a difference greater than two half-units, which is 0.1 point at one decimal. The three values in the near-threshold list differ from their derived values by 0.054, 0.064 and 0.064 point, so none meets that flag rule. Excluding them from the percentage list of chk-3 therefore changes nothing about the sum conservation result.

For the PSS scale, the stated-scheme sum is 23.4 (range 22.9 to 23.9) and the unreversed sum is 18.6 (range 18.1 to 19.1). The printed total of 18.8 is reproduced only by the unreversed sum. The numerical value of the printed total is the quantity affected.

For the counseling statement, 10/195 is 5.1 (printed 5%), whereas 10/138 is 7.2. The printed figure reproduces only with 195 as the denominator, although the sentence introduces the subgroup of 138. The sentence is therefore ambiguous about its denominator, and this is recorded, not counted.

## Falsification Checks & Alternative Explanations

1. Alternative denominator for Table 1. The sex percentages reproduce with 195, the analysed N stated in both the Results and the Table 1 header. With 249, the pre-exclusion count, 84/249 is 33.7 and does not match the printed 43.1. The alternative denominator therefore does not explain the table.
2. Alternative scheme for the PSS total. The Table 2 mismatch disappears if the table shows reversed positive items, or if the overall total was summed without reversal. Both readings are consistent with the printed numbers, and the paper does not rule them out. It is therefore recorded, not counted.
3. Overlapping coping categories. The positive coping subcategories (18, 7, 4 and 2, sum 31) exceed the printed total of 30 (29%). Overlap, in which one participant uses more than one method, would allow this, and the paper does not state that categories are exclusive, so this is not counted. The negative coping categories (10, 7, 5 and 2, sum 24) and the hobby categories (31, 22, 7, 5, 4, 2 and 2, sum 73) sum exactly to their printed totals.
4. Mixed denominators in the suicidal-thoughts paragraph. "5% (10/16)" uses 5% of 195 with a count from a subgroup of 16. Each figure is consistent with its stated denominator.
5. Printed truncation pattern. The values 6.1 and 2.5 in the major block match the truncated rather than rounded digit, as described in the near-threshold list above.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to arithmetic reconciliation of the Table 1 counts and their printed one-decimal percentages, across three sealed checks. It does not test the PSS means or standard deviations, because no item-level data are in the bundle. It does not test the qualitative theme counts beyond percentage arithmetic, and it does not assess the qualitative coding. Raw interview data, the codebook and any PSS scoring output are not in the bundle. The Table 2 item-to-total mismatch lies outside the three sealed checks. It is recorded above for review and not sealed as a finding, because it depends on a scoring convention that the paper does not state. This report makes no claim about intent.
