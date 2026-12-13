# Audit Report: CREATE cornerstone: introduction to scientific thinking, a new course for STEM-interested freshmen, demystifies scientific thinking through analysis of scientific literature

- Work ID: `educ-pmc3587857`
- Track: `education-policy`
- DOI: `10.1187/cbe.12-11-0201`
- PMCID: `PMC3587857`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3587857` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3587857&retmode=xml` (SHA-256: `b22dcf88fe6837d79523d28e1f15dcd57f0858304a356cf4e867fea58e5e68b8`)

Gottesman and Hoskins (2013) evaluate Biology 10050 (Introduction to Scientific Thinking), a one-semester freshman course taught at City College of New York using the CREATE primary-literature pedagogy across Fall 2011 and Spring 2012. Precourse and postcourse outcomes were measured with three instruments: the Critical Thinking Assessment Test (CAT) in the Fall freshman cohort (`n = 15` paired tests), the Experimental Design Ability Test (EDAT) across pooled Fall and Spring freshman sections (`n = 28`, 0-10 rubric), and the Survey of Student Attitudes, Abilities, and Beliefs (SAAB; 1-5 Likert-style items grouped into 13 categories across `# Ss = 1` to `6` statements) administered to freshman CREATE (`n = 28`), upper-level CREATE Biology 35500 (`n = 19`), and mid-level non-CREATE Organismic Biology (`n = 23`) cohorts. JATS metadata records manuscript receipt on 2012-11-21, acceptance on 2012-12-15 (24-day turnaround), and publication in Spring 2013 (`2013-01-01`).

## Audited Claims & Verbatim Quotes

Table 2 reports paired EDAT outcomes for pooled freshman sections (`n = 28`) on a 0-10 integer rubric:

> "results: mean and SD a EDAT test Precourse Postcourse n Significance Effect size Mean (SD) 4.3 (2.1) 5.9 (1.4) 28 p < 0.01 0.91 a Pool of two classes of Biology 10050: n = 28 total."

Table 3 reports SAAB outcomes across 13 categories in three cohorts, including freshman CREATE (`n = 28`), upper-level CREATE (`n = 19`), and mid-level non-CREATE (`n = 23`), with Footnote a defining the 1-5 scale and Footnote c defining the effect size formula (`Mean difference/average SD`):

> "CREATE class Category Precourse mean (SD) Postcourse mean (SD) Significance b Effect c # Ss d Decoding literature 17.3 (3.2) 21.9 (3.0) <0.001 1.48 6"

> "8.4 (1.5) ns 0.65 2 Science is creative 4.1 (0.7) 4.6 (0.9) ns 0.63 1 Scientists as people 2.5 (1.0) 3.9 (0.8) 0.007 0.44 1 Scientists' motives 3.8 (1.0) 4.3 (0.6) 0.014 0.63 1"

> "7.6 (1.5) ns 0.20 2 Science is creative 3.8 (1.2) 4.2 (0.7) ns 0.42 1 Scientists as people 3.1 (0.9) 3.3 (1.1) ns 0.03 1"

> "p values for statistical significance (Wilcoxon signed-rank test). ns = not significant. c Mean difference/average SD. d # Ss = number of statements in category."

In the Results narrative, the authors compare the upper-level and freshman effect sizes for "Scientists as people":

> "The effect size of 'sense of scientists as people' was large. Upper-level CREATE students also shifted significantly in this category, but with a smaller effect size, possibly reflecting the fact that many upper-level students were working in labs and had a better sense precourse of what research scientists were like."

## Deterministic Forensic Verification

All eight deterministic kernel checks anchored in `proof.json` evaluate to `REPRODUCED_CLEAN`. Across all 80 summary `(mean, SD)` cells in Table 2 (2 cells) and Table 3 (78 cells across 3 cohorts x 13 categories x 2 timepoints), exhaustive execution of `grim`, `grimmer`, and `sprite_milp` shows 100% arithmetic and bounded-distribution feasibility for integer-sum scores on the stated scales (`[0, 10]` for EDAT; `[k, 5k]` for SAAB categories with `k = # Ss` statements). Table 1 CAT scores (`9.6 (2.5)` to `13.0 (4.4)`, `n = 15`) also satisfy `15 * 9.6 = 144` and `15 * 13.0 = 195`.

Editorial and manuscript integrity kernel checks likewise pass without anomalies. The 24-day JATS peer-review span (`2012-11-21` to `2012-12-15`) is chronologically ordered and above the two-day rapid-turnaround threshold (`editorial_and_cartel_forensics`), the handling editor (`Jose Vazquez`) is not cited among the 59 bibliography entries, full-text screening yields zero unquoted conversational LLM prompt-residue hits (`llm_and_reference_forensics`), and all 22 DOI-tagged references resolve in OpenAlex to matching titles and authors with zero retractions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Although every mean and standard deviation passes GRIM, GRIMMER, and SPRITE-MILP feasibility, manual arithmetic verification of Table 3's effect-size column (`Mean difference / average SD`) outside the 41-check kernel reveals an exact match (within `+-0.03` rounding) in 36 of 39 rows, alongside three rows that fall outside one-decimal rounding bounds:

1. Upper-level CREATE (`n = 19`), "Scientists as people": `(3.9 - 2.5) / ((1.0 + 0.8) / 2) = 1.4 / 0.9 = 1.56` (minimum-to-maximum one-decimal rounding range `[1.37, 1.76]`), whereas Table 3 reports `0.44`. Notably, `(2.9 - 2.5) / 0.9 = 0.444`, suggesting a counterfactual discrepancy consistent with either a postcourse mean typo (`3.9` vs `2.9`) or an effect-size transcription from another cell. This discrepancy affects the Results prose claim that upper-level students had a smaller effect size than freshmen (`0.84`).
2. Upper-level CREATE (`n = 19`), "Certainty of knowledge": `(26.1 - 23.0) / ((2.7 + 2.9) / 2) = 3.1 / 2.8 = 1.11` (rounding bounds `[1.05, 1.16]`), whereas Table 3 reports `0.82`.
3. Mid-level non-CREATE (`n = 23`), "Scientists as people": `(3.3 - 3.1) / ((0.9 + 1.1) / 2) = 0.2 / 1.0 = 0.20` (rounding bounds `[0.10, 0.32]`), whereas Table 3 reports `0.03`.

## Falsification Checks & Alternative Explanations

We tested benign explanations before interpreting any variance or sample-count shift. First, Methods states `18 + 13 = 31` participating freshmen and `21` upper-level students, whereas Table 3 reports `n = 28` and `n = 19`. Because Table 3 analyzes paired pre/post Wilcoxon signed-rank comparisons using anonymous student codes, losing three freshmen and two upper-level students to unpaired attendance is standard attrition rather than an arithmetic contradiction. Second, the supplemental PDF (`supp_12.1.59_CombinedSupMats1.pdf`) lists three statements under "Thinking Like A Scientist" while Table 3 lists `# Ss = 4`; however, the reported postcourse means (`15.5` for freshmen and `16.5` for upper-level students) exceed the 3-item ceiling (`15.0`), confirming four items were administered as stated in Table 3 (matching Hoskins et al., 2011) and one statement was omitted from the supplement list. Third, alternative effect-size denominators (pooled RMS SD, Glass's pre/post SD, or Hedges' g) were tested on "Scientists as people" (`n = 19`) and yield `1.40` to `1.75`, none reconciling `0.44`. Fourth, in Results prose, `13/15` is printed as `86%` rather than `87%`, consistent with truncation of `86.67%`.

## Limitations & Scope of Verdict

This audit relies solely on the canonical PMC JATS XML, the public supplemental PDF, and OpenAlex bibliographic metadata; student-level raw CAT, EDAT, and SAAB response spreadsheets were not deposited. Because the paper reports `p`-value thresholds (`p < 0.05`, `p < 0.01`) and Wilcoxon `p`-values without raw `t` or `W` test statistics, direct NHST test-statistic recomputation (`nhst`) and `p`-curve (`evidential_fragility`) checks could not be applied. Under the repository's deterministic 41-check forensic kernel, all applicable automated checks (`grim`, `grimmer`, `sprite_milp`, `editorial_and_cartel_forensics`, `llm_and_reference_forensics`) pass cleanly, fixing the machine-verified verdict as `REPRODUCED_CLEAN`, while the three Table 3 effect-size arithmetic discrepancies remain documented here as secondary manual audit observations.
