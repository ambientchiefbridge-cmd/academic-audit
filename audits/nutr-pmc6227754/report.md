# Audit Report: Global, regional, and national incidence, prevalence, and years lived with disability for 354 diseases and injuries for 195 countries and territories, 1990-2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6227754`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32279-7`
- PMCID: `PMC6227754`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2017 non-fatal health loss systematic analysis published in *The Lancet* (2018; DOI `10.1016/s0140-6736(18)32279-7`, PMCID `PMC6227754`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6227754`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this observational burden study.

Table 1 (`tbl1`, 756 rows) tabulates `2017` global prevalence, incidence, and years lived with disability (YLDs, in thousands) across Levels 1 through 5 of the `354`-cause GBD non-fatal hierarchy. Table 2 (`tbl2`, 24 rows) compares `1990` and `2017` global age-standardised prevalence by sex across the `22` Level 2 causes.

## Audited Claims & Verbatim Quotes

Five deterministic checks audit sex-disaggregated YLD counts in Results prose (`cesec150`), Table 1 Level 1 conservation (`tbl1`), and Figure 6 region-cause counts (`cesec150`) against the Methods cause hierarchy (`cesec20`).

1. Shared-sex YLD subset (`cesec150`): `"Among the global sum of YLDs, 53·6% (53·3–53·9) or 457 million (344–587) YLDs were in females and 46·4% (46·1–46·7) or 396 million (297–510) YLDs were in males. In the subset of causes that occur in both males and females, there were 761 million (565–987) total YLDs, with 53·0% (52·8–53·2) or 444 million (334–571) YLDs in females and 47·0% (46·8–47·2) or 395 million (296–510) YLDs in males."`
2. Table 1 Level 1 YLDs and incidence (`tbl1`): `All causes` (`853 042·6`k YLDs, `38 480 253·2`k incidence) versus CMNN (`117 573·7`k, `27 145 980·3`k), NCD (`678 294·4`k, `10 813 562·6`k), and Injuries (`57 174·5`k, `520 710·3`k).
3. Figure 6 region-cause trend partition (`cesec150`): `"Among the 462 region–cause combinations (excluding any “Global” or “All causes” combinations), females had more favourable outcomes over time for 260 combinations (56·3%), and males had more favourable outcomes for 202 combinations (43·7%)."`

## Deterministic Forensic Verification

1. `chk-both-sex-ylds-conservation` (`supplement_conservation`): In the shared-sex cause subset, `444` million female YLDs plus `395` million male YLDs sum to `839` million, exceeding the stated `761` million total by `78` million (`10.2%`). Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
2. `chk-both-sex-ylds-pct-contingency` (`contingency`): Against the stated `761` million denominator, `444 / 761` equals `58.34%` (not `53.0%`) and `395 / 761` equals `51.91%` (not `47.0%`), summing to `110.25%`. Against the true sum `839` million, `444 / 839 = 52.92%` (`53.0%`) and `395 / 839 = 47.08%` (`47.0%`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-l1-ylds-2017` (`supplement_conservation`): Scaled to hundreds of YLDs, Table 1 Level 1 YLDs (`117 573.7 + 678 294.4 + 57 174.5`) sum to `853 042.6` thousand exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-l1-incidence-2017` (`supplement_conservation`): Scaled to hundreds of incident cases, Table 1 Level 1 incidence (`27 145 980.3 + 10 813 562.6 + 520 710.3`) sums to `38 480 253.2` thousand exactly. Verdict: `REPRODUCED_CLEAN`.
5. `chk-fig6-region-cause-split` (`contingency`): `260 + 202` equals `462` region-cause combinations (`260 / 462 = 56.28%`, `56.3%`; `202 / 462 = 43.72%`, `43.7%`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 resolves the `761` million versus `839` million discrepancy directly. Global YLDs equal `853.0` million (`457`M female + `396`M male = `853`M). Summing the strictly female-specific causes in Table 1 gives `805.6`k (maternal disorders) + `11 619.6`k (gynaecological diseases) + `288.1`k (cervical cancer) + `210.9`k (uterine cancer) + `176.1`k (ovarian cancer) = `13 100.3` thousand (`13.1` million), matching `457 - 444 = 13` million. Strictly male-specific causes give `843.2`k (prostate cancer) + `36.2`k (testicular cancer) = `879.4` thousand (`0.9` million), matching `396 - 395 = 1` million. Subtracting `14.0` million sex-specific YLDs from `853.0` million leaves `839.0` million, confirming `444 + 395 = 839` million is the exact shared-cause total and `761` million (`95% UI 565–987`, whose bounds `334 + 296 = 630` and `571 + 510 = 1081` also exceed) is erroneous.

## Falsification Checks & Alternative Explanations

We checked whether any footnote or Methods rule excludes `78` million YLDs from the shared-cause subset, and none exists. Moreover, the printed female and male shares (`53.0%` and `47.0%`) only arise from dividing `444` and `395` by `839` (`52.92%` and `47.08%`), proving that the `761` million figure in that sentence is inconsistent with the accompanying sex-specific counts and percentages in the same sentence.

Two additional uncounted observations in Table 2 were recorded: (a) Table 2's caption states `"age-standardised prevalence rates per 100 000"` whereas its column headers read `"Prevalence in thousands, 1990"` and `"Prevalence in thousands, 2017"` (for instance, `Other non-communicable diseases` prints `55 565` and `72 470`, which are rates per `100 000` rather than counts in thousands given Table 1's `4 916 184.8` thousand); and (b) Table 2's footnote states `"All changes are significant."` despite eight `1990-2017` percentage-change cells having 95% UIs spanning zero.

## Limitations & Scope of Verdict

This audit examines the JATS XML only and does not inspect external appendix files (`appendix 1` and `appendix 2`). Because the `761` million vs `839` million discrepancy is confined to one Results sentence while Table 1 totals (`853 042.6`k YLDs), Level 1 sums, and sex-specific YLD figures (`457`M, `396`M, `444`M, `395`M) are consistent, the paper's overall morbidity and prevalence trend conclusions stand.
