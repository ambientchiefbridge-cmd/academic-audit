# SPDX-License-Identifier: Apache-2.0
"""Network-free sandbox verification of Extended Data Table 2 primers for PMC5358512 (appl-pmc5358512)."""

import hashlib
import io
import json
import math
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from scipy import stats


def _revcomp(seq: str) -> str:
    return seq.upper().translate(str.maketrans("ACGT", "TGCA"))[::-1]


def _extract_docx_table_rows(docx_path: Path) -> list[list[str]]:
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(docx_path, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    tbls = root.findall(".//w:tbl", ns)
    rows: list[list[str]] = []
    for tr in tbls[0].findall(".//w:tr", ns):
        cells = [
            " ".join("".join(t.text or "" for t in tc.findall(".//w:t", ns)).split())
            for tc in tr.findall(".//w:tc", ns)
        ]
        rows.append(cells)
    return rows


def main() -> None:
    here = Path(__file__).resolve().parent
    docx_path = here / "blob_s3_supp_dataset_docx.docx"
    docx_sha = hashlib.sha256(docx_path.read_bytes()).hexdigest()
    table_rows = _extract_docx_table_rows(docx_path)

    cdna_files = {
        "CD11b": ("Itgam", "ENSMUST00000064821", "blob_ens_itgam_cdna.bin"),
        "CD11c": ("Itgax", "ENSMUST00000033053", "blob_ens_itgax_cdna.bin"),
        "NOS2": ("Nos2", "ENSMUST00000018610", "blob_ens_nos2_cdna.bin"),
        "C1Qa": ("C1qa", "ENSMUST00000046285", "blob_ens_c1qa_cdna.bin"),
        "IL1beta": ("Il1b", "ENSMUST00000028881", "blob_ens_il1b_cdna.bin"),
        "TNFalpha": ("Tnf", "ENSMUST00000025263", "blob_ens_tnf_cdna.bin"),
        "IL6": ("Il6", "ENSMUST00000026845", "blob_ens_il6_cdna.bin"),
        "IL10": ("Il10", "ENSMUST00000016673", "blob_ens_il10_cdna.bin"),
        "CyclophilinA": ("Ppia", "ENSMUST00000132846", "blob_ens_ppia_cdna.bin"),
    }

    primer_results = []
    clean_count = 0
    failed_targets = []

    for row in table_rows[1:]:
        target_label, fwd_seq, rev_seq = row[0].strip(), row[1].strip().upper(), row[2].strip().upper()
        gene_sym, tid, bin_name = cdna_files[target_label]
        seq_bytes = (here / bin_name).read_bytes()
        seq = seq_bytes.decode("utf-8").strip().upper()

        f_pos = seq.find(fwd_seq)
        rc_rev = _revcomp(rev_seq)
        r_rc_pos = seq.find(rc_rev)
        r_sense_pos = seq.find(rev_seq)
        amplicon_bp = (r_rc_pos + len(rev_seq) - f_pos) if (f_pos >= 0 and r_rc_pos >= 0 and r_rc_pos >= f_pos) else None

        is_valid = amplicon_bp is not None and 40 <= amplicon_bp <= 1000
        if is_valid:
            clean_count += 1
        else:
            failed_targets.append(target_label)

        min_antisense_mm = len(rc_rev)
        best_antisense_pos = -1
        for i in range(len(seq) - len(rc_rev) + 1):
            sub = seq[i : i + len(rc_rev)]
            mm = sum(a != b for a, b in zip(sub, rc_rev))
            if mm < min_antisense_mm:
                min_antisense_mm = mm
                best_antisense_pos = i

        primer_results.append(
            {
                "target_label": target_label,
                "gene_symbol": gene_sym,
                "transcript_id": tid,
                "cdna_sha256": hashlib.sha256(seq_bytes).hexdigest(),
                "forward_seq": fwd_seq,
                "reverse_seq": rev_seq,
                "forward_sense_pos": f_pos,
                "reverse_antisense_pos": r_rc_pos,
                "reverse_same_sense_pos": r_sense_pos,
                "amplicon_bp": amplicon_bp,
                "min_antisense_mismatches": min_antisense_mm,
                "best_antisense_pos": best_antisense_pos,
                "valid_pcr_pair": is_valid,
            }
        )

    # Olfactory bulb nuclear density t-test check (WT 87.7 +/- 2.2 vs DKO 99.8 +/- 2.4, n=6 each)
    t_ob = (99.8 - 87.7) / math.sqrt(2.2 ** 2 + 2.4 ** 2)
    p_ob = 2.0 * float(stats.t.sf(abs(t_ob), df=10))

    payload = {
        "supp_dataset_sha256": docx_sha,
        "declared_methods_run": {
            "total_primer_pairs": len(primer_results),
            "clean_binding_pair_count": clean_count,
            "failed_pair_count": len(failed_targets),
            "failed_targets": failed_targets,
            "primer_checks": primer_results,
            "ob_density_t": round(t_ob, 4),
            "ob_density_p_two_sided": round(p_ob, 6),
        },
    }
    print(json.dumps(payload, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
