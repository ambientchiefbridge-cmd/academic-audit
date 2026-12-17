"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path
from base64 import b64decode


def raw(index):
    blob = json.loads(Path(f"blob_file{index}.bin").read_bytes())
    return b64decode(blob["content"])

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import numpy as np
from scipy.stats import t

data = rows(6)
source = raw(5).decode("utf-8-sig")
assert "checked_lgbtq == 1 & my_data$trt_grp == 0" in source
assert "is.na(my_data$checked_lgbtq) & my_data$trt_grp == 1" in source


def fit(records):
    output = {"n": len(records)}
    for name in ("rapport", "competence", "hireability", "likeability", "homophily", "approachability"):
        yname = name + "_mean"
        selected = [r for r in records if all(r[v] not in ("NA", "") for v in
                    (yname, "trt_grp", "gender3", "religion3", "lgbtq2"))]
        design = np.array([[1, int(r["trt_grp"]), r["gender3"] == "not_man",
                            r["religion3"] == "christian", r["religion3"] == "otherreligion",
                            r["lgbtq2"] == "yes"] for r in selected], dtype=float)
        y = np.array([float(r[yname]) for r in selected])
        beta, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
        assert rank == 6 and np.isfinite(y).all()
        residual = y - design @ beta
        df = len(y) - rank
        se = np.sqrt((residual @ residual) / df * np.linalg.inv(design.T @ design)[1, 1])
        output[name + "_n"] = len(y)
        output[name + "_b"] = float(beta[1])
        output[name + "_p"] = float(2 * t.sf(abs(beta[1] / se), df))
        output[name + "_se"] = float(se)
    return output


restricted = [r for r in data if (r["checked_lgbtq"] == "1") == (r["trt_grp"] == "1")]
print(json.dumps({"declared_methods_run": fit(data),
                  "mechanism_counterfactual_run": fit(restricted)}))
