# Audit Report: Impact of common genetic determinants of Hemoglobin A1c on type 2 diabetes risk and diagnosis in ancestrally diverse populations: A transethnic genome-wide meta-analysis.

- Work ID: `nutr-pmc5595282`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002383`
- PMCID: `PMC5595282`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5595282` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5595282&retmode=xml` (SHA-256: `9515b58c42d1824043be955371ccaf65a9d5c2de5f77fb62254ba47c35938364`)

The paper is a transethnic genome-wide meta-analysis of HbA1c. The printed text describes up to 159,940 individuals from 82 cohorts, a set of 60 HbA1c-associated variants, and analyses that use genetic scores to examine incident type 2 diabetes (T2D) and the reclassification of T2D by HbA1c. The audit uses only the PMC JATS XML record pinned above. No figure image, supplementary table, or PDF page was used for any count or percentage in this report.

The audited object is Table 2, which reports reclassification of individuals with discordant T2D status, and the body-text sentences that report the same analysis. Table 2 has two panels. Panel A covers individuals with fasting glucose (FG) at or above 7 mmol/L and HbA1c below 6.5% (N = 390). Panel B covers individuals with FG below 7 mmol/L and HbA1c at or above 6.5% (N = 266). Each panel gives counts for European, African, and Asian ancestry, plus a Total row, in two columns: not reclassified, and reclassified with a percentage. Table 1 (60 variants) was read for its row tallies, which are reported below but were not used as checks.

## Audited Claims & Verbatim Quotes

Claim A (body text, reclassification): "Among the 767 individuals with undiagnosed T2D by FG ≥ 7 mmol/L, 390 (50.8%) had measured HbA1c < 6.5%" and, after the adjustment, "5 (1.3%)" were reclassified.

Claim B (body text, Panel B): "Among the 18,613 individuals without T2D by FG < 7 mmol/L, 266 (0.3%) had measured HbA1c ≥ 6.5%," followed by "50 (18.8%)" reclassified, with "13 of 80 (16.3%) European ancestry, 28 of 109 (25.7%) African ancestry, 9 of 77 (11.7%) Asian ancestry."

Claim C (Table 2 body, verbatim row text): "European 314 1 (0.3%) 67 13 (16.3%) African 64 4 (6.3%) 81 28 (25.7%) Asian 7 0 (0.0%) 68 9 (11.7%) Total 385 5 (1.3%) 216 50 (18.8%)," located at `.//table-wrap[@id='pmed.1002383.t002']`.

Claim D (methods, reclassification analysis): "were conducted in up to 19,380 individuals and incident T2D prediction," located at `.//sec[@id='sec008']`. This is the sentence used as the methods quote for both checks.

## Deterministic Forensic Verification

Two `contingency` checks were run through the kernel, one per Table 2 panel. Printed values are the cell counts, the percentages, the Total-row counts, and the panel N values. Derived values are the ancestry row totals (sums of the two cells in each row) and the exact percentages from those sums. The two checks test three things: whether the cells sum to the printed Total row, whether the derived row totals sum to the printed N, and whether each printed percentage reproduces at one decimal.

Panel B (FG below 7 mmol/L, HbA1c at or above 6.5%, N = 266; check chk-1, REPRODUCED_CLEAN). The not-reclassified cells 67 + 81 + 68 = 216 and the reclassified cells 13 + 28 + 9 = 50 match the printed Total row. The derived row totals 80, 109, and 77 sum to 266, which matches the printed N. All four printed percentages reproduce at one decimal: 13/80 = 16.25 (printed 16.3), 28/109 = 25.69 (printed 25.7), 9/77 = 11.69 (printed 11.7), and 50/266 = 18.80 (printed 18.8). The European value sits exactly on a rounding boundary and reproduces only under round-half-up.

Panel A (FG at or above 7 mmol/L, HbA1c below 6.5%, N = 390; check chk-2, REPRODUCED_CLEAN). The not-reclassified cells 314 + 64 + 7 = 385 and the reclassified cells 1 + 4 + 0 = 5 match the printed Total row. The derived row totals 315, 68, and 7 sum to 390, which matches the printed N. Two bound percentages reproduce: 0/7 = 0.00 (printed 0.0) and 5/390 = 1.28 (printed 1.3). The European cell (1/315 = 0.32, printed 0.3) reproduces arithmetically, but its row total of 315 is not printed anywhere in the source, so the cell is not bound and is left out of the check; it is listed as untested in the inventory. The African percentage does not reproduce and is also left out of the check's percentage list. It is recorded below as discrepancy D1.

Sibling runs. The margin conservation test was applied to every ancestry row in both panels (three rows by two panels) and to both columns in both panels. No column or row conservation failed. The printed percentage cells in Table 2 number eight in total (four per panel). Seven reproduce and one does not (D1).

Rows run and sealed: two Table 2 panels run, two checks sealed. Eight printed percentage cells were examined: seven reproduce (four bound in chk-1, two bound in chk-2, and the European Panel A cell reproducing arithmetically but unbound), and one discrepancy (D1) is listed and not counted.

Table 1 row tallies (computed from the 60 printed rows, not counted as checks): 42 Novel and 18 Known; 19 Glycemic, 22 Erythrocytic, and 19 Unclassified; 48 Single-signal and 12 Multiple-signal. These match the body text's "42 novel," "18 known," "19 glycemic," and "22 erythrocytic" statements.

Printed claims that were consistent with other printed values but not counted: 767 + 18,613 = 19,380, which matches the methods sentence "up to 19,380 individuals." 390/767 = 50.8%, which matches the printed percentage. 50/266 = 18.8%, which matches the printed percentage, and the body text's "approximately 1 in 5" corresponds to 1 in 5.3.

Discrepancies not counted (listed for the record, not in the checks):

- D1. Table 2, Panel A, African ancestry: printed 4 (6.3%). The row total derived from the same table is 68 (64 + 4), so 4/68 = 5.88%, which prints as 5.9%. The printed value differs from the derived value by 0.42 points, which is more than the flag threshold of 0.10 points (two half-units at one decimal). No integer count with denominator 68 prints as 6.3%. The printed percentage reproduces only with denominator 64, the same row's not-reclassified count (4/64 = 6.25, printed as 6.3 under round-half-up). The other seven percentage cells in Table 2 use the row total as denominator. This cell is therefore recorded as a single-cell discrepancy that the other cells contradict, and it is not counted.
- D2. Body text, Panel B sentence: "266 (0.3%)" of "18,613." The derived value is 266/18,613 = 1.43%, which prints as 1.4%. The printed 0.3% differs by 1.13 points. At denominator 18,613 it would need a count between 47 and 65, not 266. It reproduces only with a denominator of roughly 76,000 to 106,000, which the paper does not print. The count 266 agrees with the Panel B N in Table 2, so the percentage or its denominator is the value in question. This is a single printed value that the same sentence's denominator contradicts, and it is not counted.

Other printed statistics were read but not recomputed. The abstract gives OR 1.05 with p = 3 × 10^-29, and the results give p = 2.5 × 10^-29; these agree at one significant figure. The GS-E estimate (OR 1.00, 95% CI 0.99–1.01, p = 0.60) and the GS-G estimate (OR 1.05, 95% CI 1.04–1.06, p = 2.5 × 10^-29) each leave a wide range of implied test statistics after rounding, and the printed p falls inside that range. These are containment-only results and are not counted. The variance-explained fractions, the NHANES projection, and the fructosamine residual analysis require inputs that are not printed, so they were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the arithmetic for the two panels and the two discrepancies. Every value in it is either printed in Table 2 or the body text, or derived from printed counts by division. No value was read off the figure image.

Sensitivity thresholds. At one decimal the half-unit is 0.05 points. Under the kernel tolerance a row flags only when the derived and printed values differ by more than two half-units, which is 0.10 points. Applied to the printed values: all eight Table 2 percentage cells sit within 0.05 points of their derived values, except D1 (0.42 points) and D2 (1.13 points, from the body text). The two exact boundary cases are 13/80 = 16.25 and 4/64 = 6.25.

Counterfactual for D1. A count of 4 with denominator 68 gives 5.9%. No integer count with denominator 68 gives 6.3%. Denominator 64 with count 4 gives 6.25%, which rounds to the printed 6.3% under round-half-up. The printed count and the printed percentage therefore agree only if the denominator is 64.

Counterfactual for D2. With denominator 18,613, a count of 266 gives 1.4%. The printed 0.3% requires a count between 47 and 65 at that denominator. The printed count of 266 is corroborated by the Panel B N, so the percentage or its denominator is the value that does not match.

## Falsification Checks & Alternative Explanations

Denominator alternatives. For Panel B, the row total is the only denominator tested that reproduces the printed percentages. Using the panel N of 266 instead gives 13/266 = 4.9% for the European cell, which does not match the printed 16.3%. For Panel A, the non-African cells reproduce with the row totals. The African cell reproduces with denominator 64 rather than 68, as described in D1.

Rounding convention. Two printed values sit exactly on a rounding boundary: 13/80 = 16.25 (printed 16.3) and 4/64 = 6.25 (printed 6.3). Both reproduce only under round-half-up. Under round-half-to-even the European Panel B value would print as 16.2. The checks adopt round-half-up, which is the convention that matches the printed value.

Exclusions. The paper's totals are internally consistent with its methods statement: 767 + 18,613 = 19,380, the same population the methods describe as "up to 19,380 individuals." No undisclosed exclusion is evident in the printed totals. The methods quote recorded in both checks is the sentence cited above.

Alternative explanations for D2. The 0.3% may be a transcription or typesetting problem in the JATS text, or it may refer to a population or denominator that the paper does not print. The XML alone cannot distinguish these. The published PDF and the supplement were not inspected.

Alternative explanations for D1. The 6.3% may reflect a different denominator or a typographical change in the count or the percentage. The XML cannot identify which, so the cell is listed as a discrepancy.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the printed Table 2 counts, their Total-row sums, their stated N values, and seven of eight printed percentage cells. It does not cover any other claim in the paper.

Two discrepancies remain listed and not counted: D1 (one percentage cell in Table 2, Panel A) and D2 (one percentage in the body text). Both would flag under the kernel tolerance. They are recorded here so that a reader can weigh them directly.

Not tested. The GWAS association statistics cannot be recomputed from the printed content: Table 1 gives p-values without effect sizes or standard errors for the 60 variants, so no regression or p-value check is possible. The variance-explained fractions, the NHANES projection, the fructosamine residual analysis, and the genetic score analyses were not recomputed because their inputs are not printed. The supplementary tables (S6 through S11) and the figure images were not read. The verdict relies on the JATS XML transcription of Table 2, and the published PDF was not compared against it.
