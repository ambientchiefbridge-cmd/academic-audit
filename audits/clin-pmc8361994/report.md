# Audit Report: clin-pmc8361994

Verdict: `REPRODUCED_CLEAN`. All audited registry alignments, enrollment totals, protocol amendment disclosures, and event-share calculations in the DELIVER rationale and design paper (`PMC8361994`, DOI `10.1002/ejhf.2249`) match the canonical ClinicalTrials.gov record (`NCT03619213`) and standard arithmetic bounds.

## Target Work & Canonical Source Anchors

The audited paper is Solomon et al. (2021), "Dapagliflozin in heart failure with preserved and mildly reduced ejection fraction: rationale and design of the DELIVER trial," published in European Journal of Heart Failure (ISSN `1388-9842`, epub 2021-06-09, print July 2021, received 2021-03-08, accepted 2021-05-18, 71-day editorial turnaround). OpenAlex identifies the record as `https://openalex.org/W3164477560` with `is_retracted: false`. The JATS `<contrib-group>` lists 16 authors (`contrib-type="author"`) and zero handling editors; no co-author was copied into `work_meta.editors`. Five authors list AstraZeneca (Gothenburg, Sweden; ROR `04wwrrg31`) directly as their affiliation.

Canonical verification relied on two SHA-256-pinned public records retrieved on December 20, 2026 (02:28 AM CST / `2026-12-20T08:28:00Z`):

- Europe PMC / NCBI PMC JATS XML (`pmc_pmc8361994`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8361994&retmode=xml`, 150,848 bytes, SHA-256 `6a59aa0f8a9072024a1c3fbba9580f2d405a46812b717f4b9e030c4bd7313e79`.
- ClinicalTrials.gov API v2 JSON (`ctgov_nct03619213`): `https://clinicaltrials.gov/api/v2/studies/NCT03619213`, 686,896 bytes, SHA-256 `828642642b0adac451586d29b1ac960bb2533993bd78fa85fae887618f0189da`.

The catalog priority profile (`priority_profile.json`, score 26.22) reports zero `confirmed_links`, one `clean_links` entry (`same_funder`: `NIDDK NIH HHS`, linked to `prec-pmc6776443`), and seven related catalog records (`cluster:team(1)`). Because there are no prior confirmed findings linked to this author group, institution, or venue, this audit serves as a standalone protocol-and-registry verification. Two companion trials cited in the Discussion (`NCT04157751` and `NCT04363697`) were also inspected in cache to confirm they are external comparator references rather than registrations of DELIVER.

## Audited Claims & Verbatim Quotes

Three quantitative and structural claims from `PMC8361994` were anchored verbatim to JATS XML XPaths and tested against the forensic kernel:

1. Abstract dual-primary endpoint and enrollment (`/pmc-articleset/article/front/article-meta/abstract/sec[2]/p`): "The primary endpoint is time-to-first cardiovascular death or worsening heart failure event (heart failure hospitalization or urgent heart failure visit), and will be assessed in dual primary analyses - the full population and in those with LVEF <60%. The study is event-driven and will target 1117 primary events. A total of 6263 patients have been randomized."
2. Statistical design event-share projection (`/pmc-articleset/article/body/sec[2]/sec[5]/sec[1]/p`): "It is anticipated that at least 70% of the primary endpoint events (i.e. approximately 780 events) will be contributed by the LVEF <60% sub-population."
3. Completed recruitment total (`/pmc-articleset/article/body/sec[2]/sec[5]/sec[1]/p`): "Recruitment was completed on 21 January 2021 with a total of 6263 patients randomized."

The protocol amendment disclosure in the same section states: "The study protocol was modified on 12 November 2020 introducing the current dual primary analysis, in which cardiovascular death or worsening heart failure events will be evaluated in both the full study population (as original primary analysis) and the population with LVEF <60%."

## Deterministic Forensic Verification

Three kernel checks were executed via `tools/verify_audit.py` against the pinned sources:

- `chk-nct03619213-registry-alignment` (`registry_diff`): compares both published dual-primary composite endpoints and randomized sample size (`6263`) against `NCT03619213`. Token Jaccard overlap is `0.8889` (threshold `0.25`), enrollment ratio is `1.0` (`6263 / 6263`), and zero divergences are returned even with `disclosed_in_paper` set to `false`. Result: `REPRODUCED_CLEAN`.
- `chk-event-share-arithmetic` (`contingency`): checks the anticipated LVEF `<60%` share of the `1117` target primary events (`table: [[780]]`, `reported_percentages: [{"count": 780, "denominator": 1117, "reported_pct": 70, "decimals": 0}]`). The ratio `780 / 1117` equals `69.83%`, which rounds to the stated `70%` at integer precision with zero arithmetic anomalies. Result: `REPRODUCED_CLEAN`.
- `chk-nct03619213-results-allocation` (`contingency`): cross-checks the posted `NCT03619213` participant-flow randomized allocation (`table: [[3131, 3132]]`, `reported_row_totals: [6263]`, `stated_subject_n: 6263`). Arm counts `3131` (dapagliflozin 10 mg) and `3132` (placebo) sum exactly to `6263`, matching the paper's stated randomized total. Posted outcome counts also show `512 + 610 = 1122` first primary composite events (aligned with the event-driven target of `1117`). Result: `REPRODUCED_CLEAN`.

Secondary endpoints registered on `NCT03619213` also match Table 2 of the paper: recurrent heart failure events plus cardiovascular death in the full population and in the LVEF `<60%` subpopulation, change from baseline in KCCQ total symptom score at 8 months, cardiovascular death, and all-cause mortality. The mechanism diagram is stored locally at `diagrams/mechanism.svg`.

![DELIVER protocol amendment and NCT03619213 verification flow](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Independent Schoenfeld sample-size recomputation checks whether the reported target event counts match the stated alpha, power, and hazard-ratio assumptions under 1:1 randomization (`d = 4 * (z_{alpha/2} + z_beta)^2 / (ln HR)^2`). For the original single-primary design (`HR = 0.80`, two-sided `alpha = 0.05`, `90%` power), the formula yields `844.09` events, matching the reported `844`. For the amended dual-primary design (`HR = 0.80`, two-sided nominal `alpha = 0.024`, `93%` power), the formula yields `1119.41` events, two events above the reported `1117` (which corresponds to `92.9%` power at `1114.97` events under normal approximation). This narrow difference is compatible with exact log-rank or software rounding rather than a structural mismatch.

In the posted `NCT03619213` results, `381 + 440 = 821` of the `1122` primary events occurred in the LVEF `<60%` subpopulation (`73.17%`), satisfying the paper's projection of at least `70%`. Testing the follow-up window was treated carefully: the paper describes an "anticipated median follow-up" of `27 months`, whereas `NCT03619213` reports a maximum outcome timeframe of `"Up to 42.1 months"`. Because median and maximum follow-up measure different quantiles of the censoring distribution, they do not contradict each other and were excluded from timeframe-divergence flagging.

## Falsification Checks & Alternative Explanations

Before finalizing `REPRODUCED_CLEAN`, four alternative defect hypotheses were checked:

1. Undisclosed protocol amendment: The paper explicitly discloses the 12 November 2020 modification introducing the dual-primary analysis and event-target increase (`844` to `1117`; `4700` to `6100` planned patients). `NCT03619213` `documentSection.largeDocumentModule` confirms `Prot_000.pdf` carries the identical date `2020-11-12`.
2. Undisclosed funding or competing interests: The paper does not claim zero competing interests. Its Funding and Conflict of interest section states: "The DELIVER study was funded by AstraZeneca. Conflict of interest: All authors have received research funding in the form of grants to institution from AstraZeneca and/or consulting to AstraZeneca." Five co-authors list AstraZeneca as their institutional affiliation.
3. Internal date and table-label consistency: Two minor wording variations appear inside `PMC8361994`. The Patients section states "The last patient was randomized on 18 January 2021," while Statistical considerations states "Recruitment was completed on 21 January 2021 with a total of 6263 patients randomized," a 3-day gap consistent with final site or IxRS closeout after last randomization. Table 3 prints `6200` for DELIVER patient count (`6200 / 6263 = 0.9899`, a `1.0%` rounding difference) and shortens the primary endpoint cell to `"CV death or HFH"`, omitting urgent heart failure visits that appear in the abstract, Table 2, and `NCT03619213`. Two copy-editing typos also exist: Table 1 drops squared superscripts on `LA area >=20 cm` and `LA volume index >=29 mL/m`, and the Discussion spells `EMPULSE` (`NCT04157751`) as `EMPUSLE`. None of these alter any endpoint, sample size, or statistical inference.
4. Text-recycling / spinbot screening: Precheck scanned the full XML text and flagged zero spinbot tells (`spinbot_tells_found: []`).

## Limitations & Scope of Verdict

`PMC8361994` is a trial rationale and design publication containing no efficacy results, baseline characteristic tables, regression coefficients, p-values, or patient-level datasets. Accordingly, GRIM, GRIMMER, SPRITE, NHST p-value recalculation, Carlisle-Stouffer baseline tests, and raw-data re-execution checks do not apply to this manuscript. The `REPRODUCED_CLEAN` verdict covers only the registry alignment, disclosed protocol amendment dates, event-count arithmetic, and randomized allocation totals verified against `NCT03619213`. It does not audit the subsequent primary-results paper or re-analyze individual participant data from `Prot_000.pdf` or `SAP_001.pdf`.

## License & AI-Assistance Disclosure

Audit narrative, metadata records (`proof.json`, `source_snapshot.json`, `manifest.json`), and local diagrams (`diagrams/mechanism.svg`) are released under `CC0-1.0`. Verification and reproduction scripts referenced by this repository are licensed under `Apache-2.0`.

This audit was prepared with AI assistance using the `antigravity-hourly` automated workflow executing deterministic base-branch verification kernels (`tools/verify_audit.py` and `tools/forensics/`) against SHA-256-pinned public sources.
