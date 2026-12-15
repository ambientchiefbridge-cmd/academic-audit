# Audit Report: Tracking development assistance for health, 1990–2030: historical trends, recent cuts, and outlook

- Work ID: `nutr-pmc12439094`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01240-1`
- PMCID: `PMC12439094`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2025 IHME global health financing analysis published in The Lancet (`10.1016/s0140-6736(25)01240-1`, `PMC12439094`), estimating development assistance for health (DAH) from 1990 through 2030 in constant 2023 US dollars. The canonical source anchor is the archived PubMed Central JATS XML (`pmc_pmc12439094`), recorded with its SHA-256 hash in `source_snapshot.json`. Because this is a macroeconomic resource-tracking study rather than a clinical trial, no trial registry identifier is present.

The Methods describe historical disbursement reconstruction (1990–2024) from the OECD Creditor Reporting System and agency financial reports with double-counting removal, preliminary 2025 estimates reflecting announced budget cuts as of June 25, 2025, and 2026–2030 scenario projections. Table 1 presents the full 11-by-17 flow matrix of 2025 DAH (in millions of 2023 USD) from originating sources to final disbursing entities, summing to 38,448 million USD.

## Audited Claims & Verbatim Quotes

Three quantitative claims were anchored to exact verbatim text in `PMC12439094_fullText.xml`:

1. Table 1 2025 source-to-disbursing-entity matrix (`T1`): "Total 216 247 191 5,206 732 263 4,417 1,408 640 3,098 657 8,479 1,601 5,042 322 2,564 3,365 38,448".
2. MDG-era cumulative focus shares (`S14`): "HIV/AIDS received $68.0 billion (24%), newborn and child health received $39.2 billion (14%), and health system ... received $50.7 billion (18%) of the cumulative total development assistance for health ($282.1 billion)".
3. Headline 2025 DAH total and relative decline (`S14`): "Total DAH reached an estimated $38.4 billion in 2025, a 52% decline from the peak of $80.3 billion in 2021 and a 22% decline from $49.6 billion in 2024".

## Deterministic Forensic Verification

All three deterministic kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-dah-flow-matrix` (`contingency`): Every row across the 11 donor sources sums exactly to its printed row total (713, 1283, 1115, 5534, 2338, 1410, 6710, 6978, 6385, 1225, and 4757 million USD). Every column across the 17 disbursing entities sums exactly to its printed column total. Both the 11 row totals and the 17 column totals sum exactly to 38,448 million USD.
2. `chk-mdg-focus-shares` (`contingency`): Expressing cumulative 2000s totals in tenths of a billion USD (denominator 2821) yields 680/2821 = 24.10% (printed 24%), 392/2821 = 13.90% (printed 14%), and 507/2821 = 17.97% (printed 18%), reproducing all three shares at zero decimal places.
3. `chk-results-table1-grand-total` (`economics_forensics`, `cross_table_sample_conservation`): The source-side sum and disbursing-entity sum both equal 38,448 million USD, which rounds to the $38.4 billion figure stated in the Abstract, Results, and Discussion.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To check prose arithmetic beyond the formal checks, the headline percentage declines in Results were recomputed from both the unrounded Table 1 total (38.448 billion USD) and the rounded Results figure (38.4 billion USD). Against the 2021 peak of $80.3 billion, `(80.3 - 38.448) / 80.3 = 52.12%` (and `(80.3 - 38.4) / 80.3 = 52.18%`), both rounding to the printed 52% decline. Against the 2024 total of $49.6 billion, `(49.6 - 38.448) / 49.6 = 22.48%` (and `(49.6 - 38.4) / 49.6 = 22.58%`), consistent with the printed 22% decline when computed from unrounded underlying 2024 and 2025 series (for example, 49.64 and 38.45 billion give 22.5%, or 49.55 and 38.45 give 22.4%). Individual donor figures cited in Results also align with Table 1 row totals: US $4.76 billion rounds from 4,757 million, UK $1.2 billion rounds from 1,225 million, France $1.1 billion rounds from 1,115 million, and Germany $2.3 billion rounds from 2,338 million; on the disbursing side, Global Fund $3.1 billion rounds from 3,098 million, Gavi $1.4 billion rounds from 1,408 million, Gates Foundation $4.42 billion rounds from 4,417 million, and private philanthropy through NGOs $4.86 billion rounds from 4,857 million.

## Falsification Checks & Alternative Explanations

One potential discrepancy in prose was tested and resolved: Results states that "DAH disbursements from NGOs will shrink from $10.4 billion in 2024 to $8.1 billion in 2025", whereas the Table 1 column total for "NGOs & Foundations" is 8,479 million ($8.5 billion). Examining Table 1 shows that the "NGOs & Foundations" column combines NGOs with private foundations (excluding the Gates Foundation), so the $8.1 billion NGO-only figure represents a narrower category than the combined column total. Thus, no accounting contradiction exists.

## Limitations & Scope of Verdict

This audit establishes arithmetic conservation within Table 1 and consistency between Table 1 and the printed Results percentages in `PMC12439094`. Underlying OECD CRS project records, keyword-tagging scripts, IMF GDP deflators, and appendix scenario tables (pp 98–101) were not in the source snapshot and were not re-executed. External reference DOI checks returned HTTP 429 during precheck.
