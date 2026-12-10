# Audit Report: appl-pmc5062054

## Target Work & Canonical Source Anchors

This audit examines Jonathan A C Sterne et al., ROBINS-I: a tool for assessing risk of bias in non-randomised studies of interventions, BMJ 2016;355:i4919 (`DOI: 10.1136/bmj.i4919`, `PMCID: PMC5062054`, published `2016-10-12`, cited 23,808 times in OpenAlex). The article introduces the seven-domain ROBINS-I framework developed by 35 authors across 43 institutions to evaluate risk of bias in non-randomised studies of interventions by emulating a hypothetical target randomised trial.

Six canonical public source records are SHA-256-pinned in `source_snapshot.json`:

- Target JATS XML (`pmc_pmc5062054`, `PMC5062054`): SHA-256 `5d1c0133d7e1970829960274cf442132e5f85d0d18747b3b22c45e11b50df482`.
- OpenAlex canonical record for Reference 8 (`oa_ref8_bmj_d5928`, `10.1136/bmj.d5928`): SHA-256 `c6f7da6bb1f865b0637b5c42c46160ad34957435c0c0f5d9d741f8f46b5ed677`.
- OpenAlex canonical record for Reference 9 (`oa_ref9_quadas2`, `10.7326/0003-4819-155-8-201110180-00009`): SHA-256 `992b7d317120fe16f791df53d3b33bfbc7910c5ef15b21dcc7a9eeaa4c8d4a1c`.
- OpenAlex canonical record for Reference 10 (`oa_ref10_robis`, `10.1016/j.jclinepi.2015.06.005`): SHA-256 `cfe3265d3ff010f12c4ae70a5e1675795d837786e710f784e7f763738d8cc6c2`.
- OpenAlex canonical record for Reference 12 (`oa_ref12_hernan_robins`, `10.1093/aje/kwv254`): SHA-256 `27e25822d60f8edd2e07e09542089738c42def803c0e85cf203e6a85fcccae05`.
- OpenAlex canonical record for Reference 17 (`oa_ref17_grade`, `10.1016/j.jclinepi.2010.09.011`): SHA-256 `f0a35defd38748741d508b1ff15cefaec56f044c5aac120b3ac43fe663efd5e7`.

The JATS XML front matter lists no handling editor (`editors = []`) and records only the electronic publication date (`2016-10-12`) with no submission or acceptance dates (`received_date = null`, `accepted_date = null`). Priority-profile cross-audit links connect co-authors, institutions, and venue to previously audited works in this repository: same-author confirmed findings in `appl-pmc8546498` (Julian P. T. Higgins), `nutr-pmc2020496` (Douglas G. Altman), and `nutr-pmc2844943` (Douglas G. Altman), a same-author clean audit in `ml-pmc8005925` (Isabelle Boutron), and shared institutional or venue links across University of Bristol (`appl-pmc8159796`, `appl-pmc4995441`, `ml-pmc8005925`), Harvard University (`clin-pmc5884496`, `huma-pmc3279742`, `ml-pmc11019967`), University of Oxford (`nutr-pmc2844943`), University College London (`huma-pmc4727787`), and BMJ (`appl-pmc8546498`, `nutr-pmc2844943`). Those links motivated elevated priority screening and did not predetermine the outcome of this independent audit.

## Audited Claims & Verbatim Quotes

A complete structural inventory of `PMC5062054_fullText.xml` confirms that the article contains zero empirical outcome tables, zero confidence intervals, zero NHST test statistics, zero clinical trial registrations, and zero deposited datasets. Its two tables (`tbl1` and `tbl2`) and single summary box (`boxa`) present qualitative conceptual definitions: Table 1 enumerates 7 bias domains grouped as 2 pre-intervention, 1 at-intervention, and 4 post-intervention domains, matching the body narrative ("seven domains", "first two domains", "third domain", "other four domains"); Table 2 enumerates 5 risk-of-bias judgement tiers matching Section 3.2; and Section 3.2 lists 6 ordered Stage II assessment steps matching its stated count ("following the six steps below").

Because the primary verifiable bibliographic surface is the reference list (22 entries total, 19 carrying explicit DOIs), we audited all 19 DOI-bearing citations against OpenAlex and anchored 5 foundational methodological references in `proof.json`:

- Check 1 (`c1_ref8_cochrane_rob_2011`, `/pmc-articleset/article/back/ref-list/ref[8]`): verbatim quote `"8 Higgins JPT, Altman DG, Gøtzsche PC, et al. Cochrane Bias Methods Group Cochrane Statistical Methods Group. The Cochrane Collaboration’s tool for assessing risk of bias in randomised trials. BMJ 2011 ; 343 : d5928 10.1136/bmj.d5928 pmid:22008217 . 22008217 PMC3196245"`.
- Check 2 (`c2_ref9_quadas2_2011`, `/pmc-articleset/article/back/ref-list/ref[9]`): verbatim quote `"9 Whiting PF, Rutjes AW, Westwood ME, et al. QUADAS-2 Group. QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies. Ann Intern Med 2011 ; 155 : 529 - 36 . 10.7326/0003-4819-155-8-201110180-00009 pmid:22007046 . 22007046"`.
- Check 3 (`c3_ref10_robis_2016`, `/pmc-articleset/article/back/ref-list/ref[10]`): verbatim quote `"10 Whiting P, Savović J, Higgins JPT, et al. ROBIS group. ROBIS: A new tool to assess risk of bias in systematic reviews was developed. J Clin Epidemiol 2016 ; 69 : 225 - 34 . 10.1016/j.jclinepi.2015.06.005 pmid:26092286 . 26092286 PMC4687950"`.
- Check 4 (`c4_ref12_hernan_robins_2016`, `/pmc-articleset/article/back/ref-list/ref[12]`): verbatim quote `"12 Hernán MA, Robins JM. Using big data to emulate a target trial when a randomized trial is not available. Am J Epidemiol 2016 ; 183 : 758 - 64 . 10.1093/aje/kwv254 pmid:26994063 . 26994063 PMC4832051"`.
- Check 5 (`c5_ref17_grade_2011`, `/pmc-articleset/article/back/ref-list/ref[17]`): verbatim quote `"17 Guyatt GH, Oxman AD, Schünemann HJ, Tugwell P, Knottnerus A. GRADE guidelines: a new series of articles in the Journal of Clinical Epidemiology. J Clin Epidemiol 2011 ; 64 : 380 - 2 . 10.1016/j.jclinepi.2010.09.011 pmid:21185693 . 21185693"`.

## Deterministic Forensic Verification

Running `tools/forensics/fabrication_indicators.py` (`verify_citation_forensics`) and `tools/forensics/source_anchor.py` (`verify_quote_anchor`) against the SHA-256-pinned XML and OpenAlex canonical snapshots confirms `REPRODUCED_CLEAN` across all five anchored checks:

- `c1_ref8_cochrane_rob_2011`: DOI `10.1136/bmj.d5928` matches shared surnames `[altman, higgins]` and title Jaccard `1.00`.
- `c2_ref9_quadas2_2011`: DOI `10.7326/0003-4819-155-8-201110180-00009` matches shared surnames `[rutjes, westwood, whiting]` and title Jaccard `1.00`.
- `c3_ref10_robis_2016`: DOI `10.1016/j.jclinepi.2015.06.005` matches shared surnames `[higgins, savovic, whiting]` and title Jaccard `1.00`.
- `c4_ref12_hernan_robins_2016`: DOI `10.1093/aje/kwv254` matches shared surnames `[hernan, robins]` and title Jaccard `0.88` (OpenAlex appends `: Table 1.` to the identical title).
- `c5_ref17_grade_2011`: DOI `10.1016/j.jclinepi.2010.09.011` matches shared surnames `[guyatt, knottnerus, oxman, schunemann, tugwell]` and title Jaccard `1.00`.

Across the full 19 DOI-bearing references in `PMC5062054`, every entry resolved to the exact cited authors and title in OpenAlex (19 of 19 clean; the remaining 3 references are a Wiley textbook chapter, the Ottawa Hospital Research Institute Newcastle-Ottawa Scale webpage, and a National Academies Press report without DOIs). Automated screening via `extract_jats_table_forensic_leads` confirmed 0 tabular fabrication leads, 0 NHST anomalies, and 0 spinbot tortured-phrase tells.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under `verify_citation_forensics`, a citation triggers `PHANTOM_OR_MISMATCHED_CITATION` when its explicit DOI resolves in canonical OpenAlex metadata to completely disjoint author surnames (`shared_surnames = []`) and an unrelated title (`title_jaccard < 0.10`). Here, none of the 19 DOI-bearing references approaches that threshold: all 19 share at least one author surname with the canonical OpenAlex record, and 18 of 19 achieve exact or near-exact title alignment (`title_jaccard >= 0.88`), while Reference 2 (`10.7326/0003-4819-99-4-544`, Feinstein 1983) also matches both author surname (`feinstein`) and full title verbatim inside the BMJ `<mixed-citation>` node.

For structural and disclosure sensitivity, we verified that BMJ's `<mixed-citation>` encoding omits `<article-title>` child tags, which caused the preliminary automated prescan to report `refs_with_doi_total = 0`. Direct XPath extraction of `<pub-id pub-id-type="doi">` recovered all 19 DOIs and ruled out any hidden reference defect.

## Falsification Checks & Alternative Explanations

We tested three alternative failure modes beyond citation integrity. First, we checked funding and competing-interest disclosures in `/pmc-articleset/article/back/notes[2]/fn-group/fn[3]` and `fn[4]`: the paper transparently declares grants from Cochrane, the Medical Research Council (`MR/M025209/1`, `MC_UU_12013/9`), NIH (`P01 CA134294`), and NIHR, alongside Dr Carpenter's personal fees from Pfizer and grants or non-financial support from GSK and Novartis outside the submitted work. No FundRef metadata contradicts those disclosures. Second, we checked internal count conservation across Table 1 (7 domains across 3 timing categories), Table 2 (5 judgement tiers), and Section 3.2 (6 steps), finding exact agreement everywhere. Third, we checked whether any supplementary table files were embedded in JATS XML; supplementary tables A through D are hosted externally as BMJ Web Extra files rather than inline XML, leaving zero uninspected numeric tables inside the canonical XML.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the canonical NCBI PMC JATS XML text, structural tables, disclosure notes, and all 19 DOI-bearing bibliography entries of `PMC5062054`. Because ROBINS-I is a qualitative methodological instrument without original empirical datasets, statistical tests, or embedded supplementary data tables in the XML, this audit does not evaluate empirical inter-rater reliability studies published later or external BMJ Web Extra files hosted outside PMC XML.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-top10`) and verified deterministically against SHA-256-pinned NCBI PMC XML and OpenAlex canonical JSON records with RFC 3161 cryptographic timestamping.
