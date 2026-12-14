# Forensic Audit Report: appl-pmc4679830

Target Article: "Diversity in Clinical and Biomedical Research: A Promise Yet to Be Fulfilled"
Authors: Sam S. Oh, Joshua Galanter, Neeta Thakur, Maria Pino-Yanes, Nicolas E. Barcelo, Marquitta J. White, Danielle M. de Bruin, Ruth M. Greenblatt, Kirsten Bibbins-Domingo, Alan H. B. Wu, Luisa N. Borrell, Chris Gunter, Neil R. Powe, and Esteban G. Burchard
Journal: PLoS Medicine, Vol. 12, Issue 12, e1001918 (December 15, 2015)
DOI: 10.1371/journal.pmed.1001918 | PMCID: PMC4679830 | OpenAlex: W2219329093
Audit Outcome: FINDING_CONFIRMED (GRANT_OR_ETHICS_RECORD_CONTRADICTION)

![Federal grant record and source verification diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

We audited the open-access PLoS Medicine Policy Forum article PMC4679830 from its canonical NCBI PMC JATS XML (SHA-256 `ef4e341351c5f9cccf4e84c0fd2c7325626d5c6bfafbe6ea70a543c93a05d396`), OpenAlex retraction and metadata snapshot (`W2219329093`, `is_retracted: false`), and S3 table raster `pmed.1001918.t001.jpg`. Public-domain NIH RePORTER v2 JSON search outputs for co-author Ruth M. Greenblatt's credited grants are bundled in `sources/nih_a122590_reporter.json`, `sources/nih_a123240_reporter.json`, and `sources/nih_u01ai034989_reporter.json`. Supporting canonical external records include OpenAlex canonical JSON for non-PMID DOI reference 24 (`10.2337/diaclin.30.3.130`), OpenAlex retraction JSON for queue candidate `10.3389/fonc.2023.1193736`, NCBI PMC JATS XML for references 20 (`PMC3980490`) and 39 (`PMC3412416`), bioRxiv preprint `10.1101/034538` (posted December 16, 2015), Wayback Machine captures of reference 37 (`2012-07-20`) and the June 2012 NIH ACD Working Group Draft Report, and U.S. Census Brief `C2010BR-02` (2010 Decennial Census).

## Audited Claims & Verbatim Quotes

In the `<funding-group>` element of PMC4679830, the published funding statement credits twelve NIH grant numbers across co-authors Esteban G. Burchard, Joshua Galanter, and Ruth M. Greenblatt. The exact sentence for Ruth M. Greenblatt reads:

> "RMG was supported by the National Institutes of Health (U01AI034989, 5K12HD052163, P01 AI083050-02, R01-A122590, R01-A123240) and The J. David Gladstone Institutes (P01 AI083050-02)."

In the third paragraph of the section titled "Barriers to Diversify Research Need Concerted Attention" (`sec004`), the article reports workforce representation relative to the general U.S. population citing references 37 and 38:

> "Moreover, less than 2% of NIH principal investigators on research project grants are black [37], a proportion much lower than in the general US population (10.2%) [38]. Similar disparities were observed for Latinos (3.4% versus 12.5%), American Indians and Alaska Natives (0.4% versus 0.7%), and Native Hawaiians and other Pacific Islanders (1.2% versus 10.2%)."

In the next paragraph of `sec004`, the article summarizes Ginther et al. (Science 2011, reference 39, `PMC3412416`):

> "To further complicate the picture, an NIH study of research grant awards found that the proportion of applications funded was 13% lower for blacks or African Americans and 4% lower for Asians than among whites [39]."

## Deterministic Forensic Verification

Running `verify_grant_and_ethics_forensics` (`mode="federal_grant_verification"`) against NIH RePORTER produces two confirmed contradictions (`GRANT_OR_ETHICS_RECORD_CONTRADICTION`) and one positive control match (`REPRODUCED_CLEAN`):

1. `chk_grant_r01_a122590`: Querying NIH RePORTER across all fiscal years (1985 through 2026) for `R01A122590`, normalized NIAID variants (`R01AI122590`, `R01AI022590`), and unprefixed forms returns zero records (`records_returned = 0`, `kind = "grant_id_not_found"`).
2. `chk_grant_r01_a123240`: Querying NIH RePORTER across all fiscal years for `R01A123240`, normalized NIAID variants (`R01AI123240`, `R01AI023240`), and unprefixed forms likewise returns zero records (`records_returned = 0`, `kind = "grant_id_not_found"`).
3. `chk_grant_u01_ai034989_control`: Querying the adjacent award `U01AI034989` returns 100 NIH RePORTER project-year rows (`The Connie Wofsy Women's HIV Study`, University of California, San Francisco, FY 2001-2018) and lists Ruth Martha Greenblatt among the principal investigators (`REPRODUCED_CLEAN`). Extending RePORTER lookups to the remaining nine NIH grants in `<funding-statement>` confirmed active matching PI, UCSF/Gladstone, or collaborator consortium records for every one (`R01HL117004`, `R01HL104608`, `P60MD006902`, `R25MD006832`, `T32GM007546`, `K23HL111636`, `KL2TR000143`, `K12HD052163`, and `P01AI083050`).

Three auxiliary kernel checks passed cleanly (`REPRODUCED_CLEAN`). Non-PMID DOI reference 24 (`10.2337/diaclin.30.3.130`, `chk_citation_ref024_chow`) resolves on OpenAlex with matching title and authors. Comparing all 14 authors between bioRxiv preprint `10.1101/034538` and PMC4679830 (`chk_preprint_author_swap`) gives Jaccard overlap 1.0 with zero added or dropped authors (apart from spelling variation between `Danille` and `Danielle`). Full-text screening (`chk_llm_prompt_residue`) detected zero conversational AI residue hits. All 34 PMID-linked references also matched their PubMed XML records with zero retractions.

Separately from the kernel-confirmed grant gap, primary source comparison documents two quantitative reporting slips in `sec004`. First, neither archived NIH Extramural Nexus post (reference 37 from July 20, 2012, nor reference 38 from August 18, 2011) reports the paired Latino, Native American, or Native Hawaiian/Pacific Islander shares. Figure 1 of the June 2012 NIH ACD Working Group Report and Table 1 of U.S. Census Brief `C2010BR-02` report Native Hawaiians and Other Pacific Islanders alone at 0.2% of the 2010 U.S. population (540,013 of 308,745,538) and 0.1% of 2010 NIH RPG principal investigators, whereas the article states 1.2% versus 10.2% (a 51-fold population overstatement caused by repeating the earlier 10.2% figure). Second, Ginther et al. (`PMC3412416`) reported 13.2 percentage points and 3.9 percentage points lower award probabilities against a 29.3% White R01 baseline rather than 13% and 4% relative reductions.

## Counterfactual Mechanism & Sensitivity Analysis

Under standard NIH RePORTER indexing (1985-2026), any active or historical extramural R01 research grant supported at UCSF or the J. David Gladstone Institutes appears under its activity code, two-letter Institute code, and six-digit serial number. We tested whether the two unverified entries resulted from character substitution between the capital letter `I` and numeral `1` (`A1` versus `AI`), which occurred occasionally in older MEDLINE grant records such as `P30A127763` or `R01A1052065`. Substituting `AI` yields `R01AI022590`, `R01AI122590`, `R01AI023240`, and `R01AI123240`, none of which exists in NIH RePORTER, PubMed, EuropePMC, or Crossref. Because PLOS Medicine deposited the raw funding-statement strings into NCBI metadata, PubMed record `26671224` now indexes both nonexistent IDs (`R01-A122590` and `R01-A123240` under `PHS HHS`) even though no corresponding federal awards exist.

## Falsification Checks & Alternative Explanations

We ran five explicit falsification checks to rule out false-positive explanations:

1. All 26 NIH Institute/Center prefixes (`AA` through `TW`) were queried for serials `022590`, `122590`, `023240`, and `123240`. Returned records (`R01HD022590` at Emory 1987-1999, `R03AG022590` at NYU 2003, `R01MH122590` at Mount Sinai 2020-2024, `R01HL023240` at Cincinnati 1985-1994, `R01NS023240` at UAB 1985-1993, `R01EY023240` at Vanderbilt 2014-2017, `F32HL123240` at Colorado 2015, and `U42RR023240` at Wisconsin 2006-2008) belong exclusively to unrelated investigators and institutions.
2. All 130 PubMed-indexed publications authored by Ruth M. Greenblatt (1985-2016) were scanned for NIH grant numbers; her Women's Interagency HIV Study awards use `U01AI034989`, `U01AI042590` (with Stephen Gange at Johns Hopkins), `R01AI048483`, `R01AI065233`, `R01AI052065`, `R01AI057006`, `R01AI098472`, and `R01AI111925`, with zero occurrences of `A122590` or `A123240` anywhere outside `PMC4679830`.
3. Queue tag `external_retraction_cascade:1` linked retracted paper `10.3389/fonc.2023.1193736` via an author-name string collision; OpenAlex ORCID records prove the retracted paper's author (`Neha Thakur`, `0000-0003-1752-4428`, Graphic Era University) is distinct from target co-author `Neeta Thakur` (`0000-0001-6126-6601`, UCSF).
4. Table 1 image `pmed.1001918.t001.jpg` matches the JATS XML table text cell-by-cell.
5. Alternative benign origins for `R01-A122590` and `R01-A123240` include transcription typos across institutional awards or unfunded grant application numbers entered during manuscript submission.

## Limitations & Scope of Verdict

NIH RePORTER indexes funded extramural and intramural awards from FY 1985 onward and omits unfunded applications; pre-1985 grants are outside RePORTER coverage, though serial numbers `22590` and `23240` match mid-1980s awards elsewhere that are indexed (`1985-1987`), and Greenblatt's funded research career begins after 1985. Reference 40 relies on an unpublished 2014 NIH Office of Extramural Research FOIA dataset (`42.1% versus 48.6%` in 1985 and `19.3% versus 23.3%` in 2013) that is not independently archived online. Operational note: the `consigliere` MCP server was inactive in this runtime session, so local execution logging omitted `consigliere` `log_evidence` calls. Audit model: `antigravity-hourly`.

## Licensing

This audit report and reproduction script are released under `CC0-1.0` (public domain dedication). The verification framework and base-branch kernel tools are licensed under `Apache-2.0`. All analyses describe empirical discrepancies between published text and public records using neutral, non-intent language.
