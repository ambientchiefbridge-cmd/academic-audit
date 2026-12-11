# Audit Report: Development of a Twitter-based intervention for smoking cessation that encourages high-quality social media interactions via automessages.

- Work ID: `clin-pmc4376170`
- Track: `clinical-trials`
- DOI: `10.2196/jmir.3772`
- PMCID: `PMC4376170`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc4376170` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4376170&retmode=xml` (SHA-256: `33f369c23ff99b60fe641c1dafaffe06b3cd7123548e2979bcbfa95d41901426`)
- `ctgov_nct01602536` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01602536` (SHA-256: `23b88f548e24508130e967bf538a38d8ff45f3961ce398a9c3b66ca9185e6da9`)

Pechmann et al. (2015) report a Stage I Early Therapy Developmental Trial of Tweet2Quit, a web-based smoking cessation intervention delivered in two consecutive, closed, 20-person Twitter support groups (`total N = 40`) conducted in 2012. All participants received 8 weeks of nicotine patches, referral to Smokefree.gov, daily morning autofeedback on prior-day tweeting, and daily discussion automessages (58 automessages in Group 1; 100 in Group 2) over 100 days, with self-reported 7-day point prevalence abstinence assessed at 7, 30, and 60 days post quit date. JATS editorial metadata records receipt on 2014-08-09, acceptance on 2015-01-21, and publication on 2015-02-23 (`165` turnaround days), with funding acknowledged under NIDA `R34 DA030538`, `P50 DA09253`, and NIMH `R01 MH083684`. Two canonical sources ground this audit: the PMC JATS XML (`pmc_pmc4376170`) and the ClinicalTrials.gov APIv2 record for `NCT01602536` (`ctgov_nct01602536`), supported by archival inspection of the 2012-10-19 Wayback Machine snapshot of `NCT01602536`.

## Audited Claims & Verbatim Quotes

Methods (`pmc_pmc4376170`, `.//body`) specifies a mutually exclusive content taxonomy and total sample size:

> "by setting up two consecutive online quit-smoking groups with 20 adult smokers per group (total N=40). Recruitment, screening, informed consent, assessments (baseline, 7, 30, and 60 days), and intervention delivery all occurred online. The research took place in 2012"

> "A codebook was created with 15 mutually exclusive and collectively exhaustive content codes, and each tweet received a single code (see Table 2)."

Results (`pmc_pmc4376170`, `.//body`) partitions the `2,867` observed tweets into two disjoint subsets summing to the total:

> "Across the two groups, the total tweet volume was 2867 or an average of 72 tweets per group member; also 78% of the group members tweeted at least once. Automessages generated 22.78% (653) of the tweets, while the remaining 77.22% (2214) of the tweets were spontaneous."

Table 1 (`pmc_pmc4376170`, `.//table-wrap[@id='table1']`) reports `N = 653` automessage-generated tweets across seven named categories plus three categories in footnote `a`, including:

> "have quit smoking for an entire month! Congratulations! How does it feel? Emotional 9.0 (9) 3.0 (19)"

> "Expressions of confidence about quitting Do you feel confident that you are now a nonsmoker? Self-identity 5.0 (5) 6.0 (39) a 16.0% (16/100) of automessages asked about the intervention, eliciting 11.0% (72/653) of automessage-generated tweets."

Table 2 (`pmc_pmc4376170`, `.//table-wrap[@id='table2']`) reports `Total tweets (N=2867)` and `Spontaneous tweets (N=2214, 77%)` across nine named categories plus footnote `a` Miscellaneous, including:

> "Identification of roadblocks to quitting ... Functional 10.01 (287) 10.00 (221) 1.02 (0.08) .754"

> "Identification of rewards for quitting ... Emotional 8.00 (229) 5.01 (111) 1.26 (0.16) .065"

> "Expressions of confidence about quitting I quit once before so I'm counting on doing it again Self-identity 3.00 (86) 2.98 (66) 1.71 (0.42) .032"

> "Miscellaneous topics comprised 8.00% (229/2867) of total tweets and 6.01% (133/2214) of spontaneous tweets"

Finally, the Abstract (`pmc_pmc4376170`, `.//abstract`) anchors the clinical trial registration and Table 1 correlation, while Results anchors baseline age and correlation tests:

> "Trial Registration Clinicaltrials.gov NCT01602536 ; https://clinicaltrials.gov/ct2/show/ NCT01602536"

> "participants’ responses to those daily automessages were related in terms of their content ( r =.75, P =.012)."

> "Participants averaged 36.5 years of age (SD 9.5, range 20-57)"

## Deterministic Forensic Verification

1. **Cross-table and single-table contingency checks (`chk_contingency_table1_table2_conservation`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Constructing the `10 x 2` contingency matrix `[Automessage (Table 1), Spontaneous (Table 2)]` against `reported_row_totals` from Table 2 `Total tweets (N=2867)` yields exact column sums `653` and `2,214` (grand total `2,867`), but **7 of 10 rows fail row-sum conservation**:
   - Sharing of smoking histories: `248 + 443 = 691` vs. `688` reported (`-3`).
   - Expressions of emotional support: `19 + 620 = 639` vs. `631` reported (`-8`).
   - Assertions of abstinence: `33 + 310 = 343` vs. `344` reported (`+1`).
   - Identification of roadblocks: `52 + 221 = 273` vs. `287` reported (`+14`).
   - Setting of a quit date or use of nicotine patches: `13 + 111 = 124` vs. `115` reported (`-9`).
   - Expressions of confidence about quitting: `39 + 66 = 105` vs. `86` reported (`-19`, a `22.1%` discrepancy relative to `86`).
   - Miscellaneous / Intervention: `72 + 133 = 205` vs. `229` reported (`+24`).
   Three single-table `(%, n)` pairs also fail decimal rounding against their stated denominators: `19 / 653 = 2.9096%` (rounds to `2.9%`, reported `3.0%` in Table 1), `229 / 2867 = 7.9874%` (rounds to `7.99%`, reported `8.00%` twice in Table 2), and `221 / 2214 = 9.9819%` (rounds to `9.98%`, reported `10.00%` in Table 2).

2. **Trial registry alignment (`chk_registry_diff_nct01602536`, `REGISTERED_ENDPOINT_DIVERGENCE`)**: Comparing `ctgov_nct01602536` against `pmc_pmc4376170` detects two undisclosed divergences. First, `statusModule` records `startDate = 2012-01` and `studyFirstSubmitDate = 2012-05-17`, a retrospective submission lag of `137` days (exceeding the `90`-day threshold), plus `lastUpdatePostDate = 2024-10-31` (`3,802` days after `primaryCompletionDate = 2014-06`). Second, the canonical ClinicalTrials.gov record specifies a randomized, parallel-assignment trial with `actual enrollment = 160` (`80 Twitter` vs. `80 Control`), whereas `PMC4376170` analyzes a nonrandomized treatment-only cohort of `N = 40` (`ratio = 40 / 160 = 0.25`) without mentioning either retrospective registration or the 160-participant randomized design in the manuscript text.

3. **Independent clean checks (`REPRODUCED_CLEAN`)**: Four additional checks reproduced cleanly:
   - `chk_nhst_table1_correlation`: `r = 0.75`, `df = 8` (`n = 10` categories) yields exact `p = 0.012478` (and `r = 0.7540`, `p = 0.01177` from the Table 1 vectors), matching reported `P = .012`.
   - `chk_nhst_total_spont_correlation`: `r = 0.94`, `df = 8` yields exact `p = 5.27e-5` (vector `r = 0.9432`, `p = 4.24e-5`), consistent with `P < .001`.
   - `chk_grimmer_baseline_age`: `N = 40`, mean `36.5`, SD `9.5` is GRIMMER-feasible (witness `sum = 1458`, `sum_sq = 56628`, exact SD `9.4515`).
   - `chk_grim_tweet_volume_mean`: `N = 40`, `2,867 / 40 = 71.675` rounds to the reported integer mean of `72`.
   In supplemental offline checks, all 12 reported GEE odds ratios, delta-method standard errors, and p-values in Table 2 and Results were consistent within 2-decimal rounding bounds, and baseline sex, race, marital status, and education percentages (`60%`, `95%`, `58%`, `43%`) matched integer counts out of `N = 40`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Counterfactual arithmetic explains exactly how the Table 1 and Table 2 discrepancies arose. Across all 10 categories in Table 2 `Total (N=2867)` and all 10 categories in Table 2 `Spontaneous (N=2214)`, every printed integer count equals `round(k% * N / 100)` for a whole-number percentage `k%` (`24%, 22%, 12%, 10%, 8%, 6%, 4%, 3%, 3%, 8%` for Total; `20%, 28%, 14%, 10%, 5%, 6%, 5%, 3%, 3%, 6%` for Spontaneous). For instance, `round(0.03 * 2867) = 86` and `round(0.03 * 2214) = 66`, while in Table 1 `round(0.06 * 653) = 39`. Reconstructing counts `n` from integer-rounded percentages introduces rounding drift of up to `±0.5%` of `N` (`±14.3` tweets for `N=2867`, `±11.1` for `N=2214`, `±3.3` for `N=653`), explaining how `39 + 66 = 105` exceeded `86` by `+19` tweets (`105 / 2867 = 3.66%` vs. `3.00%`). Similarly, printing `8.00` next to `229` (`7.9874%`) and `10.00` next to `221` (`9.9819%`) reflects retaining integer-rounded percentages alongside back-calculated `n`, and in Table 1 `3.0 (19)` appears to reflect adjusting `round(0.03 * 653) = 20` down by `1` to `19` so the column summed to `653`. Under exact conservation, only a shift of `-19` tweets across `(Auto, Spont)` for Confidence (or `+19` in Total) restores row balance. Crucially, the paper's GEE regression models used unrounded day `0-60` counts (`N = 2,460`), so the `OR`, `SE`, and `P` estimates are unaffected by the summary-table count reconstruction.

For `NCT01602536`, restoring clean alignment would require either disclosing the 137-day retrospective submission (`2012-01` vs. `2012-05-17`) and explaining the Phase I (`N=40`) versus Phase II (`N=160`) structure in `PMC4376170`, or registering the Phase I developmental study under its own prospective NCT record.

## Falsification Checks & Alternative Explanations

We tested four alternative explanations before confirming either verdict:

1. **Integer-percentage rounding feasibility (`Table 1 & Table 2`)**: Grid search across all integer pairs `(a_i, s_i)` whose integer-rounded percentages match Table 1 and Table 2 shows that feasible latent integer counts summing to `653` and `2,214` exist (`sum a_min = 628 .. 680`, `sum s_min = 2133 .. 2301`), except that `Miscellaneous` requires `a_misc >= 73` and `s_misc >= 141` (`>= 216 / 2867 = 7.53% -> 8%`) if `72` intervention-question tweets were the entire automessage miscellaneous pool. However, this does not falsify `CONTINGENCY_MARGIN_IMPOSSIBILITY`: the published tables present exact integer counts and 2-decimal percentages (`3.00%`, `2.98%`, `8.00%`, `10.00%`) with zero footnote disclosure that `n` was back-calculated from integer percentages, leaving printed part-whole totals (`105` vs. `86`) and three single-table ratios (`19/653`, `229/2867`, `221/2214`) mathematically inconsistent as published.
2. **Table footnotes and overlapping codes**: Methods explicitly specifies 15 mutually exclusive, single-code assignments (`653 + 2,214 = 2,867`), and Table 1/Table 2 footnotes `a` contain no missing-tweet or multi-label caveat.
3. **Umbrella Phase I/II registration (`NCT01602536`)**: Inspection of the 2012-10-19 Wayback Machine snapshot of `NCT01602536` shows that the original 2012 registry entry explicitly described both Phase I (`40 participants in 2 quit-smoking Twitter groups`) and Phase II (a planned two-arm RCT, then `Estimated Enrollment: 280`, `Start Date: July 2012`, `Primary Outcome: 30 days`), before later updates changed the canonical record to `Start Date: 2012-01`, `Enrollment: 160` (`RANDOMIZED`, `PARALLEL`), and `Primary Outcome: 60 days` while retaining `PMC4376170` (`PMID 25707037`) as a derived reference. That archival history explains why `40` vs. `160` arose from reusing one umbrella NCT identifier across a two-phase R34 grant, rather than from participant dropout; nevertheless, `PMC4376170` does not disclose the umbrella structure, the design mismatch (`N=40` nonrandomized vs. `N=160` randomized), or the 137-day retrospective submission (`2012-01` vs. `2012-05-17`).
4. **Post-quit-date abstinence and patch-use percentages**: Reported group percentages (`57%` abstinence and `50%` patch use in Group 1 at day 30 with `65%` survey response `13/20`; `82%` and `42%` patch use in Group 2) cannot arise directly from `k/13`, `k/19`, or `k/16`, but Methods notes item-level non-responses were coded as missing and GEE models estimated adjusted probabilities over time, so these percentages are plausibly explained by item missingness or model-adjusted rates and are not flagged.

## Limitations & Scope of Verdict

This audit is restricted to the canonical PMC JATS XML (`pmc_pmc4376170`), the ClinicalTrials.gov APIv2 JSON (`ctgov_nct01602536`), and read-only inspection of the 2012-10-19 Wayback Machine snapshot of `NCT01602536`. Participant-level tweet logs, survey microdata, SAS `Proc Genmod` code, and raw figure data for Figures 1–4 were not publicly deposited and could not be re-executed. Both confirmed findings reflect verifiable reporting and arithmetic discrepancies in the published tables and registry record and carry no inference of personal intent.
