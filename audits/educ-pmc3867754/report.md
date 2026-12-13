# Audit Report: Context matters: volunteer bias, small sample size, and the value of comparison groups in the assessment of research-based undergraduate introductory biology lab courses

- Work ID: `educ-pmc3867754`
- Track: `education-policy`
- DOI: `10.1128/jmbe.v14i2.609`
- PMCID: `PMC3867754`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

This audit evaluates Sara E. Brownell, Matthew J. Kloser, Tadashi Fukami, and Richard J. Shavelson (2013), "Context matters: volunteer bias, small sample size, and the value of comparison groups in the assessment of research-based undergraduate introductory biology lab courses," published as a Perspectives article in *Journal of Microbiology & Biology Education* (Vol. 14, No. 2, pp. 176–182; ePub December 2, 2013; PMID `24358380`; PMCID `PMC3867754`; DOI `10.1128/jmbe.v14i2.609`).

Canonical source anchor pinned in `source_snapshot.json`:

- `pmc_pmc3867754` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3867754&retmode=xml` (SHA-256: `1baac9b40450744d8366ff8d5962e51b7388886ea55532a93eb931680697ecf9`).

The article presents a methodological case study compiling data from a three-year evaluation of an introductory biology laboratory course at Stanford University transitioning from a traditional "cookbook" curriculum to a research-based ecology curriculum on floral nectar microbes in *Mimulus aurantiacus*. No statistical tables (`table_count = 0`), supplementary datasets, or exact test statistics (`t`, `F`, `chi2`, `r`, `z`, or numeric `p`-values beyond `*p < 0.05` annotations in Figure 1) are published in the article. Quantitative content consists of cohort enrollment and survey sample sizes across three academic years, question counts across three Likert-scale survey constructs (2 questions on interest in future research, 6 questions on confidence in lab-based tasks, and 4 questions on attitudes towards authentic research), two bar figures (`jmbe-14-176f1.jpg` and `jmbe-14-176f2.jpg`), a 36-entry bibliography (including 17 DOI-bearing references), and a federal grant acknowledgment (`NSF TUES grant #0941984`).

## Audited Claims & Verbatim Quotes

Four primary forensic claims and structural records were anchored verbatim to `pmc_pmc3867754`:

1. **Manuscript integrity and study scope** (Abstract, `.//abstract`):
   > "validity. The specific context of a research study can have a dramatic impact on the conclusions. We present a case study of our own three-year investigation of the impact of a research-based introductory lab course, highlighting how volunteer students,"

2. **Funding and conflict-of-interest declarations** (Acknowledgments, `.//ack`):
   > "This work was supported by a NSF TUES grant (#0941984) awarded to Stanford University. We would like to thank the faculty, staff, and"
   > "accordance with Stanford University’s human subjects IRB as a curriculum improvement project. The authors declare that there are no conflicts of interest."

3. **Editorial and bibliographic metadata** (Front matter and references, `.//ref-list`):
   > "Microbiology & Biology Education : JMBE 1935-7877 1935-7885 American Society for Microbiology (ASM) PMC3867754 PMC3867754.1 3867754 3867754 24358380 10.1128/jmbe.v14i2.609 jmbe-14-176 1 Perspectives Context"
   > "10.1187/cbe.06-01-0139 17012220 PMC1618695 12. Derting TL Williams KS Momsen JL Henkel TP 2011 Education research: set a high bar Science 2 1220 1221 10.1126/science.333.6047.1220-c 21885755 13. Derting TL Ebert-May D 2010"

4. **Case study cohort sizes and Figure 1 vs. Figure 2 survey gains** (`.//body`):
   > "we first focused on pre- to post-course gains that students made in the research-based lab. Using the same set of Likert-scale surveys, we found that students in the research-based course showed significant gains in their attitudes"
   > "interest or confidence in ability compared with students in the traditional lab? FIGURE 1. Likert-scale survey data from a three-year study of a research-based biology lab course. Students were asked a series of questions about (A)"
   > "differences between the students in interest or confidence in their ability to do lab-based tasks. However, if we used the data from our second year of evaluation and reported data only from non-volunteers in the research-based lab, we would conclude that"

## Deterministic Forensic Verification

All four deterministic checks registered in `proof.json` reproduced cleanly against the canonical JATS XML record `pmc_pmc3867754`:

| Check ID | Kernel Check Type | Target & Parameters | Deterministic Output | Verdict |
| --- | --- | --- | --- | --- |
| `chk-llm-prompt-residue` | `llm_and_reference_forensics` (`llm_prompt_residue`) | Full JATS XML text (`paper_studies_llms_or_prompts = false`) | `total_pattern_hits = 0`, `unquoted_residue_hits = []`, `llm_study_guard_triggered = false` | `REPRODUCED_CLEAN` |
| `chk-funding-coi` | `funding_coi` (`intra_xml_industry_funder_omission`) | Claimed no-COI quote vs. JATS `<funding-group>` and full text | `no_coi_quote_anchored = true`, `fundref_matched = false` (no industry FundRef IDs) | `REPRODUCED_CLEAN` |
| `chk-review-timeline` | `editorial_and_cartel_forensics` (`review_timeline_impossibility`) | `published_date = 2013-12-02`, `article_kind = perspectives` | `anomalies = []`, zero inverted or 0–2 day empirical acceptance stamps | `REPRODUCED_CLEAN` |
| `chk-editorial-citation-concentration` | `editorial_and_cartel_forensics` (`editor_or_reviewer_citation_stuffing`) | All 36 bibliography records vs. author surnames (`Brownell`, `Kloser`, `Fukami`, `Shavelson`) | `total_references = 36`, `matched_references = 0` (no disclosed handling editor) | `REPRODUCED_CLEAN` |

Beyond the four kernel checks in `proof.json`, three supplemental deterministic verifications were performed on the paper's external anchors and figure geometry:

- **Federal grant verification**: Querying the U.S. National Science Foundation Award API for `#0941984` returned Stanford University as awardee, Robert Simoni (thanked by name in Acknowledgments) as PI, Tim Stearns as Co-PI, start/expiration dates `01/15/2010` to `12/31/2011`, program `CCLI-Type 1 (Exploratory), Transforming Undergrad Bio Ed` (the precursor program renamed TUES), and project title *"Training Students for the Biology of the 21st Century: Exploring Science In An Inquiry-Based, Research-Focused Introductory Biology Laboratory Series."*
- **Bibliographic DOI resolution**: All 17 explicit DOIs in the 36-entry reference list resolved cleanly in OpenAlex with `is_retracted = false` and matching author surnames and article titles.
- **Raster figure calibration**: Measuring bar pixel heights in `jmbe-14-176f1.jpg` and `jmbe-14-176f2.jpg` against each panel's y-axis tick spacing showed consistent mean-gain values across every condition re-plotted from Figure 1 into Figure 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because `PMC3867754` omits tabular means, standard deviations, and numeric test statistics, the primary quantitative cross-check available inside the paper is cross-panel geometric consistency between Figure 1 (all three cohorts across three constructs) and Figure 2 (four pedagogical framing subsets drawn from Years 1 and 2). Calibrating pixel heights against axis ticks yields `115.6 px/unit` in Figure 1A, `171.7 px/unit` in Figure 1B, `89.4 px/unit` in Figure 2A, `87.5 px/unit` in Figure 2B, `141.7 px/unit` in Figure 2C, and `80.0 px/unit` in Figure 2D. Under this calibration:

- **Volunteer Research-Based (`n = 20`)**: Confidence gain is `+0.70` in Figure 1B (`120 px`), `+0.69` in Figure 2A (`62 px`), and `+0.70` in Figure 2B (`61 px`). Interest gain is `+0.60` in Figure 1A (`69 px`), `+0.59` in Figure 2A (`53 px`), and `+0.61` in Figure 2B (`53 px`).
- **Volunteer Cookbook (`n = 20`)**: Confidence gain is `+0.24` in Figure 1B (`41 px`) and `+0.23` in Figure 2B (`~20 px`). Interest gain is approximately `0.00` in both panels.
- **Randomized Research-Based (`n = 33`)**: Confidence gain is `+0.55` in Figure 1B (`95 px`), `+0.55` in Figure 2C (`78 px`), and `+0.55` in Figure 2D (`44 px`). Interest gain is `-0.03` in Figure 1A, `-0.05` in Figure 2C (`-7 px`), and `-0.05` in Figure 2D (`-4 px`).
- **Randomized Cookbook (`n = 33`)**: Confidence gain is `+0.59` in Figure 1B (`102 px`) and `+0.59` in Figure 2D (`47 px`). Interest gain is `+0.08` in Figure 1A (`9 px`) and `+0.08` in Figure 2D (`6 px`).

All shared bars agree within `<= 0.02` scale units (roughly `1–2 px` JPEG rasterization tolerance).

## Falsification Checks & Alternative Explanations

Several apparent discrepancies in the text were evaluated against benign methodological explanations before classifying any item:

1. **Enrollment counts vs. analyzed sample sizes**: The main text reports scaling up to `34` students in the Year 2 research-based lab and `132` students in Year 3, whereas Figure 1 reports `n = 33` for Year 2 and `n = 128` for Year 3. Because Figure 1 plots matched pre-to-post survey gain scores (`post - pre`), `n <= N` (33/34 = 97.1% in Year 2 and 128/132 = 97.0% in Year 3) is fully consistent with 1 and 4 students missing either the pre- or post-course survey rather than a sample-conservation error.
2. **Reference 12 volume number**: Reference 12 prints `Science 2:1220–1221` for Derting et al. (2011) alongside explicit DOI `10.1126/science.333.6047.1220-c`. OpenAlex confirms the DOI resolves to Derting, Williams, Momsen, and Henkel (2011), *"Education Research: Set a High Bar,"* in *Science* Vol. 333, No. 6047 (September 2, 2011); the printed `2` reflects a minor bibliographic copy-editing error (consistent with the September 2 issue day) rather than a mismatched citation.
3. **Year 3 asterisk omission in Figure 1C**: Figure 1C marks `*p < 0.05` on Volunteer Research-Based (`+0.33`) and Randomized Research-Based (`+0.35`), whereas Scaled-Up Research-Based (`+0.36`, `n = 128`) has no asterisk. The text notes that Year 3 lacked a concurrent traditional comparison arm and was compared informally against Year 2 traditional students, so omitting an asterisk reflects an untested or unannotated comparison rather than a contradicted test statistic.
4. **Internal prose tension on Year 2 interest gains**: Paragraph 3 of the Case Study states that Year 2 students in the research-based course *"showed significant gains in their attitudes towards authentic research, confidence in their ability to do lab-related tasks, and interest in future research (20)."* By contrast, Figure 1A (`Randomized (n=33)` Research-based bar `= -0.03`, no asterisk), Figure 2C (`Conclusion: Students show gains in confidence but NO gains in interest in research-based course`), and Paragraph 7 (*"students only show gains in their confidence in their ability to do lab-related tasks, but not in their interest to pursue future research (Fig. 2(C))"*) report no gain in interest for Year 2 non-volunteers. Because Kloser et al. (2013, ref. 20, *Journal of College Science Teaching* 42:72–81) is not deposited as open-access full text in PubMed Central or OpenAlex, we cannot verify whether ref. 20 reported a different single-item interest metric or whether Paragraph 3 contains an editorial carry-over from the Year 1 summary.

## Limitations & Scope of Verdict

This audit establishes `REPRODUCED_CLEAN` strictly within the scope of the canonical JATS XML record `pmc_pmc3867754`, raster figures `jmbe-14-176f1.jpg` and `jmbe-14-176f2.jpg`, OpenAlex bibliographic metadata for the 17 DOI-bearing references, and the NSF Award API record for `#0941984`. Because `PMC3867754` is a Perspectives synthesis containing no tabular summary statistics (`mean`, `SD`, `SE`), no contingency tables, and no numeric test statistics (`t`, `F`, `chi2`, `df`, or exact `p`-values), distribution-level consistency checks (`grim`, `grimmer`, `sprite_milp`, `nhst`, `contingency`) were inapplicable to this paper. Underlying individual-level Likert survey data and the paywalled full text of Kloser et al. (2013) were not available in the canonical open-access snapshot, bounding this clean verdict to the verifiable textual, bibliographic, funding, editorial, and cross-panel geometric records present in `PMC3867754`.
