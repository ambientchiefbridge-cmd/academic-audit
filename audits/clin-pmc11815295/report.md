# Audit Report: Detecting Deception and Ensuring Data Integrity in a Nationwide mHealth Randomized Controlled Trial: Factorial Design Survey Study.

- Work ID: `clin-pmc11815295`
- Track: `clinical-trials`
- DOI: `10.2196/66384`
- PMCID: `PMC11815295`
- Journal: Journal of Medical Internet Research
- Registry: ClinicalTrials.gov NCT05194228

## Target Work & Canonical Source Anchors

- `pmc_pmc11815295` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11815295&retmode=xml` (SHA-256: `9160db3c5449a5193673c4cd8f4e765e4abd3a9eaf2ceab378eca353098e6506`)
- `ctgov_nct05194228` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05194228` (SHA-256: `935e3ba60041d5cf9adb0334ebf6f8a504d8935a85673efd07a9372697b42e06`)

The paper describes the recruitment and deception-screening steps of the Exemplar study, a remotely delivered 2 x 2 x 2 x 2 x 2 factorial trial of smartphone survey designs. Facebook advertisements led to a REDCap prescreener, and eligible prescreeners went on to a screening and enrollment call. The paper reports four tables (Tables 1 and 2 list the deception-detection steps; Tables 3 and 4 give counts, percentages and demographics). The registry record is a current JSON export and was not retrieved as an archived snapshot.

## Audited Claims & Verbatim Quotes

The audited claims are the counts and percentages in Table 3 (screening outcomes), Table 4 (demographics by deception status) and the Results and Abstract paragraphs that restate them. The Results state that 5236 Facebook screener clicks led to 1928 eligible prescreeners, of whom 501 (26%) were flagged at the prescreener stage and 18 (1%) at the call, leaving 1409 eligible and 485 randomly assigned. Each of these is checked against its own counts.

Three text statements do not reproduce. The Results give "195 (15.3%) out of 1928 were duplicates of previously eligible individuals". The same paragraph says "1409 individuals remained eligible after deception detection steps 1-8 were implemented", while the Discussion says that steps 1-8 "resulted in 26% (501/1928) of the eligible sample being excluded", which leaves 1427. The screening-call sentence gives "invalid address (5/18, 27.7%)", and Table 3 prints "Invalid address 5/18 (27.8)".

## Deterministic Forensic Verification

The check set contains 13 checks: 10 checks that reproduce and 3 discrepancies that were sealed. Every percentage in Tables 3 and 4 was recomputed from its printed count and denominator and rounded to the printed decimals. All 10 checks that reproduce used the printed counts and column totals.

Table 3 counts reconcile as partitions. 5236 screener clicks equal 1689 incomplete, 1619 ineligible and 1928 eligible. The 1928 eligible equal 501 flagged at the prescreener, 18 flagged at the call and 1409 remaining. The 501 flagged equal 301 duplicates, 156 invalid addresses, 2 invalid phone numbers and 42 other or no reason. The 18 at the call equal 6 invalid phone, 6 duplicates, 5 invalid addresses and 1 automated program. All nine percentages in these rows reproduce at the printed decimals: 60.1, 31.1, 0.4, 8.4, 33.3, 33.3, 27.8, 26 and 1.

Table 4 reproduces in full. For each block (ethnicity, race and biological sex), the three column totals are 501 (prescreener), 18 (call) and 485 (fully enrolled), and each printed percentage equals its count over its column total at one decimal. The race block for the fully enrolled column sums to 485 (7 + 13 + 93 + 1 + 342 + 29), and the prescreener column sums to 501 (9 + 16 + 191 + 1 + 265 + 19). The call column sums to 18 (0 + 0 + 10 + 0 + 7 + 1).

Sealed discrepancies. (1) The duplicate sentence: 195/1928 = 10.11%, which rounds to 10.1, not the printed 15.3. The only whole count over 1928 that rounds to 15.3 is 295 (295/1928 = 15.30%). (2) The steps 1-8 sentence: 501 excluded plus 1409 remaining is 1910, not the 1928 eligible screeners. The gap of 18 equals the number flagged later at the screening call, so 1409 is the count after all checks. (3) The call percentage: with a denominator of 18, no whole count gives 27.7% at one decimal; 5/18 = 27.78%, which rounds to 27.8. All three are reported as discrepancies in the inventory, and each has a counterfactual summary in the next section.

Rows not sealed. Text percentages that reproduce were checked by hand and not sealed as separate rows, as was the call row's 1/18 (5.6%): 83.8% (28,948/34,552) of EMAs, 96.6% (397/411) follow-up, 1.5% (3/202) identifier-check errors, 98.5% (199/202), 3.4% (65/1928) who declined the identifier item, and 0.6% (3/485) post-enrollment identifier errors. The text's 1% (18/1928) and 10.7% (206/1928) were also checked. The 'nonduplicate' label in the Results is inconsistent with the duplicate count and is listed as inconclusive in the inventory, not sealed.

Numbers that could not be sealed. The text's 206 (10.7%) "marked as potentially deceptive" differs from the 501 flagged in Table 3, but the sentence lists it beside the duplicates as a separate group, so the two are not the same quantity; 295 (the count that the printed 15.3% implies) plus 206 equals 501. Table 3's non-duplicate reasons add to 200 (156 + 2 + 42), not 206, and its duplicate row is 301, not 195 or 295. The text does not define its two groups by the Table 3 rows, so these pairs are not sealed as matched comparisons. The Table 1 timings of 8.5 and 9.5 weeks do not reproduce from the Results dates (59 and 65 days, or 8.4 and 9.3 weeks) or from the registry start date of 30 November 2021 (58 and 64 days). The registry record prints an enrollment of 416 (ACTUAL), against 485 in the paper; the paper does not say which count the registry field tracks. The follow-up percentage 96.6% uses a denominator of 411 that the paper does not explain. The age means and standard deviations in Table 4 cannot be tested: no printed range bounds the age distribution, and no individual ages are available. Each of these is in the inventory with its reason.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the duplicate sentence, the printed 15.3% implies 295 out of 1928, and the paper's own 206 and 501 would then reconcile (295 + 206 = 501). Table 3 prints 301 duplicates (60.1% of 501), which is a different count, so the printed duplicate figures do not agree with one another under any single reading; the difference of 6 between 301 and 295 is a separate question. The count printed in the text, 195, is not reproduced by any denominator the paper prints (195/501 = 38.9%, 195/485 = 40.2%, 195/18 = 1083%). Its percentage, 15.3%, requires a denominator near 1275 (the range that rounds to 15.3 is about 1270 to 1279), which the paper does not print.

For the steps 1-8 sentence, 1928 - 501 = 1427 would remain after the prescreener checks. The printed 1409 needs the 18 people flagged at the call to be removed as well (501 + 18 + 1409 = 1928). Replacing "steps 1-8" with "all deception checks" would resolve the sentence, and a later Results sentence uses that wording for the same 1409.

For the call percentage, the rounding bound is 0.05 at one decimal, so the printed 27.7 must lie within 27.65 to 27.75. No whole count k from 0 to 18 gives k/18 in that range; the candidates are 27.78 (5/18) and 22.22 (4/18). The printed count 5 therefore agrees with 27.8 and not with 27.7. Each of the three discrepancies affects one text statement and none changes a table cell or the headline 26% figure.

The mechanism diagram shows the counts as printed in Table 3, with the three text statements that differ marked against them.

## Falsification Checks & Alternative Explanations

The four partition checks and the percentage checks were each run on every row of the table that they cover, and none of the printed values was excluded. The Table 4 blocks were run as whole blocks with their three column totals, so a missing category in any column would have appeared as a column-sum failure. No column sum failed.

For the duplicate sentence, the alternatives considered were: (a) a different denominator, none of which is printed and none of which gives 15.3% from 195; (b) a rounding of 10.1% printed as 15.3%, which is not a rounding error at any precision; and (c) a typographical error in the count, where 295 would reproduce the percentage and the paper's 501 total. Option (c) is the most likely reading. The paper does not state a correction and Table 3 prints 301, so the count cannot be confirmed from the paper itself.

For the steps 1-8 sentence, the alternatives considered were: (a) 1409 refers to a later stage than the one named, which the 18 call exclusions support and which makes the stage label the error; and (b) a different starting number, which is not supported, because both sentences use the 1928 eligible screeners. Reading (a) explains the gap but leaves the printed sentence wrong.

For the call percentage, the alternatives were a denominator of 19 or 20 (neither printed), a truncation rather than rounding (which would print 27.7 for 5/18 only if the exact value were below 27.75, which 27.78 is not), and a different count (4 of 18 gives 22.2, and 6 gives 33.3, so neither matches). None reproduces 27.7 with any printed count.

Unstated methods were not treated as findings. The paper says "Descriptive statistics were calculated" and names no test, so no p value or test was recomputed. The enrollment and timing discrepancies are not sealed because the paper does not state which count the registry tracks or how the week counts were calculated.

## Limitations & Scope of Verdict

This audit covers the text, Tables 1 to 4 and the registry record in the source snapshot. The Supplementary material was not available in the cache, and the registry record is a current export rather than an archived snapshot taken at registration. No individual-level data were available, so no check tests a mean or standard deviation from raw responses.

The checks are arithmetic consistency checks on printed counts and percentages. They do not test whether the deception-detection procedure identified the correct individuals, whether the counts were produced by the procedure described, or whether any exclusion was justified. The paper itself states that its sensitivity and specificity are unknown.

The verdict is FINDING_CONFIRMED on 3 sealed discrepancies in the text. Each one is a single statement that conflicts with a printed count or rounds differently, and none changes a table cell, a printed total or the headline 26% figure. The remaining 10 checks reproduce. Items listed as inconclusive or untested in the inventory carry their reasons there and do not support the verdict.
