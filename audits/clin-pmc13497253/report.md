# Audit Report: Effect of food swap recommendations on the healthfulness and carbon footprint of grocery purchases in a naturalistic online store: A randomized parallel trial.

- Work ID: `clin-pmc13497253`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004847`
- PMCID: `PMC13497253`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13497253` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13497253&retmode=xml` (SHA-256: `c996223f31f98af3df8dd7ce63782e8fd44507f55d527903bbcf6325dc121a68`)
- `ctgov_nct06648226` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06648226` (SHA-256: `8c3bfea6f84d145d152ea7a718bdc8aaf18e8e271fc75bc6944716e8ef2740d2`)
- `gh_02_descriptive_tables` (`repo_code_file`): `https://github.com/rulm0000/swaps/blob/42845e265d47e66f2f222953a320cb9e3973fe19/02_descriptive_tables.do` (SHA-256: `f4ac61b6bbcda0e28747a84312c6ec0b58e2ea7abff196a107e5d87eb930a53a`)
- `gh_swaps_offered_csv` (`repo_code_file`): `https://github.com/rulm0000/swaps/blob/42845e265d47e66f2f222953a320cb9e3973fe19/output/tables/manuscript/swaps_offered_accepted_by_arm.csv` (SHA-256: `89552f18a7331cb5492bbdeda71ac8bc9542f9eeb44df98a9f95005c141d9d3e`)
- `data/dataset_A_nutri_and_carbon.dta`: participant trip-level analysis dataset from `rulm0000/swaps` commit `42845e265d47e66f2f222953a320cb9e3973fe19` (SHA-256: `bdf09b34f17ddbc0e1e1b8fc19d4a1ea7b34b860dffe0a44855fe32004205524`, 3,325 trip rows across 1,201 participants).

Grummon et al. (2026) conducted a four-arm randomized parallel trial in 1,201 US adults recruited via Prolific between May 7 and June 4, 2025, with follow-up completed June 25, 2025. Participants completed three weekly shopping visits in a simulated online grocery store: Visit 1 with no intervention (baseline), followed by randomization to control (n = 300), climate swaps (n = 301), health swaps (n = 300), or climate + health swaps (n = 300) for Visits 2 and 3. The manuscript was received November 14, 2025, accepted July 30, 2026, and published August 21, 2026 (258-day turnaround).

## Audited Claims & Verbatim Quotes

Two primary outcomes (Ofcom Nutrient Profiling Model healthfulness score and carbon footprint in kg CO2-eq per kg) and baseline participant characteristics were audited alongside secondary descriptive claims on swap offers. Exact verbatim anchors from `pmc_pmc13497253` include:

- Swaps offered (`sec021`): "visits, participants in the climate swaps arm were offered a mean [SD] of 2.4 [2.8] swaps, those in the health swaps arm 2.3 [2.7] swaps, and those in the climate + health swaps arm 3.6 [3.8] swaps. On average, participants"
- Discussion interpretation (`sec030`): "swap recommendations influence grocery purchases. Participants in the intervention arms were offered approximately 2-4 swaps, indicating that only approximately 20%-30% of their original selections received “C,” “D,”"
- Baseline protocol (`sec009`): "visit, participants shopped in the naturalistic online store, then answered survey questions. In the first visit (baseline), participants provided electronic informed consent and shopped in the store with no intervention. Participants were"
- Baseline healthfulness (`sec021`): "of grocery selections At baseline (no intervention), participants selected groceries with a mean [SD] healthfulness of 57.7 [8.2] on the 1-100 scale. Compared with control, the climate ( B = 2.4, 95% CI [1.1, 3.7]),"
- Registration (`sec004`): "Clinical trials registration ClinicalTrials.gov (NCT#06648226), first submitted October 16, 2024."
- Table 1 (`pmed.1004847.t001`): "Control n = 300 Climate swaps n = 301 Health swaps n = 300 Climate + health swaps n = 300 Age 18-25 years 601 (50%) 156 (52%) 139 (46%) 148 (49%) 158 (53%)"
- Table 2 (`pmed.1004847.t002`): "Healthfulness, Ofcom score (1-100) 2.4 (1.1, 3.7) <0.001 <0.001 0.25 4.7 (3.3, 6.0) <0.001 <0.001 0.50 4.0 (2.7, 5.4)"

## Deterministic Forensic Verification

Kernel verification across eleven checks in `proof.json` separates clean primary trial estimates from a confirmed descriptive drift in swap offer counts:

- Clean reproductions (`REPRODUCED_CLEAN`): ClinicalTrials.gov record `NCT06648226` confirms prospective submission on October 16, 2024, actual enrollment of 1,201, and matching primary outcomes (`chk_registry_alignment`). Table 1 age counts sum exactly across all four arms and down to 300, 301, 300, and 300 (`chk_table1_age_contingency`, chi-square p = 0.234). Table 2 linear mixed-model estimates, 95% confidence intervals, and Bonferroni-Holm corrections align algebraically (`chk_table2_primary_ci`), and sandboxed re-execution on `dataset_A_nutri_and_carbon.dta` reproduces baseline Ofcom healthfulness (`57.700062` vs `57.7`, `chk_repro_baseline_healthfulness`) and baseline carbon footprint (`8.461768` vs `8.5`). Editorial timeline (`chk_editorial_timeline_clean`, 258 days) and prose residue (`chk_llm_residue_clean`) checks pass cleanly.
- Confirmed findings (`UNDECLARED_SUBSET_DEPENDENCE` and `PAPER_CODE_IMPLEMENTATION_DRIFT`): Re-executing `repro.py` strictly across intervention Visits 2 and 3 (`visit_store in {2, 3}`, matching the text statement "Pooling across intervention visits") yields mean [SD] swaps offered of `3.772643 [2.700835]` in climate swaps (`n = 541` trips, 2,041 total offers), `3.564486 [2.636365]` in health swaps (`n = 535` trips, 1,907 total offers), and `5.656189 [3.293047]` in climate + health swaps (`n = 509` trips, 2,879 total offers). These values match `swaps_offered_accepted_by_arm.csv` (`3.7726433`, `3.564486`, `5.6561885`) and `02_descriptive_tables.do` lines 278-289 (`keep if inlist(visit_store,2,3)`), contradicting the published manuscript values of `2.4 [2.8]`, `2.3 [2.7]`, and `3.6 [3.8]` (`chk_repro_swaps_climate`, `chk_repro_swaps_health`, `chk_repro_swaps_combined`, `chk_code_drift_climate_csv`, `chk_code_drift_visit_filter`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In `dataset_A_nutri_and_carbon.dta`, baseline Visit 1 has `ttl_swapoffer = 0` for all 301 climate, 300 health, and 300 combined arm participants because no swap intervention was shown at Visit 1. When Visit 1 rows are pooled with Visits 2 and 3 (`visit_store in {1, 2, 3}`), the denominators expand from 541, 535, and 509 to 842, 835, and 809 while the numerators stay fixed (2,041, 1,907, and 2,879):

- Climate swaps: `2,041 / 842 = 2.423990`, SD `2.820773` (rounds to published `2.4 [2.8]`, delta from 3.772643 is `-1.3487`, or `-35.7%`).
- Health swaps: `1,907 / 835 = 2.283832`, SD `2.716353` (rounds to published `2.3 [2.7]`, delta from 3.564486 is `-1.2807`, or `-35.9%`).
- Climate + health swaps: `2,879 / 809 = 3.558714`, SD `3.780398` (rounds to published `3.6 [3.8]`, delta from 5.656189 is `-2.0975`, or `-37.1%`).

This pooling difference also propagates into the Discussion: dividing 2.3-3.6 swaps by the 11.3 average selected items produces 20%-32% ("approximately 20%-30% of their original selections received 'C,' 'D,' or 'F' grades"), whereas dividing the intervention-visit means (3.56-5.66) by 11.3 yields 31.5%-50.1%.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested and ruled out:

1. Rounding or decimal truncation: Differences of 1.28 to 2.10 swaps per trip exceed 1-decimal rounding tolerance (`+/-0.05`) by more than 25-fold across all three arms.
2. Denominator mismatch with swap acceptance rates: In the same Results paragraph, acceptance rates are reported as 25% (climate), 27% (health), and 27% (combined). In `dataset_A_nutri_and_carbon.dta`, `prop_swapaccept` is missing (`NA`) whenever `ttl_swapoffer = 0`, so `prop_swapaccept` automatically excluded Visit 1 (`0.2548`, `0.2702`, `0.2692`), leaving only `ttl_swapoffer` affected by Visit 1 zeros.
3. Git branch or pre-publication code differences: Commit `42845e265d47e66f2f222953a320cb9e3973fe19` (October 2, 2026, post-dating August 21, 2026 publication) on `main` and commit `1e1ca633aaa5e34579e2dceadcc64f673e6dd57b` on `claude/inspiring-albattani-uptw04` both restrict `ttl_swapoffer` to `visit_store in {2, 3}` and note in `02_descriptive_tables.do` lines 279-280 that keeping Visit 1 understates mean swaps offered.
4. Impact on primary outcomes: Mixed-effects models for healthfulness, carbon footprint, and secondary endpoints compare Visits 2 and 3 against Visit 1 and are completely unaffected by this descriptive summary calculation.

## Limitations & Scope of Verdict

This audit verified the JATS XML article, ClinicalTrials.gov `NCT06648226`, Table 1 and Table 2 statistics, and the public Stata analysis scripts and participant-level datasets in `rulm0000/swaps`. Raw Qualtrics survey exports and the licensed GreenChoice full store catalog are excluded from the public repository by data-use restrictions and were not re-processed from scratch; all descriptive and primary endpoint checks start from the deposited `.dta` files. No inference is made regarding intent, and the finding is strictly scoped to the published descriptive reporting of swaps offered and its downstream Discussion percentage.
