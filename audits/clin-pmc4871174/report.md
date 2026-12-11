# Audit Report: Intrathecal Injections in Children With Spinal Muscular Atrophy: Nusinersen Clinical Trial Experience.

- Work ID: `clin-pmc4871174`
- Track: `clinical-trials`
- DOI: `10.1177/0883073815627882`
- PMCID: `PMC4871174`
- Journal: Journal of child neurology

## Target Work & Canonical Source Anchors


- `pmc_pmc4871174` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4871174&retmode=xml` (SHA-256: `222b7b05a6c237e9c210ed8f291a4a6e70f4e887d8a1c50a0ed6169b59c36114`)
- `ctgov_nct01494701` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01494701` (SHA-256: `ec2ba5d1d3b68d0d72fe06ce2e5713ded468f60538dc36f7bab0bfd7eb103e14`)
- `ctgov_nct01780246` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01780246` (SHA-256: `4f15d2e52807b342e51f47bbcaf1dcd7116c37cc065b3df429293b96d0650be8`)

The target is a 2016 case series in the Journal of Child Neurology that summarizes lumbar puncture experience in children with spinal muscular atrophy enrolled in the nusinersen phase 1 study and its extension. The printed counts are 28 patients (Table 1), 73 procedures (Table 3 and Table 4 totals), and four sites whose procedure counts sum to 73 (Table 2 footnote a: 28, 25, 10, and 10). These totals were rechecked by summation and agree with each other. The two registry records listed above were cached but no registry field was used as a numeric input to any check in this bundle.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in the abstract, the adverse-event tables, and the subgroup table, together with the text statements that restate them. The abstract states that "No complications occurred in 50 (68%) lumbar punctures; in 23 (32%) procedures, adverse events were attributed to lumbar puncture." Table 4 prints the all-procedure total as "23 (32)" with 38 events. Table 5 prints the subgroup rows against a column headed "Total No. of Procedures (N = 73)". The text states that "67% (n = 6) of the headaches occurred 12 to 72 hours post lumbar puncture," which is a count of 6 of the 9 printed headache events.

Printed values are those that appear in the source tables or text. Derived values are those I computed from printed values, for example the percentages 50/73 and 23/73 and the Fisher exact p-values. No value in this report was read off the figure image; the time-of-onset figure was not used.

## Deterministic Forensic Verification

Five contingency checks were run with the kernel. Each check compares the printed counts in one table against the printed row totals and the printed percentages. Table 4 by visit: rows of 28, 27, and 18 patients with 9, 8, and 6 with at least one adverse event give 32, 30, and 33 percent, matching the printed values. Table 5 by needle gauge: 8 of 38 procedures in the 21/22 group and 1 of 35 in the 24/25/27 group give 21 and 3 percent. Table 5 by age: 3 of 47 and 6 of 26 give 6 and 23 percent. Table 5 by SMA type: 4 of 39 and 5 of 34 give 10 and 15 percent. Table 3 by visit: fluoroscopy in 14 of 28, 12 of 27, and 6 of 18 gives 50, 44, and 33 percent. All five checks returned consistent margins and percentages.

Additional arithmetic consistency was checked by hand and by script. The Table 3 needle-gauge and needle-site columns sum to 28, 27, and 18 per visit and to 73 overall. The Table 4 event column sums to 38 (20, 10, and 8 by visit). The Table 4 total-procedure column sums to 36 adverse-event incidences, and the Table 5 rows sum to the same 36 in both the gauge split (29 plus 7) and the age split (17 plus 19). The text statement that 67 percent of headaches fell within the 12 to 72 hour window matches 6 of 9 (66.7 percent, derived). The statement that 50 percent of post-lumbar puncture syndrome events occurred between 12 and 48 hours matches 4 of 8 (derived).

Derived unadjusted comparisons, which the paper does not report, were computed to test the direction of the subgroup text. Headache by needle gauge gives a two-sided Fisher exact p of 0.0292 (8 of 38 against 1 of 35). Headache by age gives p of 0.0606, headache by SMA type gives p of 0.7250, and post-lumbar puncture syndrome by age gives p of 0.0893. None of the nine comparisons I computed meets a Bonferroni threshold of 0.0056 (0.05 divided by 9). These values are derived, not printed, and the paper does not state a test.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram summarizes the path from the printed source tables through the five contingency checks to the verdict. The rounding analysis was run for every printed percentage used. Given each printed denominator, exactly one integer count rounds to each printed value: 8 of 38 for 21 percent, 1 of 35 for 3 percent, 3 of 47 for 6 percent, 6 of 26 for 23 percent, 4 of 39 for 10 percent, 5 of 34 for 15 percent, and 23 of 73 for 32 percent. So rounding does not leave room for an alternative count in any of these cells.

The headache subgroup p-value is sensitive to a single cell. Changing the 24/25/27 headache count from 1 to 0 lowers the two-sided Fisher p from 0.0292 to 0.0054. Changing it to 2 raises p to 0.0880. The printed value of 3 percent admits only the count of 1, so neither change is consistent with the printed table. Changing the 21/22 headache count from 8 to 7 gives p of 0.0573, but 7 of 38 would print as 18 percent, not 21 percent, so this change is also excluded by the printed value.

Because each printed percentage fixes its count, the printed table admits no alternative cell values. The single-cell changes above are therefore hypothetical. They show that the unadjusted headache contrast by needle gauge is sensitive to one small cell, and that its nominal significance is not robust to a change of one event in the 24/25/27 group.

## Falsification Checks & Alternative Explanations

The falsification step looked for benign explanations of each mismatch found while reading the tables. The first candidate is a labeling issue. The Table 5 subgroup headers read "Patients With SMA type 2 (n = 39)" and "Patient Age: 2-7 y (n = 47)", but the subgroup n values sum to 73 procedures and the last column header reads "Total No. of Procedures (N = 73)". Only 28 patients were enrolled. The subgroup rows are therefore procedure-level counts, and the word "patients" in the subgroup headers is a labeling mismatch. This does not change any printed count.

The second candidate concerns denominators in Table 4. The per-visit columns are headed "Patients, n (%)" with denominators of 28, 27, and 18 patients. The "Total, n (%)" column uses 73 procedures, as footnote a states. The printed percentages match these stated denominators, so the mixed units are a presentation issue rather than an arithmetic one.

The third candidate concerns the subgroup claim in the abstract that adverse events were more frequent in older children, in SMA type 3, and with 21 or 22 gauge needles. Table 5 has no row for "at least one adverse event" by subgroup, so the overall subgroup incidence cannot be recomputed. The claim can be checked only per event type, and the per-type counts point in the stated direction for headache, back pain, and post-lumbar puncture syndrome. The paper reports no test, so the direction is descriptive.

The fourth candidate is the statement that the adverse-event frequency was similar to prior reports. The printed all-procedure rates of 11 percent for back pain (8 of 73) and 12 percent for headache (9 of 73) lie inside the ranges the paper cites. The comparison relies on cited literature that was not audited here.

## Limitations & Scope of Verdict

This verdict covers the printed tables, the abstract, and the printed text of the cached full-text XML. It does not cover the time-of-onset figure, the registry records as numeric inputs, or any individual-level data, none of which were available to the audit. No value was read off a figure image. The subgroup p-values reported in this bundle are derived for transparency and are not statements made by the authors. The checks confirm arithmetic consistency of the printed numbers; they do not assess trial conduct, the appropriateness of the sedation or anesthesia protocols, or the clinical significance of any adverse event. Because the subgroup comparisons are unadjusted and the paper reports no tests, the verdict does not extend to any inferential claim about needle gauge, age, or SMA type.
