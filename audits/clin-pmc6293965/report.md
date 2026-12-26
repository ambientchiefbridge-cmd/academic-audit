# Audit Report: Independent and combined effects of improved water, sanitation, and hygiene, and improved complementary feeding, on child stunting and anaemia in rural Zimbabwe: a cluster-randomised trial.

- Work ID: `clin-pmc6293965`
- Track: `clinical-trials`
- DOI: `10.1016/s2214-109x(18)30374-7`
- PMCID: `PMC6293965`
- Journal: The Lancet. Global health (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6293965` (`jats_xml`): main-text JATS record for PMC6293965, cached for this audit.

The paper is a cluster-randomised 2 x 2 factorial trial in two rural districts of Zimbabwe. It compares water, sanitation and hygiene (WASH) and infant and young child feeding (IYCF) interventions with standard of care, and reports length-for-age, weight, haemoglobin, stunting, anaemia and infant illness at 12 and 18 months. The audited material is the six printed tables and the narrative figures in the results text. The cached record includes one supplementary entry, which was not retrieved, and the trial protocol and statistical analysis plan were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and integer percentages in Tables 1, 2, 4, 5 and 6, the denominators shown beside them, and a small set of narrative figures in the results text. Each percentage is a printed count over a printed denominator, with the percentage rounded to the printed precision. The footnote to Table 1 states the reporting convention: "Data are n or n (%), unless otherwise specified." The footnote to Table 1 also explains that the number of mothers completing the baseline visit is smaller than the number with livebirths, because of loss between consent and baseline. The footnote to Table 2 describes the denominator for delivery fidelity as "the number of children who provided 18-month outcomes".

The failing cells are these.

- Table 1, married, IYCF-plus-WASH column: "958/998 (10%)", where the counts give 96.0%.
- Table 2, Water Guard deliveries, combined WASH column: "47232/52656 (80%)". The counts give 89.7%, and they do not equal the two arms combined (724/918 and 799/991, or 1,523 of 1,909). The same count and denominator are printed for completed intervention modules in this column.
- Table 2, open defecation, non-WASH column: "50/6276 (1%)". The two non-WASH arms print 1,088/2,407 and 1,057/2,789, or 2,145 of 5,196 (41%). The printed cell repeats the combined WASH cell beside it. The Results text says "compared with 41% in non-WASH groups".
- Table 2, Nutributter consumed, combined IYCF column: "1111/1407 (79%)". The two IYCF arms print 634/668 and 645/714, or 1,279 of 1,382 (93%). The printed cell repeats the one in the row above. The Results text says "93% of children in the IYCF groups".
- Results text, treated drinking water: "1197 (87%) of 1372 women in the WASH groups". Table 2 prints 1197/1377, and the arms (650 and 727) sum to 1,377.
- Table 4, underweight: the No WASH group is printed as n = 1765. The two arms print 875 and 888, which sum to 1,763, the figure Table 3 prints for weight-for-age.
- Table 4, stunting, IYCF row: "249 (28·0%)" of 891, where the count gives 27.946%. This one is not sealed.

Narrative figures were also checked by hand. The text reports 198 (5%) postnatal infant deaths; 198 of the 3,989 liveborn infants analysed is 4.96%. The abstract and text report stunting falling from 620 (35%) of 1,792 to 514 (27%) of 1,879; these give 34.6% and 27.4% and match Table 4. The abstract reports anaemia falling from 245 (13·9%) of 1,759 to 193 (10·5%) of 1,845, which reproduces, and Table 4 also prints 193. The Results text prints 194 (11%) of 1,845 for the same group. The two arms (81 and 112) sum to 193. The gap of one child is inside the tolerance of the matched-claim check, so it is listed here as unsealed.

## Deterministic Forensic Verification

Seventeen checks are sealed: five pass and twelve are findings. Seven are contingency checks covering 311 cells whose printed counts, denominators and percentages were bound; 309 percentages reproduce and 2 do not. The other ten compare combined groups with their arms, or the text with Table 2.

- chk-1 (finding): Table 1, married, IYCF-plus-WASH column. Printed 10% against 96.0% from 958 of 998. Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
- chk-2 (finding): Table 2, Water Guard deliveries, combined WASH column. Printed 80% against 89.7% from 47,232 of 52,656. Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
- chk-3: Table 1, all other integer percentages (122 cells across the four arms).
- chk-4: Table 2, all other integer percentages (118 cells). This tests each percentage against the count beside it, so the two repeated cells pass here and fail in chk-10 to chk-15.
- chk-5: Table 4, integer percentages in the stunting, severe stunting, anaemia, underweight and wasting blocks (40 cells).
- chk-6: Table 5, integer percentages (7 cells).
- chk-7: Table 6, integer percentages (22 cells).
- chk-8 and chk-9 (findings): Water Guard, combined WASH. Count 47,232 against 724 + 799 = 1,523; denominator 52,656 against 918 + 991 = 1,909.
- chk-10 and chk-11 (findings): open defecation, non-WASH. Count 50 against 1,088 + 1,057 = 2,145; denominator 6,276 against 2,407 + 2,789 = 5,196.
- chk-12 and chk-13 (findings): Nutributter, combined IYCF. Count 1,111 against 634 + 645 = 1,279; denominator 1,407 against 668 + 714 = 1,382.
- chk-14 (finding): open defecation in the non-WASH groups, 41% in the text and 1% in Table 2.
- chk-15 (finding): supplement consumption in the IYCF groups, 93% in the text and 79% in Table 2.
- chk-16 (finding): denominator for treated drinking water in the WASH groups, 1,372 in the text and 1,377 in Table 2.
- chk-17 (finding): underweight, No WASH group size, 1,765 against 875 + 888 = 1,763.

Rows run: 96 table rows across Tables 1, 2, 4, 5 and 6 were parsed for percentages. Every combined-group count and denominator in Table 2 for which both arms are printed, and every one in Tables 3, 4 and 6, was also compared with its two arms. Only the three Table 2 rows and the one Table 4 group size above miss. The Table 3 combined means and SDs reproduce by hand from the arms within rounding.

Unsealed cells. Seven Table 2 cells in the completed-module row print counts with a space as thousands separator (for example 14 664/16 523). The kernel cannot bind a spaced integer, so these were checked by hand, and each reproduces. One Table 4 cell (stunting, IYCF, 28·0%) uses a middle-dot decimal separator, which the kernel cannot bind. By hand it gives 27.946%, which rounds to 27.9 at one decimal, not 28.0, so the cell misses and is listed as unsealed.

Print-format points: one Table 2 cell prints a double percent sign (46 269/51 581 (90%%)), which reproduces to 90% by hand; one Table 2 cell (185/660 (28%) is missing a closing parenthesis; and several cells print "&lt;1%" or "&gt;99%" as bounds. The Table 2 cell for a handwashing station with water and rubbing agent in the standard-of-care arm reads "6 (3%)" with no printed denominator.

The adjusted differences in Table 3 and the relative-risk and interval columns of Table 4 were not sealed. They come from models whose inputs are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed denominator of 998 is in line with the other cells in the Married row (850/894, 852/892, 886/933), and those three cells print 95% or 96%. A percentage of 96 would fit the counts. For the printed 10% to be right, the denominator would have to be near 9,580, which no arm supports.

For chk-2, chk-8 and chk-9, the printed 80% is what the two arms give (1,523 of 1,909 is 79.8%), and the Results text says nearly 80% received the planned deliveries. The count and denominator are therefore the values that do not belong; they equal the completed-module cell in the same column. Replacing them with 1,523/1,909 clears all three checks.

For chk-10, chk-11 and chk-14, replacing 50/6276 (1%) with 2,145/5,196 (41%) clears all three checks and matches the text. For chk-12, chk-13 and chk-15, replacing 1111/1407 (79%) with 1,279/1,382 (93%) does the same. In all three rows the arm-level cells are internally consistent and the text agrees with the arms, so the errors are confined to the combined cells.

For chk-16, 1,197 is 87% of either 1,372 or 1,377, so the percentage is unaffected. For chk-17, 157 is 9% of either 1,763 or 1,765.

For the unsealed stunting cell, the printed 28·0% is 0.054 percentage points above the value computed from 249 of 891. No other denominator is printed for that row.

## Falsification Checks & Alternative Explanations

For chk-1, no denominator printed in the row gives 10% for a count of 958. For chk-2, no denominator in the row gives 80% for a count of 47,232.

For the combined-group checks, the alternative is that a combined column covers something other than the two arms named in its heading, or excludes some participants. The Table 2 footnote rules this out: "The combined WASH group comprised the two WASH-containing groups, whereas the non-WASH group comprised the two groups not including WASH." It defines the combined IYCF group in the same way. The other rows agree: every other combined count and denominator with both arms printed equals the exact sum of its arms. Missing data would lower a combined count, not raise 1,523 to 47,232. The table footnotes state one denominator rule for the whole block and give no exception for these rows. For chk-17, the Table 4 No WASH group is SOC plus IYCF in every other block, and Table 3 prints 1,763 for the same measure.

For the text comparisons, the text cites Table 2 beside the open-defecation and supplement figures and describes the same groups and visit. The drinking-water sentence gives the same count of 1,197 as Table 2, so it describes the same women.

For the passing percentage checks, the kernel uses the printed counts and denominators directly, so there is no alternative denominator to test. The printed percentages are integers, and the rounding test accepts the kernel's rounding variants at the printed precision.

Each passing cell's count, denominator and percentage are bound to the quote of the same table row, and the verifier requires each printed token to appear in that quote.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the narrative figures listed above. It does not test the adjusted differences in Table 3, the relative risks and intervals in Table 4, or the randomisation and cluster analysis. The supplement and statistical analysis plan were not retrieved. The findings are errors in table cells and one text denominator. They concern baseline status, delivery, uptake and one secondary-outcome group size, and they do not bear on the trial's primary growth and haemoglobin conclusions, whose models were not recalculated here.
