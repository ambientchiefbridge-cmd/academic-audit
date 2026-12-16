# Reassessing the archive

## December 15, 2026 edition

The [dated ledger](docs/data/replay-2026-12-15/index.json) covers 1,923 submissions through [b262852d](https://github.com/ambientchiefbridge-cmd/academic-audit/tree/b262852d). Each article links to its individual record in the same directory. The [public change feed](docs/data/api_changes.json) includes dated reassessment events after the original publications. Compare the original check ID and classification with the recalculated result, evidence status and any reason for review. The original proof, report, timestamp and manifest stay in place.

| Original checks | Count | Interpretation |
| --- | ---: | --- |
| Reproduced | 10,042 | Matched evidence, accepted anchors and same classification |
| Provisional | 388 | Arithmetic only, changed or missing evidence, unverified anchor or migrated parameters |
| Invalid | 80 | Inputs do not support the requested calculation |
| Disagreement | 75 | The updated verifier returned a different classification with matching evidence |
| Inconclusive | 51 | Available evidence does not resolve the difference |
| Blocked | 7 | A required source was unavailable |
| **Total** | **10,643** | **26 additional comparisons are recorded separately** |

The initial replay showed 1,438 papers where selected checks passed, 386 with supported discrepancies and 99 requiring review. Of the latter, 66 previously passed and 33 had findings. Two previous passes acquired independently supported table findings.

- [D-dimer cohort](docs/data/replay-2026-12-15/nutr-pmc7439969.json) covers the incorrect printed percentage and three Pearson calculations in [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7439969/#t0015).
- [Educational games](docs/data/replay-2026-12-15/educ-pmc9901295.json) covers two Levene tests and two correlations in [Tables 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9901295/#tab2).
- [Mortality totals](docs/data/replay-2026-12-15/nutr-pmc11126520.json) includes all 25 age rows for each of two annual totals. [Exposure means](docs/data/replay-2026-12-15/appl-pmc9480977.json) uses valid measurements in each site and arm. The two remaining checks of [this trial](docs/data/replay-2026-12-15/clin-pmc9170782.json) reproduce participant counts and duration and the follow-up distinguished the two registered populations.
- The [dementia commission](https://pmc.ncbi.nlm.nih.gov/articles/PMC12695677/) received a correction. [The retraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC10834372/) concerned a different article. The audit's numerical discrepancy remains separate from its publication history.

A pass requires at least two supported comparisons. A disagreement prompts review unless a separately recorded resolution addresses it. The effective view filters unsupported check IDs. Passing some tests provides no assurance about unexamined claims. A new counter-proof needs the target check ID, matching family, changed inputs and correction basis. Other discrepancies stay open. Selected checks that pass can coexist with a publication retraction. Review cases are omitted from the two-state Evidence Guide export and remain available through the public reference index and audit ledger.

### Completed reviews

All 99 cases marked `REVIEW_REQUIRED` in the December 15 replay now have [individual decisions](docs/data/reviews-2026-12-15/index.json) and a [CSV summary](docs/data/reviews-2026-12-15/reviews.csv). The public index has **1,490 selected passes, 433 confirmed discrepancies and zero pending reviews**. Of 66 earlier passes, 52 remained passes and 14 acquired supported differences. All 33 earlier findings retained at least one discrepancy, sometimes on narrower grounds. A difference can concern a printed last digit, sample count, registration date or label. Its relevance to the main result requires separate evidence.

Codex reviewed 251 flagged checks against the reports and available sources. The 38 excluded comparisons are omitted from the effective results. The 213 retained comparisons include 25 cases of compatibility under explicit rounding or model assumptions and two confirmed by refitting a model from public data. Nine additional comparisons cover differences identified in the source review. This is an AI-assisted review. The historical replay, including its original reasons for review, remains unchanged. The wider evidence screen below includes other research leads that do not automatically change an audit decision.

- Each decision records the reviewed payload and replay hashes. The current pointer binds both indexes. A changed source remains identified as changed, even when a complete passage still matches. The passage comparison omits malformed legacy number fragments. A passage match alone cannot establish numerical accuracy.
- The [publisher copy](https://muse.jhu.edu/pub/56/article/1009317/pdf#page=2) supported the worked examples in Tables 1 and 2. The original PDF hash remains unverified. A separate unmatched editorial date passage in educ-pmc8545464 was excluded.
- For the [shopping trial](https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004284), the [republished paper](https://doi.org/10.1371/journal.pmed.1004357) still reports the two disputed intervals. The [reanalysis](tools/review_count_model.py) uses the public [Harvard Dataverse file](https://doi.org/10.7910/DVN/HQMFUS). It fits the arm-only Poisson model with robust covariance. The four reported arm sizes uniquely identify the groups. All means match. Both disputed interval widths must be at least 0.40 even with rounding. The maximum widths from the robust, finite-sample and log-scale alternatives are 0.236 and 0.214. Only aggregate results and the input digest are published.
- Timing entries compare first submission on ClinicalTrials.gov with study completion for that record. They cannot establish whether another registration existed, why a submission occurred later or whether an outcome changed.

Run `python tools/review_ledger.py` to validate the edition and CSV. With the reviewed file versions cached, add `--sources` to recheck all local passages and the new table anchors. The publisher-only copy requires separate examination. To reproduce the shopping analysis, download the public ZIP in tabular format and run `python tools/review_count_model.py path/to/archive.zip`. Compare the result with the model field for psyc-pmc10545115 in the ledger.

### Evidence limits

All archived payload digests matched. For 68 submissions Git normalized line endings. Restoring CRLF only where it exactly reproduced each file hash also reproduced the signed payload digest. This is a payload integrity check. It does not renew timestamp certificates. The external source counts are 2,457 matching, 802 changed, 20 unavailable and six unverified, counting each snapshot entry. External sources can change independently of a sealed submission. The replay retains the current digest for changed inputs.

The [evidence screen](docs/data/concealment_retro_scan.json) covers all 1,923 records. A detector surface means potential applicability. The screen uses matching cached inputs. Missing historical versions, inaccessible figures or datasets, unavailable external services and untested designs remain gaps. The XML screen parsed 1,887 articles. A text lead requires manual verification of method, rounding, population and context. The [review queue](docs/data/replay-2026-12-15/review-queue.csv) includes eligibility, possible omissions and source leads. Queue membership carries no verdict.

The bibliography join used the [Crossref Retraction Watch dataset](https://gitlab.com/crossref/retraction-watch-data/-/tree/b927a7f) from December 14, 2026. It matched 42 of 69,000 distinct cited DOIs by original DOI and retraction type. Evaluate timing, disclosure and reliance on that reference before drawing conclusions. Author overlap, common control groups, licensed figure reuse and standard language also require checking before adjudication.

## Submitting a new audit

Use `python tools/desk.py schema` for the check list. A sealed proof needs `examination_inventory` entries for the primary result, abstract, table and supplement. Repeat roles for additional endpoints and omitted observations. Every entry needs a claim, role, location and status. Include a check ID for pass or discrepancy. Use explained, inconclusive, unavailable or untested with a reason for everything else. Include `registry_history` with a reason if no historical registration is accessible.

```json
{
  "role": "primary",
  "claim": "Difference at week 12 in all randomized participants",
  "location": "Table 2, row 4, treatment minus control",
  "status": "pass",
  "check_id": "primary-week12"
}
```

On a check, `input_bindings` keys are dotted paths into params. Locator 0 refers to the main quotation and 1 onward to additional locators. Preserve signs, group, units, denominator, time point and printed precision. Bind each required numeric value to an exact token. For a two-cell calculation, use operation sum, difference or ratio and two operands, each specifying locator, cell and literal. The binding's top-level locator and literal identify the supporting source passage.

```json
{
  "input_bindings": {
    "stat": {"locator": 0, "cell": "Table 2 row 4 F", "literal": "3.987"},
    "df1": {"locator": 0, "cell": "Table 2 row 4 df1", "literal": "1"},
    "df2": {"locator": 0, "cell": "Table 2 row 4 df2", "literal": "72"},
    "reported_p": {"locator": 0, "cell": "Table 2 row 4 p", "literal": "0.0520"}
  }
}
```

For NHST specify stat_decimals, p_operator, p_decimals and the one-sided alternative where applicable. Use df1_decimals and df2_decimals for rounded degrees of freedom. If interpreting an operator, retain the literal and supply literal and reason in the operator_interpretation object. Use the specified contingency test. Regression beta and SE must share a scale. Supply residual df or an explicitly justified normal reference for probabilities. A confidence level is a fraction. A summary-only rerun needs summary_only_reason. Include hashes of data files and the split manifest for data reruns.

For headline impact supply `headline_evidence` with check_id, primary_claim quoted from the check's anchored source, corrected_result, reason and reviewed_by. Use unclear until reviewed. A direct link without verified bytes cannot establish a quotation.

### Additional comparison modes

The `claim_consistency` check takes mode and inputs. [Tests](tests/test_reassessment.py) show complete input shapes. Use two distinct anchored locations for documentary comparisons.

| Mode | Required evidence |
| --- | --- |
| matched | Left and right values in the same endpoint, time, arm, population, adjustment, scale and unit. Include location and decimals. Compare direction, qualifiers, confidence bounds or stars when available. |
| holm, bh | Entire raw and adjusted probability family, its size, completeness and printed precision |
| endpoints | Published and specified lists, including role, arm, population, time and harmonized endpoint. Include harms and secondary outcomes where available. |
| margin | Declared direction, confidence level, relevant bounds, prespecified margin and reported decision |
| interaction | Independent group effects and standard errors on a common scale. Dependent estimates need a covariance-aware analysis. |
| flow | Exhaustive disjoint counts in a shared unit at a single stage |
| design | Specified and implemented paired, repeated, weighted or clustered design, fixed effects, event direction, fitting and tuning partitions |
| split, join | Two pinned CSV sources and grouping keys. Use iso_time for chronological holdouts. Check inner-join cardinality, uniqueness and missingness. |

Registry comparisons use published_primary_outcomes, published_timeframe and analyzed_n within paper_claims. Mark complete_primary_list only for exhaustive lists. Bind a quoted explanation to each difference in disclosures. Optional first_public_source_id, last_precompletion_source_id, protocol_source_id and sap_source_id refer to pinned structured records in the supported registry format. Archive native material separately. Verify version dates, endpoint crosswalks and population definitions. A lexical mismatch remains a lead until checked. The pooling verifier supports fixed inverse-variance and DerSimonian–Laird models. Include trial_id, cohort_id, control_id, weight_pct and event_direction when available. Overlapping studies trigger review.

## Headline review

The [223 decisions](docs/data/headline-2026-12-15/index.json) cover the entire group whose headline impact was unclear after the follow-up. The [CSV](docs/data/headline-2026-12-15/impacts.csv) lists the paper, finding IDs, source version, judgment and rationale. The [14 previous passes](https://academicaudit.site/audits/?filter=new_findings) from that follow-up are included in the 223. All 14 retain their main conclusions.

| Consequence for the reported claim | Papers |
| --- | ---: |
| Statistical conclusion changes under the reported method | 13 |
| Evidence supports a narrower or more tentative claim | 18 |
| Material change in effect size with direction preserved | 1 |
| Main conclusion unchanged | 191 |

Codex compared the article abstracts with 524 supported discrepancy checks and the relevant results, methods and audit evidence. A headline can include several named results. The review flags a paper when at least one such result needs revision, even when other outcomes stand. The explanations distinguish a recalculation from an unresolved conflict among reported values, sensitivity to analysis choices, or limits on generalization. These judgments neither establish intent nor independently replicate the full study. Across the 433 findings, 32 affect a headline claim and 401 leave it intact, including 210 with earlier classifications.

The replay pointer binds this interpretation to the previous two ledgers. Each decision records the checked article version, including nine refreshed sources. Affected claims also include an abstract excerpt, a supporting check ID and the consequence for the claim. An accepted counter-proof clearing a finding retires its decision from the current view. The historical record stays available.

Run `python tools/impact_ledger.py` to reconstruct the eligible cohort and validate the CSV. With the original review cache, add `--sources` to verify the article digests and quoted passages. The source comparison verifies the evidence trail. The assessment of which results matter to the conclusion remains an interpretive judgment.

### Follow-up on the 32 affected papers

The [case records](docs/data/conclusions-2026-12-15/index.json) and [download](docs/data/conclusions-2026-12-15/reviews.csv) supersede the initial impact decisions for those 32 papers. Seven specific claims are contradicted, 23 are weakened and two were misclassified. This brings the archive to 30 affected and 403 intact among 433 findings. A failed significance claim does not establish the opposite effect. No paper was rejected wholesale.

We checked article availability statements, DataCite relationships, Figshare, Europe PMC correction records and linked sources. Nine cases used an original dataset, workbook, observation table or released research artifact. For the other 23 we relied on the reported results and supporting material. A public listing alone does not establish access. The 106 checks yielded 104 matching reproductions and two provisional checks for the trial with refreshed article and registry records. We kept the narrower current-registry interpretation.

Run `python tools/conclusion_reviews.py` to verify coverage and `python tools/recheck_conclusions.py` for the pooled distribution and duplicate counts. For the event and atlas checks save Harvard Dataverse files [6419609](https://dataverse.harvard.edu/api/access/datafile/6419609) and [6419607](https://dataverse.harvard.edu/api/access/datafile/6419607) as `ae6419609.xlsx` and `ae6419607.xlsx`, and the [AFNI archive](https://afni.nimh.nih.gov/pub/dist/atlases/macaque/nmt/NMT_v2.0_sym.tgz) as `222.tgz`. With openpyxl installed add `--files DIRECTORY`. The script verifies digests and reports aggregate counts only. No original participant records from this review are redistributed.

## Reproduction and calibration

Run from a clean checkout in an isolated environment with Python, NumPy, SciPy, lxml, Pillow and pypdf. Fetch only authorized public sources. Review archived scripts before enabling execution. Replace YYYY-MM-DD with a fresh edition date for later publications. A completed edition is immutable. Resume only an interrupted unpublished run against unchanged inputs.

```text
python tools/cache_audit_sources.py
git clone https://gitlab.com/crossref/retraction-watch-data.git .desk/retractions
git -C .desk/retractions checkout b927a7f
python tools/retro_scan_completed_audits.py --from-cache
python tools/reassess.py --edition YYYY-MM-DD --run-reviewed-scripts
python tools/calibrate.py --seed academic-audit-2026-12-15-b262852d
python tools/render_site.py --rebuild-audit-cards
python tools/check_release.py --rebuild-articles
python -m unittest discover -s tests -p "test_*.py"
```

[Calibration](docs/data/replay-2026-12-15/calibration.json) selected one record per nonempty combination of original verdict, track, publication date, contributor model and check depth. Among 375 records, 413 independently calculated NHST probabilities agreed with the updated calculation. Of 463 first percentages, 405 agreed with print and 58 differed. These use saved inputs and include known findings. Estimating false alarms and missed errors requires independent masked source extraction and adjudication.

The [prospective frame](docs/data/replay-2026-12-15/frame.csv) excludes previously audited works, other cohorts and works without a PMCID. It ranks eligible IDs by seeded SHA-256 within track. The first five per track give 40 draws from 36,712 candidates. Track selection probability, completion and exclusions separately. Resolve missing outcomes before weighting. This prospective draw is separate from the historical priority queue. Historical rates describe completed work only.
