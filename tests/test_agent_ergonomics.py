from __future__ import annotations

import contextlib
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import desk  # noqa: E402
from forensics.source_anchor import verify_quote_anchor  # noqa: E402
import retro_scan_completed_audits  # noqa: E402
import verify_audit  # noqa: E402


SAMPLE_JATS_XML = b"""<?xml version="1.0" encoding="UTF-8"?>
<article xmlns:xlink="http://www.w3.org/1999/xlink">
  <front>
    <article-meta>
      <title-group>
        <article-title>Randomized Trial of Behavioral Nudges in Adults</article-title>
      </title-group>
      <abstract>
        <p>The trial was registered on ClinicalTrials.gov (<ext-link ext-link-type="uri" xlink:href="https://clinicaltrials.gov/study/NCT05980429">NCT05980429</ext-link>) prior to enrollment. Two-sided tests were evaluated at alpha = 0.05 across all primary outcomes.</p>
      </abstract>
    </article-meta>
  </front>
  <body>
    <sec id="methods">
      <title>Methods</title>
      <p>Participants (N = 50) completed a single-item 1 to 5 Likert integer rating scale with no weighting or missing observations.</p>
    </sec>
    <sec id="results">
      <title>Results</title>
      <p>The primary comparison yielded t(48) = 2.01, p = 0.050 using a two-sided independent-samples t-test.</p>
      <table-wrap id="tbl1">
        <label>Table 1</label>
        <caption><p>Summary scores by group.</p></caption>
        <table>
          <tbody>
            <tr><td>Intervention (n = 25)</td><td>Mean = 3.40 (SD = 0.90)</td></tr>
            <tr><td>Control (n = 25)</td><td>Mean = 2.88 (SD = 0.92)</td></tr>
          </tbody>
        </table>
      </table-wrap>
    </sec>
  </body>
</article>
"""


def _build_valid_report_md(wid: str) -> str:
    filler_para = (
        "This deterministic verification evaluates reported summary statistics and hypothesis test values "
        "directly against the canonical open-access JATS XML record fetched from PubMed Central. "
        "Each numeric claim was anchored to its exact flattened XML substring and checked with the "
        "base-branch Python forensic kernel without altering reported rounding conventions or sample sizes. "
        "All checks reproduced cleanly under standard two-sided test assumptions and integer Likert scoring."
    )
    sections = [
        f"# Audit Report: Randomized Trial of Behavioral Nudges in Adults",
        "",
        f"- Work ID: `{wid}`",
        "- Track: `clinical-trials`",
        "",
    ]
    for idx, heading in enumerate(verify_audit.REQUIRED_SECTIONS, start=1):
        sections.append(f"## {heading}")
        sections.append("")
        if idx == 4:
            sections.append("![Mechanism diagram](diagrams/mechanism.svg)")
            sections.append("")
        sections.append(f"{filler_para} Section {idx} documents the verified evidence for {wid}.")
        sections.append("")
    return "\n".join(sections)


class TestAgentErgonomics(unittest.TestCase):
    def test_agent_instruction_files_exist_and_match_verifier(self) -> None:
        for rel in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", "CONTRIBUTING.md", "join.txt", "llms.txt", "README.md"):
            self.assertTrue((ROOT / rel).is_file(), f"Missing required doc: {rel}")

        agents_md = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        contrib_md = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        join_txt = (ROOT / "join.txt").read_text(encoding="utf-8")

        for heading in verify_audit.REQUIRED_SECTIONS:
            self.assertIn(heading, agents_md)
            self.assertIn(heading, contrib_md)

        self.assertIn(str(verify_audit.MIN_PROSE_WORDS), agents_md)
        self.assertIn(str(verify_audit.MIN_PROSE_WORDS), contrib_md)
        self.assertNotIn("at least 500", contrib_md)
        self.assertNotIn("all seven required", contrib_md)
        self.assertNotIn("License & AI-Assistance Disclosure", contrib_md)

        self.assertIn("nine open-access research tracks", join_txt)
        self.assertNotIn("seven\nopen-access research tracks", join_txt)
        self.assertIn("desk.py lab-sweep", join_txt)
        self.assertIn("desk.py quote", join_txt)
        self.assertIn("desk.py schema", join_txt)
        self.assertIn("desk.py seal", join_txt)

        n_kernels = len(desk.KERNEL_CHECK_SCHEMAS)
        llms_txt = (ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn(f"## Forensic Kernel Check Types ({n_kernels})", agents_md)
        self.assertIn(f"all {n_kernels} kernel checks", join_txt)
        self.assertIn(f"{n_kernels}-check-type index", llms_txt)
        self.assertIn("currently nine", llms_txt)
        self.assertNotIn("currently eight", llms_txt)

        nominate_yml = (ROOT / ".github" / "ISSUE_TEMPLATE" / "nominate.yml").read_text(encoding="utf-8")
        tracks_data = json.loads((ROOT / "catalog" / "tracks.json").read_text(encoding="utf-8")).get("tracks") or []
        for tr in tracks_data:
            self.assertIn(f"- {tr['id']}", nominate_yml)

    def test_kernel_check_schemas_cover_all_verify_audit_branches(self) -> None:
        va_src = (ROOT / "tools" / "verify_audit.py").read_text(encoding="utf-8")
        m_fn = re.search(r"def _run_kernel_check\(.*?def _run_gate_a\(", va_src, flags=re.S)
        self.assertIsNotNone(m_fn)
        branches = set(re.findall(r'\b(?:if|elif)\s+ctype\s*==\s*"([a-z0-9_]+)"', m_fn.group(0)))
        self.assertGreaterEqual(len(branches), 22)
        self.assertEqual(branches, set(desk.KERNEL_CHECK_SCHEMAS.keys()))

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = desk.main(["schema", "--json"])
        self.assertEqual(rc, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed["bundle_rules"]["min_prose_words"], verify_audit.MIN_PROSE_WORDS)
        self.assertEqual(parsed["bundle_rules"]["required_sections"], list(verify_audit.REQUIRED_SECTIONS))
        self.assertEqual(set(parsed["check_types"].keys()), branches)
        self.assertIn(
            "instrument_items_per_score_verified",
            parsed["check_types"]["grim"]["required_falsification_fields_by_verdict"]["ARITHMETIC_IMPOSSIBILITY"],
        )

        buf2 = io.StringIO()
        with contextlib.redirect_stdout(buf2):
            rc2 = desk.main(["schema", "grim"])
        self.assertEqual(rc2, 0)
        self.assertIn("check_type: grim", buf2.getvalue())

        buf3 = io.StringIO()
        with contextlib.redirect_stdout(buf3):
            rc3 = desk.main(["schema", "no_such_check_type_xyz"])
        self.assertEqual(rc3, 1)

    def test_next_scaffolds_starter_bundle_without_manifest_and_quote_and_seal(self) -> None:
        with tempfile.TemporaryDirectory(prefix="aca-erg-") as td:
            tmp_root = Path(td)
            (tmp_root / "catalog").mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "catalog" / "taxonomy.json", tmp_root / "catalog" / "taxonomy.json")
            shutil.copy2(ROOT / "catalog" / "tracks.json", tmp_root / "catalog" / "tracks.json")
            work_entry = {
                "id": "clin-pmc9990001",
                "track": "clinical-trials",
                "stratum": "stratified_random",
                "score": 80,
                "pmcid": "PMC9990001",
                "doi": "10.1000/test-erg",
                "title": "Randomized Trial of Behavioral Nudges in Adults",
                "pub_year": 2024,
                "journal_name": "Journal of Test Trials",
                "authors": [{"name": "Jane Doe", "orcid": None, "position": "first"}],
                "institutions": [],
                "funders": [],
            }
            (tmp_root / "catalog" / "works.json").write_text(
                json.dumps({"schema": "academic-audit-works.v1", "works": [work_entry]}, indent=2) + "\n",
                encoding="utf-8",
                newline="\n",
            )

            def fake_fetch_jats(pmcid: str, cache_dir: Path, **kwargs: object) -> tuple[bytes, Path, str, str]:
                cache_dir.mkdir(parents=True, exist_ok=True)
                dest = cache_dir / f"{pmcid.upper()}_fullText.xml"
                dest.write_bytes(SAMPLE_JATS_XML)
                sha = hashlib.sha256(SAMPLE_JATS_XML).hexdigest()
                return SAMPLE_JATS_XML, dest, sha, f"https://eutils.ncbi.nlm.nih.gov/fake/{pmcid}"

            with (
                mock.patch.object(desk, "ROOT", tmp_root),
                mock.patch.object(desk, "STATE_DIR", tmp_root / ".desk"),
                mock.patch.object(desk, "fetch_jats_xml", side_effect=fake_fetch_jats),
                mock.patch.object(desk, "fetch_clinicaltrials_study", side_effect=RuntimeError("offline")),
            ):
                # 1. Checkout scaffolds starter bundle without manifest.json
                out_next = io.StringIO()
                with contextlib.redirect_stdout(out_next):
                    rc_next = desk.main(["next", "--work-id", "clin-pmc9990001", "--local-only"])
                self.assertEqual(rc_next, 0)
                bdir = tmp_root / "audits" / "clin-pmc9990001"
                self.assertTrue((bdir / "source_snapshot.json").is_file())
                self.assertTrue((bdir / "proof.json").is_file())
                self.assertTrue((bdir / "report.md").is_file())
                self.assertTrue((bdir / "diagrams" / "mechanism.svg").is_file())
                self.assertFalse((bdir / "manifest.json").is_file())
                self.assertEqual(desk._completed_ids(), set())
                self.assertEqual(retro_scan_completed_audits._load_completed_audits(tmp_root), [])

                # 2. Unedited scaffold fails desk.py check and prints recovery hints
                out_chk_fail = io.StringIO()
                with contextlib.redirect_stdout(out_chk_fail):
                    rc_fail = desk.main(["check", "clin-pmc9990001"])
                self.assertEqual(rc_fail, 1)
                self.assertIn("Recovery hints:", out_chk_fail.getvalue())
                self.assertIn("desk.py schema", out_chk_fail.getvalue())
                self.assertIn("desk.py seal", out_chk_fail.getvalue())

                # 3. desk.py quote handles JATS XML inline-tag whitespace `( NCT05980429 )` and table XPath
                out_q1 = io.StringIO()
                with contextlib.redirect_stdout(out_q1):
                    rc_q1 = desk.main(["quote", "clin-pmc9990001", "(NCT05980429)", "--json"])
                self.assertEqual(rc_q1, 0)
                q1 = json.loads(out_q1.getvalue())
                self.assertGreaterEqual(len(q1["matches"]), 1)
                loc_nct = q1["matches"][0]
                self.assertIn("( NCT05980429 )", loc_nct["verbatim_quote"])
                ok_nct, msg_nct = verify_quote_anchor(SAMPLE_JATS_XML, loc_nct)
                self.assertTrue(ok_nct, msg_nct)

                out_q2 = io.StringIO()
                with contextlib.redirect_stdout(out_q2):
                    rc_q2 = desk.main(["quote", "clin-pmc9990001", "Mean = 3.40", "--json"])
                self.assertEqual(rc_q2, 0)
                q2 = json.loads(out_q2.getvalue())
                loc_tbl = q2["matches"][0]
                self.assertEqual(loc_tbl.get("xpath"), ".//table-wrap[@id='tbl1']")
                ok_tbl, msg_tbl = verify_quote_anchor(SAMPLE_JATS_XML, loc_tbl)
                self.assertTrue(ok_tbl, msg_tbl)

                out_q3 = io.StringIO()
                with contextlib.redirect_stdout(out_q3):
                    rc_q3 = desk.main(["quote", "clin-pmc9990001", "t(48) = 2.01, p = 0.050", "--json"])
                self.assertEqual(rc_q3, 0)
                loc_nhst = json.loads(out_q3.getvalue())["matches"][0]

                # 4. Populate proof.json + report.md and seal in one command (--skip-timestamp for offline test)
                proof = json.loads((bdir / "proof.json").read_text(encoding="utf-8"))
                proof["overall_verdict"] = "REPRODUCED_CLEAN"
                proof["plain_summary"] = (
                    "The reported intervention mean of 3.40 for 25 participants is arithmetically consistent "
                    "with an integer 1 to 5 rating scale, and the reported independent t-test reproduces the "
                    "published p-value of 0.050."
                )
                proof["checks"] = [
                    {
                        "id": "chk-1",
                        "check_type": "grim",
                        "claimed_verdict": "REPRODUCED_CLEAN",
                        "source_locator": loc_tbl,
                        "params": {"n": 25, "reported_mean": "3.40", "decimals": 2, "items_per_score": 1},
                        "falsification_checks": {
                            "methods_quote": "Participants (N = 50) completed a single-item 1 to 5 Likert integer rating scale."
                        },
                    },
                    {
                        "id": "chk-2",
                        "check_type": "nhst",
                        "claimed_verdict": "REPRODUCED_CLEAN",
                        "source_locator": loc_nhst,
                        "params": {"test_type": "t", "stat": 2.01, "reported_p": 0.050, "p_operator": "=", "df1": 48, "p_decimals": 3},
                        "falsification_checks": {
                            "methods_quote": "Two-sided tests were evaluated at alpha = 0.05 across all primary outcomes."
                        },
                    },
                ]
                (bdir / "proof.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8", newline="\n")
                (bdir / "report.md").write_text(_build_valid_report_md("clin-pmc9990001"), encoding="utf-8", newline="\n")

                out_seal = io.StringIO()
                with contextlib.redirect_stdout(out_seal):
                    rc_seal = desk.main(["seal", "clin-pmc9990001", "--model", "claude-opus-4-6", "--skip-timestamp"])
                self.assertEqual(rc_seal, 0, out_seal.getvalue())
                self.assertIn("SEALED & ACCEPTED", out_seal.getvalue())
                self.assertTrue((tmp_root / "docs" / "audits" / "clin-pmc9990001" / "index.html").is_file())
                mf = json.loads((bdir / "manifest.json").read_text(encoding="utf-8"))
                self.assertEqual(mf["contributor_model"], "claude-opus-4-6")
                self.assertEqual(desk._completed_ids(), {"clin-pmc9990001"})

                # 5. Editing report.md makes manifest stale; re-running seal preserves model and re-accepts
                (bdir / "report.md").write_text(
                    (bdir / "report.md").read_text(encoding="utf-8") + "\nAdditional sensitivity check note.\n",
                    encoding="utf-8",
                    newline="\n",
                )
                ok_stale, errs_stale, _ = verify_audit.verify_audit(tmp_root, "clin-pmc9990001", skip_timestamp=True)
                self.assertFalse(ok_stale)
                self.assertTrue(any("mismatch" in e.lower() for e in errs_stale))

                out_reseal = io.StringIO()
                with contextlib.redirect_stdout(out_reseal):
                    rc_reseal = desk.main(["seal", "clin-pmc9990001", "--skip-timestamp"])
                self.assertEqual(rc_reseal, 0, out_reseal.getvalue())
                mf2 = json.loads((bdir / "manifest.json").read_text(encoding="utf-8"))
                self.assertEqual(mf2["contributor_model"], "claude-opus-4-6")


if __name__ == "__main__":
    unittest.main()
