# Audit Report: Distributed coding of choice, action and engagement across the mouse brain.

- Work ID: `ml-pmc6913580`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-019-1787-x`
- PMCID: `PMC6913580`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc6913580` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6913580&retmode=xml` (SHA-256: `f2d58ea285aa926a899da3759f80ae251417a4c02a5c610299f308631ba924f6`)

The target is an experimental neuroscience paper in which Neuropixels probes recorded neurons across the mouse brain during a visual discrimination task. The Results text states that 29,134 neurons were recorded across all sessions, that 22,458 of them were localizable to one of the brain regions, and that the recordings came from 39 sessions in 10 mice. The Methods state that these sample sizes "were not determined with a power analysis." The only printed table in the cached source is Extended Data Table 1, which lists 42 brain regions with recording counts, mouse counts, responsive-neuron counts, total-neuron counts and percentages responsive. The precheck found no clinical trial registry identifiers in the cached source. Only printed tables and printed text were used. No value was read from a figure image, and the 14 figures were not used as a source of numbers.

## Audited Claims & Verbatim Quotes

Two printed items were audited. The first is the region table, in which each row prints responsive neurons, total neurons and a percentage responsive, for example "Primary somatosensory area 5 4 296 461 64.2". The second is the Results statement "Across all sessions we recorded from 29,134 neurons (n=747 ± 38 neurons per session, mean ± s.e.)". The statement labels the ± value as the standard error of the mean, not a standard deviation, and the audit treats it that way. Both quotes were extracted with the repository quote tool and anchored to the JATS source. The Methods sentence "The sample sizes (n = 10 mice; n = 39 recording sessions; n = 29,134 neurons) were not determined with a power analysis" is used as the methods anchor for both checks.

## Deterministic Forensic Verification

Check `chk_region_responsive_pct_all_rows` (contingency) took the responsive and non-responsive counts for all 42 regions, with total neurons as the denominator, and compared each recomputed percentage with the printed value at one decimal place. All 42 rows reproduced. The largest absolute gap between an exact percentage and its printed value is 0.048 (derived), for the LGd row, which is inside the 0.05 half-unit at one decimal place.

Check `chk_session_mean_neurons_grim` (grim) tested whether a mean of 747 neurons per session over n = 39 sessions is arithmetically possible at zero decimals. It is, and the printed total of 29,134 neurons divided by 39 gives 747.03 (derived), which rounds to 747.

Both checks returned a reproduced verdict. The verified clean verdict therefore rests on two checks: the all-row percentage recomputation and the session-mean feasibility check. The second is a weak arithmetic test on a single printed mean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed region counts to the percentage recomputation, and from the printed totals to the totals and session-mean comparison. Printed values are the counts, percentages and means as they appear in the paper. Derived values were computed in this audit from those printed values. No value was read from a figure image.

For the region table, the printed counts are exact integers, so the only rounding in play is the one-decimal percentage. The region totals sum to 22,458 neurons (derived), and this equals the printed count of localizable neurons in the Results text. The responsive counts sum to 13,467 (derived). Because the region rows can overlap across recordings, the 22,458 match is taken as evidence that the rows partition the localizable neurons, which the text describes as "localizable to one of" the regions, and not as a separate verification of overlap.

For the session mean, the printed 38 is a standard error of the mean. With n = 39, the implied standard deviation is 38 times the square root of 39, which is 237.3 (derived). That derived value was not used as a printed SD in any check. The session mean check uses only the mean of 747 and n = 39. The printed total divided by 39 is 747.03 (derived), and the rounding interval for a mean of 747 at zero decimals is 746.5 to 747.5 (derived), so the printed total sits inside it.

The two numbers are sensitive to rounding in different ways. A change of 0.5 in the printed mean would move the implied total by 19.5 neurons (derived, 0.5 times 39). The printed total is an exact integer, so the rounding sensitivity applies only to the mean. No further sensitivity analysis was run.

## Falsification Checks & Alternative Explanations

The alternative explanation for the printed percentages is that the counts were rounded before the percentage was computed, or that a different denominator was used. Every printed percentage reproduces from the printed total neuron count, so the denominator is consistent with the printed counts for all 42 rows.

The main alternative explanation for the session mean is that the 29,134 total and the mean of 747 come from different subsets of sessions. Both are stated over the same 39 sessions in the same Results paragraph, so the two values cannot be separated with the printed information, and this audit does not test that alternative.

Several statistical results in the paper are reported as P thresholds or test outcomes without printed statistics that could be recomputed. Examples include the multi-way ANOVA for reaction times, the two-way ANOVA on brain region and time, the paired t-test for the jPECC lag, and the Wilcoxon tests used to detect changes in activity during task epochs. These values cannot be recomputed from the printed text, so they were not counted as checks.

The printed "± 38" is labelled as the standard error of the mean in the Results text, and treating it as a standard deviation would change the implied SD by a factor of about 6.2 (derived, the square root of 39). No check uses it as an SD.

## Limitations & Scope of Verdict

The verdict covers the printed percentages and counts in Extended Data Table 1, and the printed session-mean feasibility for 747 neurons per session. It does not cover the responsive-neuron classification, which depends on the Wilcoxon-based criteria in Methods and on the spike-sorting pipeline; it does not cover the decoding analyses, the canonical correlation analyses, or the statistical tests reported only as P thresholds; and it does not cover the raw recordings or the supplementary data, which were not part of the cached source. The contingency check treats each region as independent and does not test the nested structure of neurons within sessions, and the GRIM check tests arithmetic feasibility only. The clean verdict reflects agreement between printed numbers and deterministic recomputation from those numbers.
