# Audit report: PMC2995748 (educ-pmc2995748)

Fletcher LA, Carter VC. The Important Role of Community Colleges in Undergraduate Biology Education. CBE Life Sciences Education (2010) 9(4):382-383 (Winter 2010, PMC release 2010-12-01). DOI: 10.1187/cbe.10-09-0112. PMCID: PMC2995748. OpenAlex: https://openalex.org/W1989924920.

This audit verifies that all deterministically checkable figures, citations, federal grant records, and archival PDF artifacts in this National Science Foundation feature article and its four-page supplement reproduce cleanly (`REPRODUCED_CLEAN`). Across five National Science Foundation Division of Undergraduate Education programs in `supp_9_4_382__1.pdf`, every direct and partner community college award count fits inside program active-award totals (`2,278` active awards, `373` direct community college awards, and `120` explicit partner awards). All eight cited grant identifiers resolve to matching projects totaling `$9,198,474` in obligated funds on `api.nsf.gov`.

## Target work & canonical source anchors

All factual statements and checks anchor to fourteen canonical records pinned by SHA-256 in `source_snapshot.json`:

1. Canonical JATS XML for `PMC2995748` (`pmc_pmc2995748`, SHA-256 `1a732f337e12bc7c879218633220184b920b8d4088c5a7f5906d84337dac3d91`).
2. Canonical OpenAlex snapshots for the target paper `W1989924920` (`oa_target_10_1187_cbe_10_09_0112`, SHA-256 `af0c4eb39310d103ffc3f34c9cafc61cf056ffe3f8eb87e86df26f17d693a641`) and cited reference Boggs (2010) `W2078111433` (`oa_ref_boggs2010`, SHA-256 `ad949183b7df3f7dbb1271318178b755f8ac11af05341b5e10928eac07baea6f`).
3. Archival S3 article PDF `PMC2995748.1.pdf` (two pages, SHA-256 `a27047c48e7bcb8e7a33b43a0203660d1c927af4a0d940983a4514a0bce3d79d`) and supplemental S3 PDF `supp_9_4_382__1.pdf` (four pages, SHA-256 `6db30a4745fd560bd7fd392846ef9fcbc333657d0282bf3676670894c9fd1953`).
4. Same-author comparator JATS XML `PMC2879380` (`pmc_pmc2879380`, SHA-256 `a2cf7846809c5ef07f49b59c18e175cde75c19a6d56e4a8f86cad372b04ba828`).
5. Eight official National Science Foundation Award Search API JSON records (`nsf_0903317`, `nsf_1003649`, `nsf_1003292`, `nsf_1003807`, `nsf_0942489`, `nsf_1021443`, `nsf_0816515`, and `nsf_0717676`).

Starter metadata omitted Carter's corresponding-author status (`corresp="yes"`), Carter's National Science Foundation affiliation (`aff2`), Fletcher's ORCID (`0000-0003-3892-0462` in OpenAlex `W1989924920`), and OpenAlex ID `W1989924920`. Manual verification of every `<contrib>` tag confirmed two authors (`Linnea A. Fletcher` and `V. Celeste Carter`) and zero handling editors (`editors=0`). Cross-audit checks found zero confirmed-defect links; all six same-journal controls (including `educ-pmc2995761` in the same issue) hold `REPRODUCED_CLEAN`, and same-author cluster link `educ-pmc2879380` (Woodin, Carter, and Fletcher, 2010) shares zero eight-word sequences with `PMC2995748`.

## Audited claims & verbatim quotes

In the Introduction, the article states: "As reported by President and CEO of the American Association of Community Colleges (AACC), George Boggs, 'From relatively modest beginnings at the turn of the 20th century, community colleges now enroll 43% of all U.S. undergraduates' (Boggs, 2010)." In the Faculty section, it states: "As of 2010, 22% of natural sciences and engineering faculty held Ph.D.s and 62% held Master's degrees (AACC, 2010)."

On Page 1 of `supp_9_4_382__1.pdf`, five program descriptions state active-award counts for ATE (`276` active awards, `188` to community colleges), Noyce (`260` active awards, `4` to community colleges, `19` partnering), S-STEM (`534` active awards, `111` to community colleges), STEP (`152` active awards, `30` to community colleges, `31` partnering), and TUES (`1056` active awards, `40` to community colleges, `70` partnering). Page 3 states under Direct Funding to Community Colleges: "There are currently 219 active awards to community colleges valued at more than $151 million (active award data based on information provided by NSF FastLane system on May 3, 2010)."

![Canonical verification summary for PMC2995748](diagrams/mechanism.svg)

## Deterministic forensic verification

Twelve kernel checks pass cleanly in `proof.json`. Sandbox script `repro.py` (`chk_repro_nsf_due_summary`) executes under `python -I` and verifies all five DUE program award bounds (`2,278` total active awards, `373` direct community college awards, `120` explicit partner awards), AACC faculty credential totals (`22% + 62% = 84% <= 100%`), and the exact obligated total (`$9,198,474`) across the eight cited NSF grants.

Four federal grant checks (`0903317` Bio-Link `$5,086,040`, `1003292` Salt Lake Community College `$909,443`, `1003649` Delaware Technical and Community College `$878,682`, and `0717676` Project Kaleidoscope `$845,998`) pass `grant_and_ethics_forensics` against live `api.nsf.gov` JSON snapshots, while the remaining four cited grant IDs (`0942489` `$234,490`, `1021443` `$599,875`, `0816515` `$493,995`, `1003807` `$149,951`) also resolve byte-repeatably in `source_snapshot.json`. Note that NSF lists V. Celeste Carter (`Virginia Carter`) as Program Officer on `1003292` and `1003649` and lists first author Linnea A. Fletcher (`linneaf@austincc.edu`) as Co-PI on `0903317`.

Citation checks confirm Boggs (2010) (`10.1126/science.1194214`) resolves with Jaccard title overlap `1.0` and `is_retracted = false` in OpenAlex (`W2078111433`). PDF provenance and vector inspections pass across both `PMC2995748.1.pdf` (`XPP`, `2010-11-10`, two visible pages) and `supp_9_4_382__1.pdf` (`Acrobat Distiller 9.4.0`, `2010-11-22`, four visible pages) with zero anachronistic fonts, zero duplicated XObjects, and zero white masking boxes. JATS XML feature chronology (`2010-12-01`) and full-text LLM residue screening also pass cleanly.

## Counterfactual mechanism & sensitivity analysis

Because `educ-pmc2995748` is a control (`REPRODUCED_CLEAN`) bundle with zero confirmed discrepancies, counterfactual analysis tested whether removing ambiguity across snapshot dates, secondary citations, or author roles uncovered any hidden inconsistency. Comparing the eight cited NSF grant timelines against the Winter 2010 publication window shows seven awards ran past `2010-12-01` (total `$8,352,476` obligated), while `0717676` ended `2010-03-31` and is cited strictly in past tense as an example partnership (`$845,998`). Comparing `1,165` words in `PMC2995748` against `1,519` words in earlier co-authored feature `PMC2879380` yields zero shared eight-word phrases, confirming no text recycling.

## Falsification checks & alternative explanations

Three apparent surface irregularities were examined and excluded from defect classification. First, Page 1 of `supp_9_4_382__1.pdf` lists `188` ATE awards to community colleges without a date stamp (`Carter CBE supplemental material--8_26_10 SE` filename), while Page 3 lists `219` active awards valued above `$151 million` under an explicit May 3, 2010 FastLane cutoff and introduces awards made directly or solely to community colleges; differing dates and program scopes preclude equating the two numbers. Second, `1003292` attributes the Salt Lake Community College project to program director Ngan-Winward in text while `api.nsf.gov` lists PI Mary L. Nelson; institutional records confirm Vivian Ngan-Winward directed that grant's `STUDENTfacturED` program at Salt Lake Community College. Third, Page 4 of `supp_9_4_382__1.pdf` retains two editorial review notes (`Comment [SE1]` and `Comment [SE2]`) from file preparation, not data distortion, and `PMC2995748` carries no competing-interests declaration because it appeared under the `From The National Science Foundation` feature masthead.

## Limitations & scope of verdict

`PMC2995748` contains zero original experimental datasets (`tables=0`, `figures=0`), so microdata re-execution and statistical table checks are inapplicable beyond the summary partition in `repro.py`. Historical NSF FastLane point-in-time query counts for `276` / `188` vs `219` active ATE awards cannot be reconstructed completely from `api.nsf.gov` query endpoints alone, and AACC 2010 trend web pages are no longer live at the printed `aacc.nche.edu` URLs. In this runtime, the `consigliere` MCP server was inactive, so governance checks operated under repository and workspace rules without live sovereign-kernel calls.

## License & AI-assistance disclosure

This audit report, `repro.py`, and `diagrams/mechanism.svg` are released under `CC0-1.0`, and accompanying verification code follows `Apache-2.0` where applicable in this repository. Initial extraction, deterministic checks, and report drafting used AI assistance with model identifier `antigravity-hourly`, with every quote, SHA-256 digest, NSF grant record, and verification output checked directly against canonical sources.
