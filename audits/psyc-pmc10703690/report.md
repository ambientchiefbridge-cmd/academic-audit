# Audit Report: Multi-ancestry genome-wide association study of cannabis use disorder yields insight into disease biology and public health implications

- Work ID: `psyc-pmc10703690`
- Track: `psych-behavior`
- DOI: `10.1038/s41588-023-01563-z`
- PMCID: `PMC10703690`
- Journal: Nature Genetics (2023)

## Target Work & Canonical Source Anchors

The audited work is a 2023 Nature Genetics genome-wide association study of cannabis use disorder (CanUD). It combines European (EUR), African (AFR), admixed American (AMR) and East Asian (EAS) ancestry datasets from the Million Veteran Program (MVP), PGC, deCODE, iPSYCH2, Mass General Brigham BioBank and Yale-Penn cohorts. The canonical source used is the PMC JATS XML record, retrieved as `pmc_pmc10703690`. The quantitative content checked is Table 1 (Demographics), together with the sample-size sentences of the Methods and Results text that repeat its totals. Table 2 (lead SNPs by ancestry) and the four figure images were examined for consistency but were not used as reconciliation inputs. The supplementary tables and the MTAG, TWAS, and Mendelian randomization outputs were not parsed.

Table 1 has 24 rows (a case line and a control line for each cohort and each block total), with totals and effective sample sizes, grouped by ancestry and cohort. The EUR block contains five cohorts (PGC with deCODE, MVP, iPSYCH2, MGB, and Yale-Penn 3). The AFR block contains three (PGC, MVP, and Yale-Penn 3). The AMR and EAS blocks each contain one MVP cohort. The table then gives totals for EUR and AFR.

## Audited Claims & Verbatim Quotes

The Methods state the within-ancestry counts directly: "For within-ancestry meta-analyses, there were 42,281 EUR cases with 843,744 controls, and 19,065 AFR cases with 104,143 controls." The Results state the EUR total as "a total sample of 886,025 EUR participants across five datasets (Table 1 ; 42,281 cases and 843,744 controls)" and the AFR total as "In the AFR meta-analysis of 123,208 participants across three cohorts (19,065 cases and 104,143 controls)".

Each quoted figure above is the printed value that the corresponding Table 1 total is checked against. The Methods also state the multi-ancestry total as "1,044,620 total participants of EUR, AFR, AMR and EAS ancestries". That figure is examined in the falsification section below.

## Deterministic Forensic Verification

All values were read from the printed table or text at their printed precision, which is integer counts for cases, controls, and totals. No value was read off a figure image. Derived values are sums, differences, and formula results computed from the printed integers.

Six column sums were tested as exact integer reconciliations. Each sums the cohort rows of one block and compares the result with the printed block total.

- EUR cases: 14,522 + 22,260 + 4,733 + 456 + 310 = 42,281, which matches the printed EUR case total. Check `chk-1`.
- EUR controls: 298,941 + 423,587 + 95,657 + 24,088 + 1,471 = 843,744, which matches the printed EUR control total. Check `chk-2`.
- AFR cases: 3,848 + 14,946 + 271 = 19,065, which matches the printed AFR case total. Check `chk-3`.
- AFR controls: 5,897 + 97,580 + 666 = 104,143, which matches the printed AFR control total. Check `chk-4`.
- EUR totals: 313,463 + 445,847 + 100,390 + 24,544 + 1,781 = 886,025, which matches the printed EUR total. Check `chk-5`.
- AFR totals: 9,745 + 112,526 + 937 = 123,208, which matches the printed AFR total. Check `chk-6`.

Each cohort row also satisfies cases plus controls equal to its printed total. The cohort-level effective sample sizes were checked against the standard case-control formula 4 / (1/cases + 1/controls). Every cohort row matches its printed effective value within 0.5, which is the rounding half-unit for an integer.

The Table 1 subtotal columns for cases and controls reproduce exactly, and the Results text figures repeat them. The six counted checks are therefore exact.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The reconciliation mechanism is additive. A block total should equal the sum of its cohort rows. Because every count is an integer, the exact-equality test has no rounding allowance. A single cohort count changed by one unit would produce a difference of one, which the exact test would flag. The six counted checks sum to the printed totals with zero difference, so none of them is near a flag boundary.

The total effective sample sizes do not follow the same additive rule. Summing the cohort effective values gives 160,844 for EUR, whereas the printed EUR total is 161,053, a gap of 209. For AFR, the cohort effective values sum to 61,927, whereas the printed AFR total is 64,460, a gap of 2,533. Both printed totals equal the formula applied to the summed case and control totals. Computed, 4 / (1/42,281 + 1/843,744) = 161,053.4 and 4 / (1/19,065 + 1/104,143) = 64,459.7. These totals are therefore consistent with a calculation from summed counts, and they are not counted as reconciliation failures.

## Falsification Checks & Alternative Explanations

Each non-reconciling printed value was tested against plausible alternative denominators and rounding bounds. None was counted as a finding.

First, the multi-ancestry total. The Methods give 1,044,620 total participants. The sum of the four ancestry totals printed in Table 1 is 886,025 + 123,208 + 38,289 + 6,843 = 1,054,365. The difference is 9,745, which equals the printed PGC AFR total exactly. The gap therefore disappears if the PGC AFR cohort is excluded from the multi-ancestry sum. The Methods state that the AFR meta-analysis combines the MVP, PGC, and Yale-Penn cohorts, and the paper does not disclose a separate exclusion for the multi-ancestry analysis. Because the gap disappears under an exclusion the paper does not disclose, it is recorded as a discrepancy and not counted.

Second, the total effective sample sizes discussed above. Under the alternative of summing study-level effective sizes, the EUR and AFR totals do not reconcile. Under the alternative of applying the formula to summed counts, both reconcile within rounding. The second denominator is plausible, so the discrepancy is not counted.

Third, the GWAS-equivalent sample size. The Results state that the GWAS-equivalent sample size of 200,762 augments the effective sample size of 161,053 "by 20%". The ratio 200,762 / 161,053 gives an increase of 24.7%. The quantity 1 - 161,053 / 200,762 gives 19.8%, which rounds to the printed 20%. The printed figure reconciles under the alternative denominator of the augmented total, so it is recorded and not counted.

Fourth, the lead-SNP positions in Table 2. Four rows carry positions that are exact multiples of one million: rs2189010 at 7:114000000, rs10986600 at 9:128000000, rs200595759 at 10:119000000, and rs34554234 at 11:113000000. The other positions carry full digits. This is a printed-truncation pattern and is not counted.

Fifth, the effect-direction string for rs78561048 in Table 2 has three symbols for the four ancestry columns. This is a single-cell formatting irregularity that the table itself does not resolve, and it is not counted.

A reconciling count is also noted. Table 2 lists 22 EUR P values at or below 5 x 10^-8, which matches the 22 EUR genome-wide significant loci in the Results. The match depends on counting the entry printed as 5.00 x 10^-8 as significant. Under a strict inequality the count would be 21. This boundary dependence is recorded and not counted.

No whole-row duplication was found in Table 1 or Table 2. The cohort rows have distinct counts, and no cloned value tuple was flagged.

## Limitations & Scope of Verdict

The verdict is limited to the integer reconciliations of the printed Table 1 sample counts and to the consistency of the Methods and Results sentences that repeat those counts. The verdict does not assess the genetic association results, the heritability estimates, the genetic correlations, the Mendelian randomization estimates, the TWAS and fine-mapping outputs, or the multi-trait analysis. None of those outputs is recomputed here, because the printed values do not include the standard errors or test statistics that a deterministic recomputation would need.

The supplementary tables were not parsed, so any cohort-level detail or sensitivity analysis located there is outside this audit. The figure images were not read, and no statement in this report depends on a value read from a figure. Derived values in this report are sums, ratios, differences, and formula results computed from printed integers, and they are labelled as derived.
