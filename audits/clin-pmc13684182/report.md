# Audit Report: 'Anything to Help Find a Cure' or 'It Doesn't Seem Worth It': an observational qualitative analysis using behaviour theory to understand motivation and barriers to observational cohort study participation.

- Work ID: `clin-pmc13684182`
- Track: `clinical-trials`
- DOI: `10.1136/bmjopen-2026-123913`
- PMCID: `PMC13684182`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

- `pmc_pmc13684182` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13684182&retmode=xml` (SHA-256: `c609ad5292d16e9f911711388db7c064b151b2ce65cebf81f35c0a8363a28d29`)
- `ctgov_nct04609072` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04609072` (SHA-256: `43bd67bab20f2ec5db250cad3e4fd3a6387a5572addb42fe85a4dd07d0931bec`)

The paper is a qualitative analysis of 1560 coded unsolicited comments from 1681 people who were called during recruitment for the Connect for Cancer Prevention Study at one health system (HealthPartners), January 2022 to December 2024. Comments were coded into Behaviour Change Wheel categories (capability, opportunity, motivation). The cached JATS full text is the basis for every check. The ClinicalTrials.gov record for NCT04609072 is cached, but the paper makes no registry-based outcome claim, so no registry comparison was run. Supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

Seven checks were sealed. Each is a `contingency` check in percentage-reproduction mode, with the printed counts, the printed denominator and the printed whole-number percentage. The claims tested were:

1. Table 1 sex: 952 (57%) female and 729 (43%) male, summing to the printed n of 1681.
2. Table 1 racial identity: White 1349 (80%), Unknown 171 (10%), Black or African American 123 (7%) and Asian 34 (2%).
3. Table 1 ethnic identity: 77 (5%), 1386 (82%) and 218 (13%), summing to 1681.
4. Table 1 age bands: eight rows, summing to 1681, with printed whole-number percentages.
5. Table 1 health system insurance members: 1069 (64%).
6. Results COM-B shares over the stated 1681: 727 (43%), 503 (30%) and 330 (20%).
7. Abstract shares over the 1560 coded comments: 491 (31%) and 258 (17%).

## Deterministic Forensic Verification

Every printed percentage that was bound reproduces at its printed precision. For Table 1, each block sums to the printed n of 1681 (sex 952 + 729; ethnicity 77 + 1386 + 218; the eight age bands), so the column totals are not the defect. The race rows reproduce without the American Indian or Alaskan Native row, which is printed as <10 (<1%) and cannot be bound. Its implied count, 1681 minus the four printed counts (1677), is 4.

For the Results text, the three COM-B counts (727, 503 and 330) reproduce as shares of 1681: 43.25, 29.92 and 19.63 percent. The two Abstract counts reproduce as shares of the 1560 coded comments: 31.47 and 16.54 percent. The count sums reconcile: 236 + 491 = 727, 222 + 281 = 503, 80 + 119 + 52 + 30 = 281, and 727 + 503 + 330 = 1560. These sums are count-only and are not substantive checks.

Hand recomputation, not sealed: the recruitment funnel (112120/135497 = 82.7%, printed 83; 62153/112120 = 55.4%, printed 55; 1681/62153 = 2.7%, printed 3) uses space-separated thousands that cannot be bound. The "approximately one-third" of capability comments (236/727 = 32.5%) is approximate wording.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage checks were rerun on the alternative denominator the paper's counts suggest. The COM-B counts sum to 1560, not 1681. Over 1560, the shares would be 46.6, 32.2 and 21.2 percent, which do not match the printed 43, 30 and 20. The check therefore reproduces only on the denominator the text states (1681). This is the one unresolved point in the paper's arithmetic, and it is listed as inconclusive in the examination inventory rather than sealed as a finding.

Other sensitivity: the Results state that the incentive amount, with 72 comments, was "the only motivation-related barrier identified". All motivation facilitators therefore number 330 minus 72, or 258, which is the Abstract's figure. The Abstract describes those 258 as highlighting "the sense of value or purpose", while the Results give 236 comments for that description. The two values may count a whole category and its largest part, so the difference of 22 is reported and not sealed.

Values in this report are printed (counts, percentages and denominators in the source), derived (sums, shares and differences recomputed from printed counts), or hand-computed (the funnel percentages). No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Rows run: 20 printed rows in Table 1 (sex 2, racial identity 5, ethnic identity 3, age 8, insurance 1, health system patient 1) and the Results and Abstract shares (5 printed percentages in the COM-B and category sections, plus 3 funnel percentages in the Descriptive results). Rows sealed: 18 of 20 Table 1 rows (the American Indian or Alaskan Native row and the 100% patient row are not sealed), and 5 of 8 text percentages. Checks sealed: 7 of 7 run, all REPRODUCED_CLEAN.

Printed values that sit close to a rounding boundary (within 0.1 point), all of which reproduce:
- Abstract barrier share, 491/1560 = 31.47 (printed 31), 0.03 below the 31.5 boundary.
- Abstract facilitator share, 258/1560 = 16.54 (printed 17), 0.04 above the 16.5 boundary.
- Age 66 to 70 years, 260/1681 = 15.47 (printed 15), 0.03 below the 15.5 boundary.
- Age 56 to 60 years, 259/1681 = 15.41 (printed 15), 0.09 below the 15.5 boundary.
- Hispanic or Latino, 77/1681 = 4.58 (printed 5), 0.08 above the 4.5 boundary.

Rows that do not fully reconcile in the text:
- Motivation comments: 236 + 72 = 308 of 330; 22 are not described.
- Motivation facilitators: 258 in the Abstract against 236 in the Results.
- Ranking: the Abstract calls motivation facilitators (258) the next most frequent code after capability barriers. The Results give 281 opportunity barriers, split into four codes of at most 119, so the ranking depends on whether codes or categories are compared.
- Comment units: 1681 is called individuals in Table 1 and the Abstract, and comments in the Results body; 1560 is called comments in the Abstract and codes in the Descriptive results.

Alternative explanations considered: the body shares may use 1681 because they describe people rather than codes. The Results call the 1681 "unsolicited comments", while Table 1 and the Descriptive results call them people, so the unit stays unresolved. The shares reproduce on the 1681 the text names under either reading. The 258 figure equals the full motivation-facilitator total (330 minus the 72 comments in the only motivation barrier), although the Abstract's wording describes it as the value-or-purpose code. The funnel and the approximate one-third wording were not sealed for the reasons given above.

The discussion's framing of the findings is not tested. The verdict is limited to the printed numbers and their recomputation.

## Limitations & Scope of Verdict

The verdict covers the cached JATS full text and the printed Table 1 and text counts. The supplementary material was not retrieved, so any coded detail in it is untested. The coding is qualitative: no inter-coder reliability was computed, as the paper states, so no check of coding validity was possible. The study describes one health system, and the verdict does not assess generalisability or the recruitment conclusions. The paper's data are described as available on request, so no underlying comment data were examined.
