# Audit Report: nutr-pmc2707010

## Target Work & Canonical Source Anchors

This audit examines Alessandro Liberati, Douglas G. Altman, Jennifer Tetzlaff, Cynthia D. Mulrow, Peter Christian Gotzsche, John P. A. Ioannidis, Mike J. Clarke, Philip James Devereaux, Jos Kleijnen, and David Moher, The PRISMA statement for reporting systematic reviews and meta-analyses of studies that evaluate health care interventions: explanation and elaboration, PLoS Medicine 2009;6(7):e1000100 (`DOI: 10.1371/journal.pmed.1000100`, `PMCID: PMC2707010`, published `2009-07-21`, cited 18,655 times in OpenAlex). The guideline provides the 27-item PRISMA checklist and annotated reporting exemplars for systematic reviews and meta-analyses.

Two canonical public source records are SHA-256-pinned in `source_snapshot.json`:

- Target JATS XML (`pmc_pmc2707010`, `PMC2707010`): SHA-256 `2ac572c35da03ccfa5eeea1042a8ee78322bf1e767b6b8bbde9cbbb6d8193a3a`.
- OpenAlex canonical record for Reference 136 (`oa_ref136_pakos_ioannidis`, Pakos & Ioannidis 2004, `DOI: 10.1016/j.ijrobp.2003.11.015`): SHA-256 `e9aca74444a007d4e7aa341033ebf8e0b19f493c1da1af11b96fcff070d1cb4a`.

The JATS XML front matter lists no handling editor (`editors = []`) and records only the publication date (`2009-07-21`) with no received or accepted dates. The back-matter provenance footnote states explicitly that the PRISMA explanation paper was simultaneously made freely accessible on the PLoS Medicine, Annals of Internal Medicine, and BMJ websites to encourage dissemination; accordingly, textual overlap with the simultaneous BMJ co-publication (`nutr-pmc2714672`) is legitimate co-publication rather than unattributed overlap. Priority-profile cross-audit links connect team members, authors, institution, and venue to previously audited works in this repository: same-team and same-author confirmed findings in `nutr-pmc2020496` (Douglas G. Altman and Cynthia D. Mulrow, PLoS Medicine) and `nutr-pmc2844943` (Douglas G. Altman and Peter Christian Gotzsche), a same-author clean audit in `ml-pmc8005925` (Jennifer Tetzlaff), and institutional links across University of Oxford (`nutr-pmc2020496`, `nutr-pmc2844943`, `ml-pmc11019967`, `nutr-pmc7383595`) and Ottawa Hospital Research Institute (`ml-pmc8005925`). Those links prompted priority inspection and did not predetermine this verdict.

## Audited Claims & Verbatim Quotes

Under PRISMA Item 20 (Results of individual studies), Table 4 (`id="pmed-1000100-t004"`, "Table 4 Example Table: Heterotopic ossification in trials comparing radiotherapy to non-steroidal anti-inflammatory drugs after major hip procedures and fractures", footnote "NSAID, non-steroidal anti-inflammatory drug. Adapted from [136] .") displays binary event counts (`events/N`) paired with one-decimal percentages across 7 trials (14 treatment arms) to illustrate how systematic reviews should report both raw frequencies and rates. Four checks are anchored verbatim in `proof.json`:

- Check 1 (`c1_tbl4_knelles1997_pct_impossibility`, `//table-wrap[@id='pmed-1000100-t004']//tbody/tr[7]`): verbatim quote `"Knelles (1997) 5/101 5.0% 46/183 25.4%"`.
- Check 2 (`c2_tbl4_kienapfel1999_control_clean`, `//table-wrap[@id='pmed-1000100-t004']//tbody/tr[1]`): verbatim quote `"Kienapfel (1999) 12/49 24.5% 20/55 36.4%"`.
- Check 3 (`c3_item21_chi2_heterogeneity_clean`, `/pmc-articleset/article/body/sec[6]/sec[4]/sec[9]/disp-quote/p[3]`): verbatim quote `"“We detected significant heterogeneity within this comparison (I 2 = 46.6%; χ 2 = 13.11, df = 7; P = 0.07). Retrospective exploration of the heterogeneity identified one trial that seemed to differ from the others. It included only small ulcers (wound area less than 5 cm 2 ). Exclusion of this trial removed the statistical heterogeneity and did not affect the finding of no evidence of a difference in healing rate between hydrocolloids and simple low adherent dressings (relative risk = 0.98, [95% confidence interval] 0.85 to 1.12; I 2 = 0%).” [144]"`.
- Check 4 (`c4_ref136_pakos_ioannidis_2004_doi_clean`, `/pmc-articleset/article/back/ref-list/ref[136]`): verbatim quote `"136 Pakos EE Ioannidis JP 2004 Radiotherapy vs. nonsteroidal anti-inflammatory drugs for the prevention of heterotopic ossification after major hip procedures: A meta-analysis of randomized trials. Int J Radiat Oncol Biol Phys 60 888 895 15465207 10.1016/j.ijrobp.2003.11.015"`.

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`, `verify_nhst`) and `tools/forensics/fabrication_indicators.py` (`verify_citation_forensics`) against the SHA-256-verified JATS XML of `PMC2707010` yields one confirmed arithmetic defect and three clean controls:

- Check 1 (`c1_tbl4_knelles1997_pct_impossibility`): `verify_contingency` on `[[5, 96], [46, 137]]` with row totals `[101, 183]` and reported percentages `5.0%` and `25.4%` returns `CONTINGENCY_MARGIN_IMPOSSIBILITY` (`kind = percentage_mismatch`: `count = 46`, `denominator = 183`, `reported_pct = 25.4`, `exact_pct = 25.137`). The radiotherapy arm (`5/101 = 4.9505% -> 5.0%`) reproduces cleanly, while the NSAID arm (`46/183 = 25.1366% -> 25.1%`) deviates by `+0.2634` percentage points.
- Check 2 (`c2_tbl4_kienapfel1999_control_clean`): `verify_contingency` on Kienapfel (1999) (`12/49 = 24.4898% -> 24.5%`; `20/55 = 36.3636% -> 36.4%`) returns `REPRODUCED_CLEAN`. All other 11 arm cells across Table 4 rows 2 through 6 (Sell 1998, Kolbl 1997, Kolbl 1998, Moore 1998, Bremen-Kuhne 1997) also round cleanly within `0.0495` percentage points.
- Check 3 (`c3_item21_chi2_heterogeneity_clean`): `verify_nhst` on `chi2 = 13.11`, `df = 7`, reported `P = 0.07` recomputes `P = 0.06947319` (`REPRODUCED_CLEAN`), and the exact Higgins heterogeneity identity `(13.11 - 7) / 13.11 = 46.6056%` matches `I2 = 46.6%`.
- Check 4 (`c4_ref136_pakos_ioannidis_2004_doi_clean`): `verify_citation_forensics` confirms Reference 136 (`10.1016/j.ijrobp.2003.11.015`) resolves in OpenAlex to Pakos & Ioannidis (2004) with `shared_surnames = [ioannidis, pakos]` and `title_jaccard = 1.00` (`REPRODUCED_CLEAN`).

Beyond the four anchored checks, we verified all 8 pooled relative-risk and odds-ratio confidence-interval exemplars (Item 2 vitamin D abstract, Box 7 selective reporting, and Item 21 examples), the Item 17 flow-diagram arithmetic (`584 -> 509 -> 479 + 3 discarded -> 27 full text -> 22 excluded -> 5 + 5 = 10 included`), the 27-item checklist numbering in Table 1, and all 183 DOI-bearing references in the 220-entry bibliography. Zero phantom citations occurred (180 matched directly; the 3 DOI-string differences at References 18, 163, and 207 are benign publisher alias or Cochrane version-update DOIs pointing to the same authors and titles).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

At one decimal place, standard rounding admits a maximum half-ULP tolerance of `0.05` percentage points. For `46/183`, exact decimal division gives `25.136612...%`, which rounds to `25.1%` under both half-up and half-even rules. The printed `25.4%` lies `+0.2634` percentage points above the exact value, exceeding the rounding bound by more than fivefold.

Testing integer perturbations isolates two candidate arithmetic mechanisms:

- Numerator perturbation holding `N = 183` fixed: `46/183 = 25.137%` (`25.1%`) and `47/183 = 25.683%` (`25.7%`). No integer numerator over `183` can round to `25.4%`.
- Denominator perturbation holding `events = 46` fixed: `46/181 = 25.414%` (`25.4%`) is the unique integer denominator yielding `25.4%` (`46/180 = 25.56%`, `46/182 = 25.27%`, `46/183 = 25.14%`).
- Single-digit transcription error: mistyping `25.1%` as `25.4%` produces the exact observed cell while leaving all other 13 cells in Table 4 consistent.

To verify the underlying trial denominator, we checked the PubMed record for the companion Würzburg report (`PMID 9454352`, Kolbl, Flentje, Eulert, Knelles et al., Strahlenther Onkol 1997;173:677-682), which specifies the two combined NSAID arms of the 1992-1994 trial as `90` patients on 14-day indomethacin (`12.2%`, 11 events) plus `93` patients on 14-day acetylsalicylic acid (`37.5%`, 35 events), totaling `183` patients and `46` events (`46/183 = 25.14%`).

## Falsification Checks & Alternative Explanations

We evaluated four alternative explanations. First, rounding conventions cannot reconcile `46/183` with `25.4%`, because neither half-up, half-even, nor ceiling rounding (`25.2%`) yields `25.4%`. Second, Table 4's caption and footnote (`"NSAID, non-steroidal anti-inflammatory drug. Adapted from [136] ."`) report no denominator exclusion, per-protocol subsetting, or adjustment that would divide `46` by `181` rather than the printed `183`. Third, we checked upstream provenance: Table 4 is explicitly attributed to Reference 136 (Pakos & Ioannidis, Int J Radiat Oncol Biol Phys 2004;60:888-895, `10.1016/j.ijrobp.2003.11.015`, co-authored by PRISMA E&E co-author John P. A. Ioannidis). Because the full text of Reference 136 is behind a publisher paywall and absent from PMC XML, open records cannot determine whether `25.4%` was already printed in Pakos & Ioannidis (2004) or introduced when adapting Table 4 for PRISMA 2009. Either way, the printed exemplar table in `PMC2707010` pairs an inconsistent count (`46/183`) and percentage (`25.4%`) without footnote explanation. Fourth, competing-interest and funding statements in `/pmc-articleset/article/back/fn-group` transparently disclose institutional and pharmaceutical support (including GlaxoSmithKline, Canada) and Mike Clarke's UK Cochrane Centre employment; no undisclosed FundRef contradiction appears in the XML.

## Limitations & Scope of Verdict

This audit establishes one deterministic count-to-percentage conservation error (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) in Table 4 row 7 of `PMC2707010` alongside clean reproduction across the other 13 cells of Table 4, checked meta-analysis exemplars, and all 183 DOI-bearing references. Because Table 4 is an illustrative reporting table adapted from a prior meta-analysis (Reference 136) whose full text is paywalled, this verdict documents a verifiable numerical inconsistency in a widely cited reporting exemplar rather than an error in primary clinical estimation or PRISMA's 27 reporting recommendations.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-top10`) and verified deterministically against SHA-256-pinned NCBI PMC XML and OpenAlex canonical JSON records with RFC 3161 cryptographic timestamping.
