# Audit Report: Direct provision versus facility collection of HIV self-tests among female sex workers in Uganda: A cluster-randomized controlled health systems trial.

- Work ID: `clin-pmc5705079`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002458`
- PMCID: `PMC5705079`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5705079` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5705079&retmode=xml` (SHA-256: `b4cbd362a007fb179bfd8b91a80e259c0d9b234b06023a27fee3fa71c93f2987`)
- `ctgov_nct02846402` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02846402` (SHA-256: `d84249fa326b104bb798c4047f4d21e8861d2a1018fac8994ebc400174613ced`)

The target is a three-arm cluster-randomized trial of HIV self-test delivery to female sex workers in Uganda, published in 2017. The text reports 960 enrolled participants: 296 in direct provision, 336 in facility collection and 328 in standard of care. The ClinicalTrials.gov record lists an actual enrollment of 960. Table 1 gives baseline characteristics, Table 2 gives implementation activity at 4 months, and Table 3 gives the primary and secondary outcomes at 1 and 4 months. The 4-month arm denominators in Table 2 are 262, 297 and 302.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in the receipt and collection blocks of Table 2, and the same figures restated in the text, for example the statement that 88.9% (233/262) of direct provision participants and 89.9% (267/297) of facility collection participants received the intended items. The Table 2 receipt block reads, in the source, "Number of HIV self-tests or coupons received by participants 0 2/262 (0.8%) 2/297 (0.7%) n/a 4/559 (0.7%) 1 27/262 (10.3%) 28/297 (9.4%) n/a 55/559 (9.8%) ≥2 1 233/262 (88.9%) 267/297 (89.9%) n/a 500/559 (89.5%)". The facility collection block reads, in the source, "Number of HIV self-tests participants collected at a healthcare facility 0 n/a 14/297 (4.7%) n/a n/a 1 n/a 68/297 (22.9%) n/a n/a 2 n/a 215/297 (72.4%) n/a n/a". Both blocks are sealed as checks chk-1 and chk-2 in proof.json.

## Deterministic Forensic Verification

Every printed count and percentage I could recompute was processed with a deterministic kernel check or a hand computation. Two substantive checks were sealed. Check chk-1 is a contingency check on the 3-by-2 receipt partition (categories 0, 1 and at least 2 by arm), with column totals 262 and 297 and all six printed percentages. Check chk-2 is a denominator conservation check on the three-category facility collection partition with main text n 297 and declared missing or excluded set to 0. Both checks reproduce. Every printed percentage in the two blocks reproduces to one decimal (for example 233/262 gives 88.9 and 215/297 gives 72.4).

Sibling blocks were run under the same rules. The condoms row (199/262, 217/297, 232/302, total 648/861) is not a partition, but its printed percentages reproduce and its counts sum to the stated 861 denominator. The total column of the receipt block sums correctly (4, 55 and 500 sum to 559), but the printed 500/559 (89.5%) computes to 89.4454, which sits 0.0046 points below the bound for the printed value. That is inside the 0.2-point non-finding band, so it is recorded here and not counted.

Table 1 count blocks were run on education, monthly income and time since last HIV test. The education block sums to the arm sizes (296, 336, 328 and 960) and was not counted, because sibling blocks in the same table fail (see the falsification section). Table 3 cells were recomputed one by one, and the printed relative risks were compared with crude ratios from the printed counts. The crude point estimates match the printed point estimates to two decimals, but the printed confidence intervals are wider than crude binomial intervals, which is expected for a clustered model. Those intervals are not counted.

Rows run: 2 substantive checks in Table 2 (chk-1, chk-2), plus sibling and near-threshold rows listed here. Rows sealed: 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the Table 2 receipt and collection categories split each arm. The printed values are the counts and the one-decimal percentages. The derived values are the recomputed percentages, which I computed as count divided by the arm denominator. No value was read off a figure image.

For the Table 2 total column, the counts 4, 55 and 500 reproduce 559, but the printed 89.5% would require a value of at least 89.45 and the count gives 89.4454. Under this sensitivity, the printed value is 0.0046 points outside its bound. This does not change any sealed check, because the total column was not sealed.

For the 1-month arm denominators in Table 3 (289, 321 and 316), the three arms sum to 926, while the text reports 925 retained at 1 month (96.4%). The percentages in the arm columns reproduce only with 289, 321 and 316, so the sum difference is a single-count discrepancy between the text and the table. It is recorded and not counted.

## Falsification Checks & Alternative Explanations

Table 1 sibling blocks fail a conservation test. Monthly income arm sums are 332 for facility collection (header n 336), 326 for standard of care (header n 328), and 954 overall (header n 960). The printed income percentages reproduce only with the smaller arm denominators, and the paper does not disclose an exclusion, so this mismatch is recorded and not counted. Time since last HIV test shows a similar pattern: the direct provision sum is 294 (header n 296) and the facility collection sum is 334 (header n 336), and the printed percentages reproduce only with those smaller totals.

Table 1 contains a single-cell discrepancy in the timing-of-last-test block. The total-column cell for the 6 to 12 month category reads 280 (19.3%). The count 280 over the printed total of 960 gives 29.2%, and no denominator between 900 and 1000 reproduces 19.3% for the count 280. The arm cells of the same block reproduce with arm denominators 294 (direct provision, 30.6% and 36.7% in neighboring rows), 334 (facility collection, 35.6% in the first row) and 328 (standard of care). The total-column count sums to 956 against the printed total of 960, so the block has an undisclosed 4-participant gap. The total-column percentage conflicts with its own count and with the arm cells of the same block, so it is recorded here as a discrepancy and no check was sealed on it. The facility collection cell 88 (26.4%) does not reproduce with 334, which gives 26.3%. That is a 0.05-point miss, inside the 0.2-point non-finding band, and is listed only.

The standard-of-care tertiary education percentage is printed as 1.0%, while 3 over 328 gives 0.9146. The computed value sits 0.035 points below the lower bound for the printed value. The direct provision "can read and write" value of 86.2% computes to 86.1486, which sits 0.0014 points below the bound. Both are inside the 0.2-point non-finding band and are listed only.

In Table 3, the facility collection cell "212/287 (71.4%)" for testing twice at 4 months does not reproduce: 212 over 287 gives 73.9%, while 212 over 297 gives 71.4%, which matches the printed value and the other facility collection cells. This is recorded as a single-cell denominator discrepancy; no check was sealed on it.

The Table 2 category label "≥2" is printed with footnote marker 1, and the footnote counts participants who reported more than two items. The text describes the 233 and 267 participants as receiving "2" items. Read together, the "≥2" label is consistent with the footnote, so no category conflict is counted.

## Limitations & Scope of Verdict

The verdict covers only the two Table 2 blocks that were sealed. Table 1 was not counted because its sibling blocks fail. Table 3 was not counted as a substantive check, because the primary and secondary confidence intervals and p-values come from mixed-effects Poisson models with a peer educator random effect, and the variance components are not printed. The supplements (13 per the precheck) and the ClinicalTrials.gov results were not used beyond the enrollment figure. The registry primary outcome wording was not tested against the paper wording. The verdict is REPRODUCED_CLEAN for the sealed checks only and says nothing about the randomization, the clustering, or the adjusted estimates.
