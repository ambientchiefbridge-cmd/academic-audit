"""Independent checks for the 32-paper review. Optional source files are read locally."""
from pathlib import Path
import argparse
import csv
import gzip
import hashlib
import json
import struct
import tarfile

import numpy as np
from scipy import stats
from scipy.special import zeta

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "data" / "conclusions-2026-12-15"


def distribution_test():
    # Table 14. Restore zero frequency bins and pool all counts >= 6.
    obs = np.array([3132,340,65,28,14,7,2,1,1,0,0,1,1,0,0,0,1])
    exponent = 3.161955
    probs = np.arange(1., 6.)**(-exponent) / zeta(exponent)
    expected = np.r_[probs, 1-probs.sum()] * obs.sum()
    return stats.chisquare(np.r_[obs[:5], obs[5:].sum()], expected, ddof=1)


def overlaps():
    # Compare full rows including the outcome. Never export any individual row.
    base = ROOT / "audits/ml-pmc12644763/data"
    result = {}
    for name in ["mimic4_smote_36.csv", "mimic3_eICU_smote_8.csv"]:
        with (base/name).open(encoding="utf-8-sig") as f:
            rows = csv.reader(f)
            label = next(rows).index("dead")
            values = [tuple(map(float, r)) for r in rows]
        split = np.random.RandomState(256).permutation(len(values))
        n = int(.7 * len(values))
        train = {values[i] for i in split[:n]}
        test = [values[i] for i in split[n:] if values[i][label]]
        result[name] = (sum(row in train for row in test), len(test))
    return result


def source_checks(folder):
    from openpyxl import load_workbook
    entries = json.loads((DATA / "index.json").read_bytes())["entries"]

    def checked(w, label, name):
        meta = next(s for s in entries[w]["sources"] if s["label"] == label)
        src = folder / name
        with src.open("rb") as f:
            if hashlib.file_digest(f,"sha256").hexdigest() != meta["sha256"]:
                raise ValueError(name+" is a different release")
        return src

    counts = []
    for label, name, groups in [
        ("Phase 1 data","ae6419609.xlsx", [(4,16),(21,30),(35,50)]),
        ("Phase 2A data","ae6419607.xlsx", [(4,10),(14,21)])]:
        workbook = load_workbook(checked("clin-pmc9714926", label, name), read_only=True, data_only=True)
        rows = list(workbook.worksheets[1].values)
        for start,end in groups:
            block = rows[start-1:end]
            counts.append([sum(r[c] for r in block) for c in (9,10,11)])
        workbook.close()
    if counts != [[7,1,6],[5,1,5],[2,0,14],[4,2,3],[5,4,3]]:
        raise ValueError("Changed adverse event columns")
    print("Any, more than one, none", counts)

    # Read the six volumes from the pinned archive without extracting files to disk.
    levels = []
    archive = checked("psyc-pmc9272767","NMT v2.0 archive","222.tgz")
    with tarfile.open(archive,"r|gz") as tar:
        for member in tar:
            if member.isfile() and member.name.endswith("/CHARM_in_NMT_v2.0_sym.nii.gz"):
                with gzip.GzipFile(fileobj=tar.extractfile(member)) as stream:
                    header = stream.read(352)
                    dims = struct.unpack_from("<8h",header,40)
                    count = int(np.prod(dims[1:4]))
                    stream.read(int(struct.unpack_from("<f",header,108)[0])-352)
                    for _ in range(dims[5]):
                        raw = np.frombuffer(stream.read(2*count),dtype="<i2")
                        levels.append(int(np.count_nonzero(np.unique(raw))))
                break
    if levels != [4,17,36,54,88,134]:
        raise ValueError("Unexpected atlas coverage")
    print("Nonzero mask labels", levels)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--files",type=Path,help="Directory with the two spreadsheets and atlas archive")
    args = parser.parse_args()
    print("Fit with pooled tail", distribution_test())
    print("Repeated positive rows and totals", overlaps())
    if args.files:
        source_checks(args.files)
