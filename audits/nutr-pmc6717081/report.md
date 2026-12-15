# Audit Report: Eligibility and subsequent burden of cardiovascular disease of four strategies for blood pressure-lowering treatment: a retrospective cohort study

- Work ID: `nutr-pmc6717081`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31359-5`
- PMCID: `PMC6717081`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the retrospective CPRD primary-care cohort analysis comparing four blood pressure treatment eligibility strategies in the UK population aged 30–79 years (`n = 1 222 670`, `32 183` incident cardiovascular disease events) published in *The Lancet* (2019; DOI `10.1016/s0140-6736(19)31359-5`, PMCID `PMC6717081`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6717081`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this observational cohort study.

Table 1 (`tbl1`) stratifies the cohort and each of the four strategy-eligible subcohorts by sex, age decade, QRISK2 risk tier, systolic blood pressure tier, and baseline antihypertensive use. Table 2 (`tbl2`) extrapolates cohort eligibility and 10-year cardiovascular event rates to the `29 344 080` UK census population aged 30–79 years under an assumed `20%` relative risk reduction (`RRR`).

## Audited Claims & Verbatim Quotes

Three deterministic checks verify Table 1 sex margins and age-stratum conservation plus Table 2 UK-extrapolated relative eligibility percentages:

1. Table 1 eligibility and sex breakdown (`tbl1`): `"Number of patients eligible 1 222 670 (100·0%) 481 859 (39·4%) 271 963 (22·2%) 327 429 (26·8%) 357 840 (29·3%) Follow-up time, median (IQR; years) 4·3 (2·5-5·2) 4·3 (2·5-5·2) 4·2 (2·5-5·2) 4·2 (2·5-5·2) 3·9 (2·4-5·2) Sex Men 530 618 (43·4%) 242 423 (50·3%) 134 958 (49·6%) 168 143 (51·4%) 209 882 (58·7%) Women 692 052 (56·6%) 239 436 (49·7%) 137 005 (50·4%) 159 286 (48·6%) 147 958 (41·3%)"`
2. Table 1 age strata (`tbl1`): `"Age (years) * 30-39 251 294 (20·6%) 38 399 (8·0%) 9270 (3·4%) 9293 (2·8%) 709 (0·2%) 40-49 317 280 (25·9%) 86 909 (18·0%) 31 623 (11·6%) 32 737 (10·0%) 9397 (2·6%) 50-59 281 786 (23·0%) 121 185 (25·1%) 58 146 (21·4%) 69 414 (21·2%) 55 263 (15·4%) 60-69 238 774 (19·5%) 139 937 (29·0%) 87 968 (32·3%) 120 577 (36·8%) 159 184 (44·5%) 70-79 133 536 (10·9%) 95 429 (19·8%) 84 956 (31·2%) 95 408 (29·1%) 133 287 (37·2%)"`
3. Table 2 UK population eligibility, 20% RRR, and NNT (`tbl2`): `"Estimated eligibility in UK population aged 30-79 years (n=29 344 080) Predicted outcomes over 10 years among eligible patients if all patients were untreated * Events that could be avoided with treatment of all eligible patients † Patients needed to treat for 10 years to avoid one event Additional patients eligible compared with 2011 NICE guideline (n=6 527 112) Additional events avoided compared with 2011 NICE guideline (n=233 152) Blood pressure threshold 11 564 616 (39·4%) 1 507 615 301 523 38 5 037 504 (77·2%) 68 371 (29·3%) 2011 NICE guideline 6 527 112 (22·2%) 1 165 760 233 152 28 .. .. Proposed 2019 NICE guideline 7 858 296 (26·8%) 1 351 164 270 233 29 1 331 184 (20·4%) 37 081 (15·9%) QRISK2 10-year risk threshold 8 588 160 (29·3%) 1 614 606 322 921 27 2 061 048 (31·6%) 89 769 (38·5%)"`

## Deterministic Forensic Verification

1. `chk-t1-cohort-sex-contingency` (`contingency`): Splitting the `1 222 670` cohort into BP-threshold eligible (`481 859`: `242 423` men `[50.3%]`, `239 436` women `[49.7%]`) and ineligible (`740 811`: `288 195` men, `452 616` women) reproduces all marginal totals (`530 618` men `[43.4%]`, `692 052` women `[56.6%]`) and percentages at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-age-partition-conservation` (`supplement_conservation`): The five age bands in the whole cohort (`251 294 + 317 280 + 281 786 + 238 774 + 133 536`) sum to exactly `1 222 670` with zero missing values. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-additional-eligible-contingency` (`contingency`): Relative to the 2011 NICE UK eligible baseline (`6 527 112`), the printed increments for the proposed 2019 NICE guideline (`1 331 184 / 6 527 112 = 20.39%`, printed `20.4%`) and QRISK2 >=10% (`2 061 048 / 6 527 112 = 31.58%`, printed `31.6%`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All uncounted secondary arithmetic relations across Table 1, Table 2, and Results (`cesec70`) were also checked and found internally consistent. First, Table 1 cohort eligibility proportions (`481 859 / 1 222 670 = 39.41%`, `271 963 / 1 222 670 = 22.24%`, `327 429 / 1 222 670 = 26.78%`, `357 840 / 1 222 670 = 29.27%`) match Table 2's UK-population eligibility percentages (`39.4%`, `22.2%`, `26.8%`, `29.3%`) via uniform census scaling (`29 344 080 / 1 222 670 = 24.0000`, so every UK count in Table 2 equals `24` times its CPRD Table 1 count). Second, all four Table 2 avoided-event projections equal exactly `20.00%` of predicted 10-year untreated events (`301 523 / 1 507 615`, `233 152 / 1 165 760`, `270 233 / 1 351 164`, `322 921 / 1 614 606`), and rounded integer NNTs (`11 564 616 / 301 523 = 38.35 -> 38`, `28.00 -> 28`, `29.08 -> 29`, `26.60 -> 27`) agree cleanly. Third, incident CVD event shares in `cesec70` (`15 136`, `17 899`, `20 388`, `21 851` out of `32 183`) match `47.0%`, `55.6%`, `63.4%`, and `67.9%`.

## Falsification Checks & Alternative Explanations

We verified Table 1's QRISK2 (`864 830 + 216 349 + 95 167 + 46 324 = 1 222 670`) and systolic blood pressure (`100 345 + 187 402 + 603 024 + 289 745 + 35 618 + 6 536 = 1 222 670`) partitions across all five columns; each sums identically without missingness because QRISK2 used population-average imputation for missing inputs (`cesec40`).

## Limitations & Scope of Verdict

This audit evaluates arithmetic consistency within the JATS XML tables and prose (`n = 1 222 670`, `tbl1`, `tbl2`, `cesec70`) and does not audit individual-level CPRD EHR records or the supplementary appendix. All evaluated counts, percentages, and NNT projections reproduce cleanly.
