#!/usr/bin/env python3
"""Offline unit tests for law-review forensic verifiers, caselaw anchoring, and side-by-side exhibits."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from forensics.law_review_forensics import (  # noqa: E402
    count_on_file_with_author,
    extract_bluebook_citations,
    verify_bluebook_footnote_laundering,
    verify_legal_authority_misquotation,
    verify_legal_coi_and_recycling,
)
from forensics.law_review_overlap import verify_law_review_overlap  # noqa: E402
from forensics.source_anchor import (  # noqa: E402
    fetch_canonical_caselaw_snapshot,
    parse_bluebook_case_cite,
    sha256_bytes,
)
from plain_summary import PLAIN_VERDICT_EXPLANATIONS  # noqa: E402
from render_audit import _highlight_shared_runs, render_audit  # noqa: E402
from scope_metadata import infer_examination_scope  # noqa: E402
from timestamp_proof import compute_bundle_payload_sha256  # noqa: E402
from verify_audit import verify_audit  # noqa: E402


class TestLawReviewForensics(unittest.TestCase):
    def test_parse_bluebook_case_cite_and_mocked_caselaw_fetch(self) -> None:
        parsed = parse_bluebook_case_cite("550 U.S. 544")
        self.assertEqual(parsed["reporter_slug"], "us")
        self.assertEqual(parsed["volume"], "550")
        self.assertEqual(parsed["first_page"], "544")

        mock_cap = {
            "name": "Bell Atlantic Corp. v. Twombly",
            "name_abbreviation": "Bell Atlantic Corp. v. Twombly",
            "decision_date": "2007-05-21",
            "docket_number": "No. 05-1126",
            "first_page": "544",
            "last_page": "597",
            "court": {"name": "Supreme Court of the United States"},
            "citations": [{"cite": "550 U.S. 544", "type": "official"}],
            "casebody": {
                "attorneys": ["Michael K. Kellogg argued the cause for petitioners. Washington, D.C."],
                "opinions": [
                    {
                        "type": "majority",
                        "author": "Justice Souter",
                        "text": "We do not require heightened fact pleading of specifics, but only enough facts to state a claim to relief that is plausible on its face.",
                    }
                ],
            },
        }
        payload_bytes = json.dumps(mock_cap).encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            cdir = Path(td)
            with patch("forensics.source_anchor._http_get_browser_ua", return_value=payload_bytes):
                raw, dest, sha = fetch_canonical_caselaw_snapshot("550 U.S. 544", cdir, force_refresh=True)
            self.assertTrue(dest.is_file())
            self.assertEqual(sha, sha256_bytes(raw))
            obj = json.loads(raw.decode("utf-8"))
            self.assertEqual(obj["schema"], "caselaw-opinion-immutable.v1")
            self.assertEqual(obj["first_page"], "544")
            self.assertEqual(obj["last_page"], "597")
            self.assertIn("plausible on its face", obj["full_text"])
            self.assertTrue(any("Michael K. Kellogg" in a for a in obj["attorneys"]))

    def test_bluebook_citation_extractor_and_on_file_counter(self) -> None:
        sample = (
            "See Brown v. Bd. of Educ., 347 U.S. 483, 495 (1954) (holding that separate educational facilities are inherently unequal); "
            "Miranda v. Arizona, 384 U.S. 436, 444 (1966); 120 Harv. L. Rev. 142, 150 (2006). "
            "Interview notes on file with author; correspondence on file with the author."
        )
        cites = extract_bluebook_citations(sample)
        keys = [c["canonical_key"] for c in cites]
        self.assertEqual(keys[0], "347 us 483")
        self.assertEqual(keys[1], "384 us 436")
        self.assertIn("art:120:harvlrev:142", keys)
        self.assertIn("separate educational facilities", cites[0]["parenthetical"])
        self.assertEqual(count_on_file_with_author(sample), 2)

    def test_bluebook_footnote_laundering_all_three_triggers_and_clean_control(self) -> None:
        prior_fn = (
            "See 347 U.S. 483, 495 (1954) (holding that separate public school facilities are inherently unequal); "
            "384 U.S. 436, 444 (1966) (requiring procedural safeguards during custodial police interrogation); "
            "410 U.S. 113, 153 (1973); 418 U.S. 683, 706 (1974); 467 U.S. 837, 842 (1984); 505 U.S. 833, 846 (1992)."
        )
        # Trigger 1: ordered 6-cite string sequence without crediting prior author
        res_seq = verify_bluebook_footnote_laundering(
            target_passage=prior_fn,
            prior_passage=prior_fn,
            target_pub_year=2012,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            target_full_text="Body prose without attribution. " + prior_fn,
        )
        self.assertEqual(res_seq["verdict_code"], "FOOTNOTE_STRING_LAUNDERING")
        self.assertIn("ordered_string_cite_sequence", res_seq["trigger_reasons"])

        # Trigger 2: 4-cite sequence with copied explanatory parentheticals
        four_fn = (
            "See 347 U.S. 483, 495 (1954) (holding that separate public school facilities are inherently unequal); "
            "384 U.S. 436, 444 (1966) (requiring procedural safeguards during custodial police interrogation); "
            "410 U.S. 113, 153 (1973); 467 U.S. 837, 842 (1984)."
        )
        res_paren = verify_bluebook_footnote_laundering(
            target_passage=four_fn,
            prior_passage=four_fn,
            target_pub_year=2012,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            target_full_text=four_fn,
        )
        self.assertEqual(res_paren["verdict_code"], "FOOTNOTE_STRING_LAUNDERING")
        self.assertIn("copied_explanatory_parentheticals", res_paren["trigger_reasons"])

        # Trigger 3: shared citation error ("Mountweazel") witness across 2+ shared authorities
        err_fn = "See Twombley v. Bell Atl., 550 U.S. 544, 999 (2007); 467 U.S. 837, 842 (1984)."
        res_err = verify_bluebook_footnote_laundering(
            target_passage=err_fn,
            prior_passage=err_fn,
            target_pub_year=2012,
            prior_pub_year=2009,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            target_full_text=err_fn,
            documented_shared_errors=[
                {
                    "error_kind": "wrong_pin_page",
                    "erroneous_token": "544, 999",
                    "ground_truth_token": "544, 555",
                    "authority_key": "us:550:544",
                }
            ],
        )
        self.assertEqual(res_err["verdict_code"], "FOOTNOTE_STRING_LAUNDERING")
        self.assertIn("shared_citation_error_witness", res_err["trigger_reasons"])

        # Clean control: prior work credited locally in footnote
        credited_fn = "See Blackstone, Constitutional String Cites, 90 Yale L.J. 1 (2004), citing " + prior_fn
        res_clean = verify_bluebook_footnote_laundering(
            target_passage=credited_fn,
            prior_passage=prior_fn,
            target_pub_year=2012,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Blackstone"],
            target_full_text=credited_fn,
        )
        self.assertEqual(res_clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_legal_authority_misquotation_modes_and_clean_controls(self) -> None:
        canon_case = {
            "name_abbreviation": "Bell Atlantic Corp. v. Twombly",
            "first_page": "544",
            "last_page": "597",
            "opinions": [
                {
                    "type": "majority",
                    "author": "Justice Souter",
                    "text": (
                        "We do not require heightened fact pleading of specifics, but only enough facts "
                        "to state a claim to relief that is plausible on its face. Asking for plausible grounds "
                        "to infer an agreement does not impose a probability requirement at the pleading stage."
                    ),
                }
            ],
        }
        # Pin cite out of bounds
        res_oob = verify_legal_authority_misquotation(
            mode="pin_cite_out_of_bounds",
            target_quote="The Court adopted a strict discovery ban in Bell Atlantic Corp. v. Twombly, 550 U.S. 544, 620 (2007).",
            canonical_case_obj=canon_case,
            cited_volume="550",
            cited_first_page="544",
            claimed_pin_page=620,
            target_pub_year=2011,
        )
        self.assertEqual(res_oob["verdict_code"], "LEGAL_AUTHORITY_MISQUOTATION")

        # Pin cite inside bounds -> clean
        res_ok_pin = verify_legal_authority_misquotation(
            mode="pin_cite_out_of_bounds",
            target_quote="See Bell Atlantic Corp. v. Twombly, 550 U.S. 544, 570 (2007).",
            canonical_case_obj=canon_case,
            cited_volume="550",
            cited_first_page="544",
            claimed_pin_page=570,
            target_pub_year=2011,
        )
        self.assertEqual(res_ok_pin["verdict_code"], "REPRODUCED_CLEAN")

        # Dropped "not" negation reversal
        altered_q = "We do require heightened fact pleading of specifics, but only enough facts to state a claim"
        res_neg = verify_legal_authority_misquotation(
            mode="fabricated_or_negation_altered_quote",
            target_quote=f'In Twombly, the Court wrote that "{altered_q}."',
            canonical_case_obj=canon_case,
            cited_first_page="544",
            claimed_case_quote=altered_q,
            target_pub_year=2011,
        )
        self.assertEqual(res_neg["verdict_code"], "LEGAL_AUTHORITY_MISQUOTATION")
        self.assertEqual(res_neg["subkind"], "negation_or_polarity_reversal")

        # Completely fabricated quotation
        fab_q = "Federal district courts must dismiss every antitrust complaint unless written conspiracy transcripts are attached to the pleading"
        res_fab = verify_legal_authority_misquotation(
            mode="fabricated_or_negation_altered_quote",
            target_quote=f'The Supreme Court expressly held that "{fab_q}."',
            canonical_case_obj=canon_case,
            cited_first_page="544",
            claimed_case_quote=fab_q,
            target_pub_year=2011,
        )
        self.assertEqual(res_fab["verdict_code"], "LEGAL_AUTHORITY_MISQUOTATION")
        self.assertEqual(res_fab["subkind"], "verbatim_quote_absent_from_opinion")

        # Clean accurate quote with ellipsis
        exact_q = "We do not require heightened fact pleading of specifics . . . to state a claim to relief that is plausible on its face"
        res_exact = verify_legal_authority_misquotation(
            mode="fabricated_or_negation_altered_quote",
            target_quote=f'Justice Souter explained that "{exact_q}."',
            canonical_case_obj=canon_case,
            cited_first_page="544",
            claimed_case_quote=exact_q,
            target_pub_year=2011,
        )
        self.assertEqual(res_exact["verdict_code"], "REPRODUCED_CLEAN")

    def test_pawn_sacrifice_overlap_vs_quotes_blockquotes_and_attribution_control(self) -> None:
        copied = (
            "Administrative agencies routinely invoke informal guidance memoranda to reshape "
            "substantive statutory obligations without triggering notice and comment rulemaking "
            "procedures under the Administrative Procedure Act, leaving regulated parties with "
            "no practical avenue for pre-enforcement judicial review in federal district courts."
        )
        # Unquoted verbatim copy with a local footnote naming prior author -> UNQUOTED_PAWN_SACRIFICE_OVERLAP
        target_pawn = f"Modern doctrinal practice confirms this shift. {copied} See generally Holloway, Agency Guidance, 78 U. Chi. L. Rev. 12 (2004)."
        res_pawn = verify_law_review_overlap(
            target_passage=copied,
            prior_passage=copied,
            target_pub_year=2011,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Holloway"],
            target_full_text=target_pawn,
            check_mode="pawn_sacrifice_overlap",
        )
        self.assertEqual(res_pawn["verdict_code"], "UNQUOTED_PAWN_SACRIFICE_OVERLAP")

        # Enclosed in quotation marks -> REPRODUCED_CLEAN
        target_quoted = f'As Holloway observed, "{copied}" See Holloway (2004).'
        res_quoted = verify_law_review_overlap(
            target_passage=copied,
            prior_passage=copied,
            target_pub_year=2011,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Holloway"],
            target_full_text=target_quoted,
            check_mode="pawn_sacrifice_overlap",
        )
        self.assertEqual(res_quoted["verdict_code"], "REPRODUCED_CLEAN")

        # Introduced by a Bluebook Rule 5.1 block-quote colon intro -> REPRODUCED_CLEAN
        target_bq = f"As Holloway explained as follows:\n{copied}\nSee Holloway (2004)."
        res_bq = verify_law_review_overlap(
            target_passage=copied,
            prior_passage=copied,
            target_pub_year=2011,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Holloway"],
            target_full_text=target_bq,
            check_mode="pawn_sacrifice_overlap",
        )
        self.assertEqual(res_bq["verdict_code"], "REPRODUCED_CLEAN")

        # Backward-compatible attribution_control still returns REPRODUCED_CLEAN
        res_ctrl = verify_law_review_overlap(
            target_passage=copied,
            prior_passage=copied,
            target_pub_year=2011,
            prior_pub_year=2004,
            shared_authors=[],
            prior_author_surnames=["Holloway"],
            target_full_text=target_pawn,
            check_mode="attribution_control",
        )
        self.assertEqual(res_ctrl["verdict_code"], "REPRODUCED_CLEAN")

    def test_legal_coi_and_duplicate_recycling(self) -> None:
        canon_case = {
            "name_abbreviation": "Bell Atlantic Corp. v. Twombly",
            "decision_date": "2007-05-21",
            "attorneys": [
                "Elena Q. Vance, New Haven, Conn., filed a brief of amici curiae for Legal Scholars in support of respondents."
            ],
        }
        disc = (
            "The Supreme Court's decision in Twombly fundamentally rewrote federal pleading doctrine by abandoning "
            "notice pleading standards across complex antitrust and civil rights litigation in federal district courts nationwide."
        )
        res_coi = verify_legal_coi_and_recycling(
            mode="undisclosed_case_counsel_coi",
            target_pub_year=2010,
            author_full_name="Elena Q. Vance",
            author_identifying_anchor="New Haven",
            case_discussion_quote=disc,
            star_footnote_text="* Professor of Law, Yale Law School. Thanks to colleagues for helpful comments.",
            target_full_text="* Professor of Law. " + disc,
            canonical_case_obj=canon_case,
        )
        self.assertEqual(res_coi["verdict_code"], "UNDISCLOSED_CASE_COUNSEL_COI")

        # Disclosed in star footnote -> clean
        res_coi_clean = verify_legal_coi_and_recycling(
            mode="undisclosed_case_counsel_coi",
            target_pub_year=2010,
            author_full_name="Elena Q. Vance",
            author_identifying_anchor="New Haven",
            case_discussion_quote=disc,
            star_footnote_text="* Professor of Law. The author filed an amicus curiae brief in Twombly.",
            target_full_text="* The author filed an amicus curiae brief in Twombly. " + disc,
            canonical_case_obj=canon_case,
        )
        self.assertEqual(res_coi_clean["verdict_code"], "REPRODUCED_CLEAN")

        # Common two-word name without identifying anchor -> clean (homonym guard)
        res_homonym = verify_legal_coi_and_recycling(
            mode="undisclosed_case_counsel_coi",
            target_pub_year=2010,
            author_full_name="John Smith",
            author_identifying_anchor="",
            case_discussion_quote=disc,
            star_footnote_text="* Professor of Law.",
            target_full_text=disc,
            canonical_case_obj={
                "name_abbreviation": "Bell Atlantic Corp. v. Twombly",
                "decision_date": "2007-05-21",
                "attorneys": ["John Smith filed a brief for petitioners."],
            },
        )
        self.assertEqual(res_homonym["verdict_code"], "REPRODUCED_CLEAN")

        # Undisclosed duplicate publication / brief recycling
        block = " ".join(
            f"Section {i} examines how statutory preemption doctrine allocates regulatory authority between federal administrative agencies and state courts across interstate markets."
            for i in range(1, 22)
        )
        res_dup = verify_legal_coi_and_recycling(
            mode="undisclosed_duplicate_or_brief_recycling",
            target_pub_year=2012,
            prior_pub_year=2009,
            shared_author_surname="Vance",
            prior_title_anchor="Preemption and Federalism in Practice",
            target_full_text=block,
            prior_full_text=block,
        )
        self.assertEqual(res_dup["verdict_code"], "UNDISCLOSED_DUPLICATE_PUBLICATION")

        res_dup_clean = verify_legal_coi_and_recycling(
            mode="undisclosed_duplicate_or_brief_recycling",
            target_pub_year=2012,
            prior_pub_year=2009,
            shared_author_surname="Vance",
            prior_title_anchor="Preemption and Federalism in Practice",
            target_full_text="Adapted from Preemption and Federalism in Practice (2009). " + block,
            prior_full_text=block,
        )
        self.assertEqual(res_dup_clean["verdict_code"], "REPRODUCED_CLEAN")

    def test_taxonomy_and_plain_summary_exact_parity(self) -> None:
        tax = json.loads((ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"))
        self.assertEqual(set(tax["verdicts"].keys()), set(PLAIN_VERDICT_EXPLANATIONS.keys()))

    def test_end_to_end_bundle_verification_and_side_by_side_html_exhibit(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_root = Path(td)
            (tmp_root / "catalog").mkdir(parents=True)
            (tmp_root / "catalog" / "taxonomy.json").write_text(
                (ROOT / "catalog" / "taxonomy.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            wid = "lawr-test-sbs-001"
            bdir = tmp_root / "audits" / wid
            (bdir / "sources").mkdir(parents=True)
            (bdir / "diagrams").mkdir(parents=True)
            cdir = tmp_root / ".desk" / "cache" / wid
            cdir.mkdir(parents=True)

            opinion_text = (
                "We do not require heightened fact pleading of specifics, but only enough facts "
                "to state a claim to relief that is plausible on its face."
            )
            altered_quote = (
                "We do require heightened fact pleading of specifics, but only enough facts "
                "to state a claim to relief that is plausible on its face"
            )
            article_text = (
                "Title: Federal Pleading Standards After 2007.\n"
                f'In Bell Atlantic Corp. v. Twombly, 550 U.S. 544, 570 (2007), the Supreme Court held that "{altered_quote}."\n'
            )
            src_article = bdir / "sources" / "article.txt"
            src_article.write_text(article_text, encoding="utf-8", newline="\n")
            art_sha = sha256_bytes(src_article.read_bytes())

            case_obj = {
                "schema": "caselaw-opinion-immutable.v1",
                "source_url": "https://static.case.law/us/550/cases/0544-01.json",
                "reporter_slug": "us",
                "volume": "550",
                "first_page": "544",
                "last_page": "597",
                "name": "Bell Atlantic Corp. v. Twombly",
                "name_abbreviation": "Bell Atlantic Corp. v. Twombly",
                "decision_date": "2007-05-21",
                "docket_number": "No. 05-1126",
                "court": "Supreme Court of the United States",
                "citations": [{"cite": "550 U.S. 544", "type": "official"}],
                "attorneys": [],
                "opinions": [{"type": "majority", "author": "Justice Souter", "text": opinion_text}],
                "full_text": opinion_text,
            }
            case_bytes = (json.dumps(case_obj, indent=2, sort_keys=True) + "\n").encode("utf-8")
            (cdir / "caselaw_us_550_544.json").write_bytes(case_bytes)
            case_sha = sha256_bytes(case_bytes)

            snapshot = {
                "schema": "academic-audit-snapshot.v1",
                "work_id": wid,
                "sources": [
                    {
                        "id": "target_txt",
                        "kind": "authorized_text",
                        "bundle_file": "sources/article.txt",
                        "rights_basis": "open_license",
                        "rights_license": "cc0-1.0",
                        "rights_declaration": "Synthetic public-domain test fixture authored for deterministic verification.",
                        "sha256": art_sha,
                    },
                    {
                        "id": "case_twombly",
                        "kind": "caselaw_opinion_json",
                        "citation": "550 U.S. 544",
                        "local_file": "caselaw_us_550_544.json",
                        "sha256": case_sha,
                    },
                ],
            }
            (bdir / "source_snapshot.json").write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8", newline="\n")

            proof = {
                "schema": "academic-audit-proof.v1",
                "work_id": wid,
                "track": "law-reviews",
                "overall_verdict": "FINDING_CONFIRMED",
                "plain_summary": (
                    "This audit compared an enclosed Supreme Court quotation in a 2011 legal article against the canonical U.S. Reports opinion.\n"
                    "The article omitted the word 'not' from the quoted sentence, reversing the stated pleading standard."
                ),
                "work_meta": {
                    "title": "Federal Pleading Standards After 2007",
                    "pub_year": 2011,
                    "journal_name": "Test Law Review",
                    "authors": [{"name": "A. Tester"}],
                },
                "checks": [
                    {
                        "id": "chk_case_quote",
                        "check_type": "legal_authority_misquotation",
                        "claimed_verdict": "LEGAL_AUTHORITY_MISQUOTATION",
                        "source_locator": {
                            "source_id": "target_txt",
                            "source_kind": "authorized_text",
                            "verbatim_quote": f'In Bell Atlantic Corp. v. Twombly, 550 U.S. 544, 570 (2007), the Supreme Court held that "{altered_quote}."',
                        },
                        "params": {
                            "mode": "fabricated_or_negation_altered_quote",
                            "case_source_id": "case_twombly",
                            "cited_volume": "550",
                            "cited_first_page": "544",
                            "claimed_case_quote": altered_quote,
                            "target_pub_year": 2011,
                        },
                        "counterfactual_summary": "Restoring the omitted word 'not' reproduces the canonical opinion sentence verbatim.",
                        "falsification_checks": {
                            "canonical_reporter_opinion_verified": True,
                            "parallel_reporter_pagination_checked": True,
                            "opinion_passage_quote": opinion_text,
                        },
                    }
                ],
            }
            (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
            (bdir / "diagrams" / "mechanism.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 80"><rect width="300" height="80" fill="#fff"/></svg>\n',
                encoding="utf-8",
                newline="\n",
            )

            filler_para = " ".join(["Deterministic verification records exact quoted strings from the source text and compares them token by token against the canonical judicial opinion stored in the snapshot archive."] * 6)
            report_md = "\n\n".join(
                [
                    "# Audit Report: Federal Pleading Standards After 2007",
                    "## Target Work & Canonical Source Anchors",
                    filler_para,
                    "## Audited Claims & Verbatim Quotes",
                    filler_para,
                    "## Deterministic Forensic Verification",
                    filler_para,
                    "## Counterfactual Mechanism & Sensitivity Analysis",
                    "![Mechanism](diagrams/mechanism.svg)\n\n" + filler_para,
                    "## Falsification Checks & Alternative Explanations",
                    filler_para,
                    "## Limitations & Scope of Verdict",
                    filler_para,
                ]
            ) + "\n"
            (bdir / "report.md").write_text(report_md, encoding="utf-8", newline="\n")

            scope = infer_examination_scope(proof, snapshot)
            self.assertIn("citation_and_references", scope["examined_layers"])

            html_out = render_audit(tmp_root, wid)
            htext = html_out.read_text(encoding="utf-8")
            self.assertIn('<section class="side-by-side-exhibit"', htext)
            self.assertIn('<mark class="overlap-hl">', htext)

            l_hl, r_hl = _highlight_shared_runs("one two three four five alpha", "one two three four five beta", min_run=4)
            self.assertIn('<mark class="overlap-hl">one two three four five</mark>', l_hl)
            self.assertIn('<mark class="overlap-hl">one two three four five</mark>', r_hl)

            payload_sha, included = compute_bundle_payload_sha256(bdir)
            manifest = {
                "schema": "academic-audit-manifest.v1",
                "work_id": wid,
                "overall_verdict": "FINDING_CONFIRMED",
                "payload_sha256": payload_sha,
                "examination_scope": scope,
                "files": {
                    rel: {"sha256": sha, "bytes": (bdir / rel).stat().st_size}
                    for rel, sha in included.items()
                },
            }
            (bdir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")

            ok, errors, meta = verify_audit(tmp_root, wid, live_fetch=False, skip_timestamp=True, cache_dir=cdir)
            self.assertTrue(ok, f"Expected Gate A/B/C pass, got errors: {errors}")
            self.assertEqual(meta["verdict_codes"], ["LEGAL_AUTHORITY_MISQUOTATION"])


if __name__ == "__main__":
    unittest.main()
