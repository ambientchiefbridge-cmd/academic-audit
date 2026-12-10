# Audit Report: nutr-pmc2714672

## Target Work & Canonical Source Anchors

This audit evaluates Alessandro Liberati, Douglas G. Altman, Jennifer Tetzlaff, Cynthia D. Mulrow, Peter Christian Gøtzsche, John P. A. Ioannidis, Mike J. Clarke, Philip James Devereaux, Jos Kleijnen, and David Moher, The PRISMA statement for reporting systematic reviews and meta-analyses of studies that evaluate healthcare interventions: explanation and elaboration, BMJ 2009;339:b2700 (`DOI: 10.1136/bmj.b2700`, `PMCID: PMC2714672`, accepted `2009-06-05`, published `2009-07-21`, cited 19,068 times in OpenAlex). The article provides the 27-item PRISMA reporting checklist alongside worked examples drawn from published systematic reviews and meta-analyses.

Three canonical public records are SHA-256-pinned in `source_snapshot.json`:

- Target BMJ JATS XML (`pmc_pmc2714672`, `PMC2714672`): SHA-256 `15c7a9c335ac19629b77ac3a94cf59da8e1766d70ce6f0760c0bdf5b80782d9e`.
- Simultaneous PLoS Medicine co-publication JATS XML (`pmc_pmc2707010`, `PMC2707010`, `DOI: 10.1371/journal.pmed.1000100`): SHA-256 `2ac572c35da03ccfa5eeea1042a8ee78322bf1e767b6b8bbde9cbbb6d8193a3a`.
- Upstream Reference 136 OpenAlex canonical metadata snapshot (`oa_pakos_2004`, Pakos and Ioannidis, Int J Radiat Oncol Biol Phys 2004;60:888-895, `DOI: 10.1016/j.ijrobp.2003.11.015`): SHA-256 `e9aca74444a007d4e7aa341033ebf8e0b19f493c1da1af11b96fcff070d1cb4a`.

JATS contributor metadata lists no BMJ handling editor (`editors = []`). Under the repository priority profile, `nutr-pmc2714672` shares co-authors and institutions with prior audited reporting guidelines in this catalog, including `nutr-pmc2020496` (STROBE 2007 E&E, `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `REPRODUCED_CLEAN`), `nutr-pmc2844943` (CONSORT 2010 E&E, `ARITHMETIC_IMPOSSIBILITY` and `REPRODUCED_CLEAN`), and `appl-pmc8546498` (STROBE-MR 2021 in BMJ, `REGRESSION_CI_STAT_IMPOSSIBILITY`), as well as clean-verdict records sharing authors, institutions, or journal venue (`ml-pmc8005925`, `ml-pmc11019967`, `nutr-pmc7383595`). Cross-audit links document metadata overlap only and carry no presumption of error.

## Audited Claims & Verbatim Quotes

We inspected all 4 tables, all 7 boxed-text panels, all numerical paragraphs across the 27 checklist item explanations, the funding and competing-interests notes, and all 183 references carrying DOIs in `PMC2714672`. Five claims are formally anchored in `proof.json`:

- Check 1 (`c1_tbl4_knelles_nsaid_pct_impossibility`, XPath `//table-wrap[@id='tbl4']//tbody/tr[7]`): Table 4 ("Example of summary results: Heterotopic ossification in trials comparing radiotherapy to non-steroidal anti-inflammatory drugs after major hip procedures and fractures. Adapted from Pakos et al 136") prints `"Knelles (1997) 5/101 5.0% 46/183 25.4%"`.
- Check 2 (`c2_tbl4_six_other_trials_control`, XPath `//table-wrap[@id='tbl4']`): Rows 1 through 6 of Table 4 print `"Kienapfel (1999) 12/49 24.5% 20/55 36.4% Sell (1998) 2/77 2.6% 18/77 23.4% Kolbl (1997) 39/188 20.7% 18/113 15.9% Kolbl (1998) 22/46 47.8% 6/54 11.1% Moore (1998) 9/33 27.3% 18/39 46.2% Bremen-Kuhne (1997) 9/19 47.4% 11/31 35.5%"`.
- Check 3 (`c3_item21_heterogeneity_chi2_control`, XPath `/pmc-articleset/article/body/sec[6]/sec[4]/sec[5]/p[4]`): Item 21 exemplar (Ref 144) prints `"We detected significant heterogeneity within this comparison (I 2 =46.6%, χ 2 =13.11, df=7, P=0.07)."`
- Check 4 (`c4_item15_pub_bias_survey_control`, XPath `/pmc-articleset/article/body/sec[6]/sec[3]/sec[11]/p[6]`): Item 15 prose (Ref 3) prints `"Only 36% (76 of 212) of therapeutic systematic reviews published in November 2004 reported that study publication bias was considered"`.
- Check 5 (`c5_ref136_pakos_doi_control`, XPath `//ref[@id='ref136']`): Reference 136 prints `"136 Pakos EE, Ioannidis JP. Radiotherapy vs. nonsteroidal anti-inflammatory drugs for the prevention of heterotopic ossification after major hip procedures: A meta-analysis of randomized trials. Int J Radiat Oncol Biol Phys 2004 ; 60 : 888 -895. 15465207 10.1016/j.ijrobp.2003.11.015"`.

## Deterministic Forensic Verification

Running the base-branch kernel verifiers (`verify_contingency`, `verify_nhst`, and `verify_citation_forensics`) against the SHA-256-verified canonical sources confirms one percentage conservation failure and four clean controls:

- Check 1 (`c1_tbl4_knelles_nsaid_pct_impossibility`): `verify_contingency` returns `CONTINGENCY_MARGIN_IMPOSSIBILITY` (`feasible = false`). In Knelles (1997), `5 / 101 = 4.9505%` rounds cleanly to `5.0%`, whereas `46 / 183 = 25.1366%` rounds to `25.1%`, not `25.4%` (error `+0.2634` percentage points, exceeding the one-decimal rounding half-ULP of `0.05` by a factor of `5.27`).
- Check 2 (`c2_tbl4_six_other_trials_control`): `verify_contingency` returns `REPRODUCED_CLEAN` across all 12 arm cells in rows 1 through 6 of Table 4 (`12/49 = 24.49%`, `20/55 = 36.36%`, `2/77 = 2.60%`, `18/77 = 23.38%`, `39/188 = 20.74%`, `18/113 = 15.93%`, `22/46 = 47.83%`, `6/54 = 11.11%`, `9/33 = 27.27%`, `18/39 = 46.15%`, `9/19 = 47.37%`, and `11/31 = 35.48%`).
- Check 3 (`c3_item21_heterogeneity_chi2_control`): `verify_nhst` returns `REPRODUCED_CLEAN` (`chi2 = 13.11`, `df = 7`, exact `P = 0.069473`, matching `0.07` within `0.00053`, and `I2 = (13.11 - 7) / 13.11 = 46.606%` matching `46.6%`).
- Check 4 (`c4_item15_pub_bias_survey_control`): `verify_contingency` returns `REPRODUCED_CLEAN` (`76 / 212 = 35.849%`, rounding to `36%`).
- Check 5 (`c5_ref136_pakos_doi_control`): `verify_citation_forensics` returns `REPRODUCED_CLEAN` (both surnames `Pakos` and `Ioannidis` match OpenAlex, title Jaccard `= 1.0`). Across all 180 OpenAlex-resolved DOIs in the 220-item reference list, zero author or title mismatches occurred.

Additional manual checks across the remaining quantitative passages reproduced cleanly: the Table 1 checklist contains exactly 27 items (`1` through `27`), the Item 2 vitamin D abstract sub-counts add up exactly (`5572 + 3722 = 9294` for hip fracture; `6098 + 3722 = 9820` for nonvertebral fracture), the Item 17 study-selection flow balances exactly (`509 - 479 - 3 = 27`, `27 - 22 = 5`, `5 + 5 = 10`), and every reported confidence interval in the text and Box 7 encloses its point estimate symmetrically on the log scale within rounding.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For an unweighted binary proportion `k / N` reported to one decimal place, every step of one event at `N = 183` shifts the percentage by `100 / 183 = 0.5464` percentage points. Evaluating adjacent numerators at fixed `N = 183` yields `45 / 183 = 24.590%` (`24.6%`), `46 / 183 = 25.137%` (`25.1%`), and `47 / 183 = 25.683%` (`25.7%`). Thus no integer event count out of `183` can round to `25.4%` under round-half-up or round-half-even.

Conversely, holding numerator `k = 46` fixed and scanning integer denominators gives `46 / 180 = 25.556%` (`25.6%`), `46 / 181 = 25.414%` (`25.4%`), `46 / 182 = 25.275%` (`25.3%`), and `46 / 183 = 25.137%` (`25.1%`). Only `N = 181` produces `25.4%` from `46` events. Two simple single-character mechanisms explain the printed cell: either the true NSAID denominator was `181` and was mis-transcribed as `183` while keeping `25.4%`, or the true ratio was `46 / 183 = 25.1%` and the final decimal digit `1` was mis-typed as `4`.

## Falsification Checks & Alternative Explanations

We tested four alternative explanations before confirming `CONTINGENCY_MARGIN_IMPOSSIBILITY`:

1. Rounding rule sensitivity: Both `ROUND_HALF_UP` and `ROUND_HALF_EVEN` map `46 / 183 = 25.1366%` to `25.1%`, leaving a `0.2634` percentage point gap that exceeds the `0.05` half-ULP bound by more than fivefold.
2. Footnotes, weighting, or missing-data exclusions: Table 4 lists only the abbreviation expansion `NSAID = non-steroidal anti-inflammatory drug.` and cites Pakos et al. (Ref 136). All 13 remaining cells in Table 4 follow exact unadjusted `count / denominator` arithmetic to one decimal place, ruling out a non-standard percentage definition.
3. BMJ-specific typesetting artifact: Inspecting the SHA-256-pinned simultaneous PLoS Medicine co-publication (`PMC2707010`, Table 4 `id="pmed-1000100-t004"`) reveals the exact same discordant row `"Knelles (1997) 5/101 5.0% 46/183 25.4%"`. This rules out a BMJ-only production error and traces the discrepancy to the shared PRISMA 2009 manuscript (or its source table adapted from Pakos and Ioannidis 2004, whose full text is paywalled). Note that simultaneous co-publication across BMJ and PLoS Medicine is explicitly declared in `back/notes[1]` and is not treated as overlap.
4. Published errata and COI metadata: Europe PMC queries for `10.1136/bmj.b2700` and `10.1371/journal.pmed.1000100` returned zero errata or corrections. In `back/notes[1]`, `Competing interests: None declared.` accompanies an explicit list of PRISMA Group contributor affiliations, including two group members with disclosed pharmaceutical industry affiliations (Jesse A. Berlin at Johnson & Johnson and Ba' Pham formerly at GlaxoSmithKline Canada); neither is listed among the 10 named authors in `<contrib-group>` and both affiliations are printed transparently in the paper, so no undisclosed conflict is present.

## Limitations & Scope of Verdict

This finding is limited to a single arithmetic mismatch (`46/183` printed as `25.4%` instead of `25.1%`) in Table 4, an illustrative summary-results table adapted from Pakos and Ioannidis (2004, Ref 136). Because the full text of Pakos and Ioannidis (2004) is paywalled, this audit cannot distinguish whether the single-digit discrepancy originated in Pakos and Ioannidis (2004) or during adaptation into the shared PRISMA 2009 manuscript; what is deterministically established is that both the BMJ (`PMC2714672`) and PLoS Medicine (`PMC2707010`) versions publish the arithmetically inconsistent cell verbatim. All other audited numerical tables, heterogeneity statistics, survey fractions, and 180 resolved reference DOIs in `PMC2714672` verified cleanly.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-top10`) and verified deterministically against SHA-256-pinned NCBI PMC XML and OpenAlex records with RFC 3161 cryptographic timestamping.
