# Audit Report: nutr-pmc2844943

## Target Work & Canonical Source Anchors

This audit evaluates David Moher, Sally Hopewell, Kenneth F. Schulz, Victor Montori, Peter C. Gotzsche, P. J. Devereaux, Diana Elbourne, Matthias Egger, and Douglas G. Altman, CONSORT 2010 explanation and elaboration: updated guidelines for reporting parallel group randomised trials, BMJ 2010;340:c869 (`DOI: 10.1136/bmj.c869`, `PMCID: PMC2844943`, accepted `2010-02-08`, published `2010-03-23`, cited 7,212 times in OpenAlex). In the catalog priority queue, `nutr-pmc2844943` ranks second (`priority_score = 73.12`) because of its high citation impact and shared author, institution, and journal links with `appl-pmc8546498` (co-author Matthias Egger, University of Bern, and BMJ). All nine JATS XML contributors carry `contrib-type="author"` with academic roles and no handling editor entries, so `work_meta.editors` is recorded as empty.

Three canonical NCBI PMC JATS XML records are SHA-256-pinned in `source_snapshot.json`:

- Target article (`pmc_pmc2844943`, `PMC2844943`): SHA-256 `214fa58c69e9a32ddddeed9bf4be5ef20536611ed5a47dd5a3e7fdfe255081ae`.
- Upstream source of Table 6 (`pmc_pmc2764849`, van Linschoten et al., BMJ 2009;339:b4074, `10.1136/bmj.b4074`, cited as Reference 234): SHA-256 `37644b4c13ee886bc496e57f3864a97fc93df07e370a50e2583bd358f2558d35`.
- Upstream source of the 2006 PubMed trial survey (`pmc_pmc2844941`, Hopewell et al., BMJ 2010;340:c723, `10.1136/bmj.c723`, cited as Reference 17): SHA-256 `4f16e4d1aa92ff2dcf51bfdecc8c777e6f5d390a279ea01104f60894418584fb`.

## Audited Claims & Verbatim Quotes

We screened all seven tables, seven boxed texts, and 328 body paragraphs of `PMC2844943_fullText.xml` for arithmetic, NHST, contingency, regression, and baseline-distribution consistency. Five anchored claims enter `proof.json`, comprising one confirmed granularity impossibility and four clean control verifications across exemplar statistics and tables:

- Check 1 (`c1_item18_subgroup_interaction_grim`, XPath `/pmc-articleset/article/body/sec[5]/sec[4]/sec[10]/p[3]`, Item 18 Ancillary analyses): verbatim quote `"In one survey, 35 of 50 trial reports included subgroup analyses, of which only 42% used tests of interaction."` (citing Reference 183, Assmann et al., Lancet 2000;355:1064-1069).
- Check 2 (`c2_item7b_interim_z_nhst`, XPath `/pmc-articleset/article/body/sec[5]/sec[3]/sec[9]/p[1]`, Item 7b Interim analyses exemplar): verbatim quote `"This final analysis used a Z score of 1.985 with an associated P value of 0.0471."` (citing Reference 126, Galgiani et al., Ann Intern Med 2000;133:676-686).
- Check 3 (`c3_tbl4_yusuf_carlisle_clean`, XPath `//table-wrap[@id='tbl4']`, Table 4 adapted from Yusuf et al., Lancet 2008;372:1174-1183, Reference 209): verbatim quote `"Telmisartan (N=2954) Placebo (N=2972) Age (years) 66.9 (7.3) 66.9 (7.4)"`, covering all seven continuous baseline variables.
- Check 4 (`c4_tbl5_mease_psarc_contingency`, XPath `//table-wrap[@id='tbl5']//tbody/tr[2]`, Table 5 adapted from Mease et al., Lancet 2000;356:385-390, Reference 103): verbatim quote `"Achieved PsARC at 12 weeks 26 (87) 7 (23) 63% (44 to 83)"` with arm denominators `n = 30` and `n = 30`.
- Check 5 (`c5_tbl7_osiris_contingency`, XPath `//table-wrap[@id='tbl7']//tbody/tr[1]`, Table 7 adapted from The OSIRIS Collaborative Group, Lancet 1992;340:1363-1369, Reference 242): verbatim quote `"31.9 (429) 38.2 (514) 0.84 (0.75 to 0.93)"` with arm denominators `n = 1344` and `n = 1346`.

## Deterministic Forensic Verification

Running the base-branch forensic kernel against the SHA-256-verified JATS XML of `PMC2844943` confirms one `ARITHMETIC_IMPOSSIBILITY` and four `REPRODUCED_CLEAN` control checks:

- Check 1 (`c1_item18_subgroup_interaction_grim`, `verify_grim`): `n = 35`, `reported_mean = 0.42`, `decimals = 2`, `items_per_score = 1`, `scale_min = 0`, `scale_max = 1` returns `feasible = false`, `feasible_integer_sums = []`, `closest_feasible_means = [0.4, 0.4286, 0.4571]`, `min_abs_delta = 0.008571`, `verdict_code = ARITHMETIC_IMPOSSIBILITY`.
- Check 2 (`c2_item7b_interim_z_nhst`, `verify_nhst`): two-sided normal test for `Z = 1.985` gives `recomputed_p = 0.04714447` (`abs_p_delta = 0.00004447`), matching `0.0471` at four decimals (`verdict_code = REPRODUCED_CLEAN`).
- Check 3 (`c3_tbl4_yusuf_carlisle_clean`, `verify_baseline_table_carlisle`): seven continuous baseline variables yield correlation-adjusted Stouffer `Z = -2.1954`, two-sided `p = 0.028134` (`> 0.001`), and Fisher combined `p = 0.845537` (`verdict_code = REPRODUCED_CLEAN`). All 15 categorical percentages in Table 4 and both ethnic-origin sums (`2954` and `2972`) also pass exact arithmetic checks.
- Check 4 (`c4_tbl5_mease_psarc_contingency`, `verify_contingency`): `26/30 = 86.67%` (`87%`) and `7/30 = 23.33%` (`23%`) reproduce cleanly (`verdict_code = REPRODUCED_CLEAN`), with exact risk difference `63.33%` (`63%`) and Wald 95% CI `[43.92%, 82.75%]` (`44 to 83`). Companion rows `ACR20`, `ACR50`, and `ACR70` also pass identically.
- Check 5 (`c5_tbl7_osiris_contingency`, `verify_contingency`): `429/1344 = 31.92%` (`31.9%`) and `514/1346 = 38.19%` (`38.2%`) reproduce cleanly (`verdict_code = REPRODUCED_CLEAN`), with exact `RR = 0.8359` (95% CI `[0.7537, 0.9270]`, printed `0.84 (0.75 to 0.93)`) and `RD = -6.27%` (95% CI `[-9.87%, -2.67%]`, printed `-6.3 (-9.9 to -2.7)`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

A proportion computed across `n = 35` discrete unweighted trial reports steps in increments of `1/35 = 2.8571%`. Because this step exceeds the 1-percentage-point rounding interval width (`1.0%`), roughly two-thirds of integer percentages are unreachable. Near `42%` (rounding window `[41.5%, 42.5%)`), the two adjacent lattice points are `k = 14` (`14/35 = 40.00%`, rounding to `40%`) and `k = 15` (`15/35 = 42.857%`, rounding to `43%` under both round-half-up and round-half-even).

The cited source survey by Assmann et al. (Lancet 2000;355:1064-1069) reported that `15/35` (`43%`) of trials with subgroup analyses used tests of interaction. Printing `42%` in CONSORT 2010 therefore corresponds either to a 1-percentage-point transcription slip (`42%` for `43%`) or to integer-floor truncation of `42.857%` (`floor(42.857) = 42%`). Sensitivity screening across the rest of `PMC2844943` rules out a systematic truncation convention: every other fractional percentage in the manuscript rounds to the nearest integer, including the immediately adjacent sentence in the same paragraph (`49/54 = 90.74% -> 91%` and `3/54 = 5.56% -> 6%`), Item 16 (`249/403 = 61.79% -> 62%`), Item 12a (`123/196 = 62.76% -> 63%`), and the concluding section (`233/519 = 44.89% -> 45%`).

## Falsification Checks & Alternative Explanations

Three alternative hypotheses were tested against Check 1 before confirming `ARITHMETIC_IMPOSSIBILITY`:

- Alternative denominator (`n = 50`): `21/50 = 42.0%` is algebraically exact, but the sentence states `"35 of 50 trial reports included subgroup analyses, of which only 42% used tests of interaction"`, grammatically restricting the denominator to the 35 subgroup-reporting trials, and Assmann et al. observed 15 rather than 21 trials using interaction tests.
- Missingness or weighting: Assmann et al. evaluated all 35 published trial articles with subgroup analyses as unweighted binary observations (`items_per_score = 1`), leaving no missing denominator that could shift `n` below 35.
- Rounding rule sensitivity: both `ROUND_HALF_UP` and `ROUND_HALF_EVEN` map `15/35` to `43%`, with `min_abs_delta = 0.008571` exceeding the half-ULP bound `0.005`.

Upstream provenance falsification also prevented a false positive in Table 6 (`Adapted from table 3 of van Linschoten`, Reference 234). At the Table 6 header denominator `Control (n=66)`, the 12-month `Pain on activity` mean `3.54` fails GRIM (`233/66 = 3.5303`, `234/66 = 3.5455`). Fetching canonical upstream XML `PMC2764849` (van Linschoten et al., BMJ 2009;339:b4074) resolved that apparent failure: upstream Table 2 and Table 3 footnotes specify that 12-month means use available follow-up patients (`n = 58` exercise, `n = 59` control), and `209/59 = 3.5424` rounds cleanly to `3.54`. That same upstream comparison documented two non-kernel adaptation discrepancies introduced in CONSORT 2010 Table 6: both pain rows were printed as `(0-100)` instead of upstream `(0-10)`, and the available-case denominator footnote was omitted. Checking upstream `PMC2844941` (Hopewell et al., BMJ 2010;340:c723, Reference 17) likewise verified that the 2006 PubMed cohort size is `n = 616` (matching CONSORT 2010 paragraphs 10 and 243), whereas Item 6a (`p[61]`) misprints the same cohort as `614 RCTs`.

## Limitations & Scope of Verdict

This audit establishes one deterministic GRIM granularity impossibility (`42%` of `35` in Item 18) alongside clean reproduction across four major quantitative controls (Item 7b Z-test and Tables 4, 5, and 7) and three upstream-checked transcription notes (Table 6 pain scale labels, Table 6 omitted follow-up denominators, and Item 6a cohort count `614` vs `616`). Because `PMC2844943` is a reporting guideline summarizing prior surveys and reproducing exemplar tables, the confirmed defect documents a numerical reporting error in a secondary summary sentence rather than an original clinical trial calculation. Precheck screening found zero spinbot tortured phrases, and the funding note explicitly discloses public and industry support (`NIHR`, `CIHR`, `Johnson & Johnson`, `BMJ`, `ASCO`) with no contradictory zero-COI claim.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC XML records and RFC 3161 cryptographic timestamping.
