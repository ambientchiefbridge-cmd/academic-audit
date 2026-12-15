"""Reproduce PMC10545115's arm-only Poisson means and robust intervals from Harvard Dataverse."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.stats import norm

SOURCE = "https://doi.org/10.7910/DVN/HQMFUS"
MEMBER = "merged data_public.tab"
DIGEST = "fafb67bea0b094f2176ede5ce5abe32400ea9dc33370d6019fab49706d5a4fe3"
# The four sample sizes uniquely identify arms in the republished Results and Table 1.
ARMS = {
    887: ("control", 3.5, [3.4, 3.6]),
    891: ("warning", 3.2, [3.0, 3.5]),
    874: ("tax", 3.1, [2.8, 3.3]),
    866: ("combined", 2.7, [2.6, 2.9]),
}


def poisson(y, x):
    """Poisson log link. Independent observations, sandwich covariance, delta method."""
    beta = np.zeros(x.shape[1])
    for _ in range(50):
        mu = np.exp(x @ beta)
        h = (x.T * mu) @ x
        delta = np.linalg.solve(h, x.T @ (y - mu))
        beta += delta
        if np.max(np.abs(delta)) < 1e-12:
            break
    else:
        raise ValueError("Poisson fit did not converge")
    mu = np.exp(x @ beta)
    bread = np.linalg.inv((x.T * mu) @ x)
    scores = x * (y - mu)[:, None]
    covariance = bread @ (scores.T @ scores) @ bread
    return np.exp(beta), covariance


def calculate(archive):
    with ZipFile(archive) as z:
        raw = z.read(MEMBER)
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError("Reviewed data digest mismatch")
    # Only retain the two variables used in the published model.
    rows = csv.DictReader(io.StringIO(raw.decode("utf-8")), delimiter="\t")
    group, count = zip(*[(r["arm"], float(r["redmeat"])) for r in rows])
    names, codes, sizes = np.unique(group, return_inverse=True, return_counts=True)
    if len(names) != 4 or set(sizes) != set(ARMS):
        raise ValueError("Unexpected arm sizes")
    y = np.array(count)
    x = np.eye(4)[codes]
    means, cov = poisson(y, x)
    result = {"source": SOURCE, "member": MEMBER, "sha256": DIGEST, "n": len(y), "arms": {}}
    z = norm.isf(.025)
    for j, n in enumerate(sizes):
        name, printed_mean, printed_ci = ARMS[n]
        arm = y[codes == j]
        mean = means[j]
        se = mean * np.sqrt(cov[j, j])
        # Independent check using the saturated model's group mean and HC0 identity.
        np.testing.assert_allclose([mean, se], [arm.mean(), arm.std() / np.sqrt(n)], rtol=1e-10)
        ci = mean + np.array([-1, 1]) * z * se
        hc1 = np.sqrt(len(y) / (len(y) - 4))
        log_ci = mean * np.exp(np.array([-1, 1]) * z * se / mean)
        widths = [float(np.ptp(values)) for values in (ci, log_ci, mean + (ci - mean) * hc1)]
        result["arms"][name] = {
            "n": int(n), "mean": round(float(mean), 7), "printed_mean": printed_mean,
            "sd": round(float(arm.std(ddof=1)), 7), "robust_se": round(float(se), 7),
            "ci95": ci.round(6).tolist(), "printed_ci95": printed_ci,
            "max_width_hc0_hc1_log": round(max(widths), 6),
            "minimum_printed_width": round(printed_ci[1] - printed_ci[0] - .1, 6),
            "matches_at_one_decimal": bool(np.array_equal(ci.round(1), printed_ci)),
        }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Public Dataverse ZIP (tabular format)")
    args = parser.parse_args()
    print(json.dumps(calculate(args.archive), indent=2))
