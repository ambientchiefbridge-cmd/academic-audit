"""Optional Table 2 simulation. No downloads or persistent microdata files.

Use Python 3.11+ with NumPy, pandas and SciPy. Pass a directory with the two
wages CSVs, logit_data.csv, deciles.rds and replicates_1719.gz under their
original names. source_snapshot.json records the URLs, versions and hashes.
Example: python paired.py --inputs inputs --draws 6000 --clusters 3000 --workers 4
One draw holds the loss model fixed across two samples and 161 weight vectors.
"""

import argparse
import gzip
import hashlib
import io
import json
import os
import struct
import sys
import tempfile
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for var in (
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[var] = "1"

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.special import expit, logit


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def validate(data):
    src = json.loads(Path(__file__).with_name("source_snapshot.json").read_text(encoding="utf-8"))
    files = {
        Path(v["file_path"]).name: v["sha256"]
        for v in src["sources"]
        if v["id"] in {"wages", "filtered"}
    }
    files.update({v["filename"]: v["sha256"] for v in src["counterfactual_inputs"]})
    check(len(files) == 5, "Input list")
    for name, pin in files.items():
        with (data / name).open("rb") as f:
            check(
                hashlib.file_digest(f, "sha256").hexdigest() == pin, f"Version mismatch in {name}"
            )


def align(data, work):
    work.mkdir(parents=True, exist_ok=True)
    path = data / "replicates_1719.gz"
    n_year = Counter()
    buf = io.BytesIO()
    with gzip.open(path, "rb") as f:
        buf.write(next(f))
        for line in f:
            year = line.partition(b",")[0].strip(b'"')
            n_year[int(year)] += 1
            if year == b"2019":
                buf.write(line)
    buf.seek(0)
    key = ["year", "serial", "pernum"]
    reps = [f"REPWTP{i}" for i in range(1, 161)]
    x = pd.read_csv(buf, usecols=["YEAR", "SERIAL", "PERNUM", "ASECWT"] + reps)
    buf.close()
    x = x.rename(columns={k.upper(): k for k in key}).set_index(key, verify_integrity=True)
    w = pd.read_csv(data / "wages_with_replacement_rates.csv", float_precision="round_trip")
    w = w.set_index(key, verify_integrity=True)
    check(len(w) == 66960 and (w.index.get_level_values("year") == 2019).all(), "wrong version")
    r = x.reindex(w.index)
    check(not r.isna().any().any(), "Missing match or replicate weight")
    gap = np.max(np.abs(w.weight.to_numpy() - r.ASECWT.to_numpy()))
    check(gap < 1e-8, "Inconsistent ASEC weights")
    weights = np.ascontiguousarray(r[reps].to_numpy(dtype=np.float64))
    check(np.isfinite(weights).all() and (weights >= 0).all(), "Replicate weight values")
    check((weights.sum(axis=1) > 0).all() and (weights.sum(axis=0) > 0).all(), "All-zero weights")
    b = w.benefits_amount.to_numpy()
    flag = b > 0
    check(
        (b >= 0).all() and flag.sum() == 64901 and (~flag).sum() == 2059, "Unexpected sample sizes"
    )
    w1 = pd.read_csv(
        data / "wages_logit_weights_filtered.csv", float_precision="round_trip"
    ).set_index(key, verify_integrity=True)
    check(w1.index.equals(w[flag].index), "Key set or order mismatch")
    check(
        np.allclose(w1.weight, w.weight[flag] * w1[".fitted"], rtol=1e-11, atol=1e-14),
        "Double weighting",
    )
    check(np.allclose(w.weekly_earnings, w.wage / w.weeks_worked, rtol=1e-12), "Weekly earnings")
    check(
        np.allclose(
            w1.replacement_rate_FPUC, (b[flag] + 600) / w.weekly_earnings[flag], rtol=1e-12
        ),
        "FPUC definition",
    )
    check((w.weekly_earnings > 0).all() and (w.weeks_worked > 0).all(), "Missing weekly earnings")
    out = {
        "asec_source_rows": dict(n_year),
        "matched": len(w),
        "unique_keys": bool(w.index.is_unique),
        "regular": int(flag.sum()),
        "extra": int((~flag).sum()),
        "full_weight_max_difference": float(gap),
        "missing_replicate_cells": int(r[reps].isna().sum().sum()),
        "replicate_columns": weights.shape[1],
        "n_replicate_zeros_total": int((weights == 0).sum()),
        "n_replicate_zeros_extra": int((weights[~flag] == 0).sum()),
        "states_extra": int(w[~flag].state.nunique()),
        "states_total": int(w.state.nunique()),
        "state_min_regular": int(w[flag].groupby("state").size().min()),
        "state_weight_min": float(
            pd.DataFrame(weights[flag]).groupby(w.state.to_numpy()[flag]).sum().min().min()
        ),
    }
    np.save(work / "weights.npy", weights, allow_pickle=False)
    return out


WEIGHTED_SUM = False
PROB = np.array([0.25, 0.5, 0.75])


def quantile_sorted(x, w, probs=PROB):
    """Hmisc frequency-weight quantiles for one sorted array with positive mass."""
    ok = w > 0
    x = x[ok]
    mass = np.cumsum(w[ok])
    n = mass[-1]
    check(n > 2, "Empty weighted distribution")
    h = 1 + (n - 1) * probs
    f = h - np.floor(h)
    lo = np.maximum(np.floor(h), 1)
    hi = np.minimum(lo + 1, n)
    lower = x[np.searchsorted(mass, lo)]
    upper = x[np.searchsorted(mass, hi)]
    # Preserve the exact cut when both ranks hit the same dollar value.
    # An ulp below an observed wage can move the entire tied group across a cut.
    if WEIGHTED_SUM:
        return (1 - f) * lower + f * upper
    return lower + f * (upper - lower)


def design(factors, dims):
    rows = []
    cols = []
    offset = 1
    n = len(factors[0])
    rows.append(np.arange(n))
    cols.append(np.zeros(n, dtype=int))
    for k, d in zip(factors, dims):
        j = np.flatnonzero(k > 0)
        rows.append(j)
        cols.append(offset + k[j] - 1)
        offset += d - 1
    return csr_matrix(
        (np.ones(sum(map(len, rows))), (np.concatenate(rows), np.concatenate(cols))),
        shape=(n, offset),
    )


def classify(wages, cuts):
    return np.searchsorted(cuts, wages, side="left")


class Model:
    def __init__(self, data):
        cat = ["two_digit_occ", "two_digit_ind", "state"]

        def load(name):
            return pd.read_csv(
                data / name, dtype={k: str for k in cat}, float_precision="round_trip"
            )

        tr = load("logit_data.csv")
        target = load("wages_with_replacement_rates.csv")
        check(
            len(tr) == 61403 and tr.year.eq(2020).all() and set(tr.month) == set(range(4, 8)),
            "MORG data",
        )
        self.y = tr.job_loser.astype(float).to_numpy()
        self.w = tr.weight.to_numpy()
        self.earn = tr.weekly_earnings.to_numpy()
        self.order = np.flatnonzero(self.y > 0)
        self.order = self.order[np.argsort(self.earn[self.order], kind="stable")]
        self.eligible = (tr[cat].notna().all(axis=1) & (tr.weekly_earnings > 0)).to_numpy()
        self.n = len(tr)
        check(self.eligible.sum() == 61378 and np.isfinite(self.w).all(), "Missing values")
        self.full = target
        self.earn_target = target.weekly_earnings.to_numpy()
        self.fc_tr = []
        self.fc_te = []
        self.dims = [10]
        for k in cat:
            levels = sorted(tr[k].dropna().unique())
            labels = {v: j for j, v in enumerate(levels)}
            check(target[k].isin(levels).all(), "Unknown level")
            self.fc_tr.append(tr[k].map(labels).fillna(-1).to_numpy(dtype=np.int32))
            self.fc_te.append(target[k].map(labels).to_numpy(dtype=np.int32))
            self.dims.append(len(levels))
        # This SHA-256 verified R XDR vector has 11 IEEE double values at offset 32.
        # Reading the bytes does not execute R or deserialize any program objects.
        self.published_cuts = np.array(
            struct.unpack(">11d", (data / "deciles.rds").read_bytes()[32:120])
        )[1:-1]

    def fit(self, counts=None, *, person_clusters=False):
        baseline = counts is None
        if baseline:
            counts = np.ones(self.n, dtype=np.int64)
        check(
            len(counts) == self.n
            and np.min(counts) >= 0
            and (person_clusters or counts.sum() == self.n),
            "MORG bootstrap size",
        )
        # Deciles among job losers, before the GLM drops records with missing factors.
        ids = self.order
        cuts = quantile_sorted(self.earn[ids], self.w[ids] * counts[ids], np.arange(1, 10) / 10.0)
        check(np.all(np.diff(cuts) > 0), "Degenerate income cutpoints")
        if baseline:
            check(np.allclose(cuts, self.published_cuts, atol=1e-10, rtol=0), "Income cuts differ")
            cuts = self.published_cuts
        use = np.flatnonzero((counts > 0) & self.eligible)
        f = [classify(self.earn[use], cuts)] + [v[use] for v in self.fc_tr]
        check(
            all((np.bincount(a, minlength=d) > 0).all() for a, d in zip(f, self.dims)),
            "Missing bootstrap factor level",
        )
        X = design(f, self.dims)
        y = self.y[use]
        # Scale as in process_basic_cps.R (point) or run_bootstraps.R (bootstrap).
        # Counts represent repeated rows. Do not combine counts with the starting probabilities.
        unit = self.w[use] * ((self.n if baseline else 1.0) / (self.w @ counts))
        freq_weight = unit * counts[use]
        mu = (unit * y + 0.5) / (unit + 1)

        def dev(p):
            return -2 * (freq_weight @ np.log(np.where(y > 0, p, 1 - p)))

        prev = dev(mu)
        eps = np.finfo(float).eps
        for step in range(1, 26):
            v = mu * (1 - mu)
            z = logit(mu) + (y - mu) / v
            XtW = X.multiply((freq_weight * v)[:, None]).T
            beta = np.linalg.solve((XtW @ X).toarray(), XtW @ z)
            mu = np.clip(expit(X @ beta), eps, 1 - eps)
            d = dev(mu)
            if abs(prev - d) / (0.1 + abs(d)) < 1e-8:
                break
            prev = d
        else:
            raise ValueError("GLM did not converge")
        fc = [classify(self.earn_target, cuts)] + self.fc_te
        linear = np.full(len(self.earn_target), beta[0])
        pos = 1
        for a, k in zip(fc, self.dims):
            linear += np.r_[0.0, beta[pos : pos + k - 1]][a]
            pos += k - 1
        check(pos == len(beta), "Design matrix mismatch")
        fit = np.clip(expit(linear), eps, 1 - eps)
        return fit, cuts, step


LABELS = ("main", "pua", "outer", "fixed", "cash_only")
COLUMNS = ("p25", "median", "p75", "share_over_1")


def ranks(n):
    h = 1 + (n - 1) * PROB
    lo = np.floor(h)
    return np.r_[lo, lo + 1], h - lo


def at_ranks(values, frac):
    if WEIGHTED_SUM:
        return values[:3] * (1 - frac) + values[3:] * frac
    return values[:3] + frac * (values[3:] - values[:3])


def simple(x, w):
    """Slow direct reference, independent sort for each weight vector."""
    order = np.argsort(x, kind="stable")
    return np.r_[quantile_sorted(x[order], w[order]), w[x > 1].sum() / w.sum()]


class Distribution:
    def __init__(self, frame, work, baseline_fit):
        b = frame.benefits_amount.to_numpy()
        earn = frame.weekly_earnings.to_numpy()
        st = np.unique(frame.state.to_numpy(), return_inverse=True)[1]
        self.state = st
        self.b = b
        self.earn = earn
        self.raw = np.load(work / "weights.npy", mmap_mode="r")
        self.original = frame.weight.to_numpy()
        self.reg = np.flatnonzero(b > 0)
        self.extra = np.flatnonzero(b == 0)
        rr = (b[self.reg] + 600.0) / earn[self.reg]
        self.reg = self.reg[np.argsort(rr, kind="stable")]
        self.x = (b[self.reg] + 600.0) / earn[self.reg]
        check(np.all(np.diff(self.x) >= 0), "Ratio order")
        self.s = st[self.reg]
        self.be = b[self.reg]
        self.s_extra = st[self.extra]
        self.e_extra = earn[self.extra]
        self.j1 = np.searchsorted(self.x, 1.0, side="right")
        self.main_w = np.ascontiguousarray(
            np.column_stack((self.original[self.reg], self.raw[self.reg])).T
        )
        self.ext_w = np.ascontiguousarray(
            np.column_stack((self.original[self.extra], self.raw[self.extra])).T
        )
        self.K = self.main_w.shape[0]
        check(self.K == 161, "Expected unrestricted and 160 replicate weights")
        self.fixed = self.impute(self.main_w[0] * baseline_fit[self.reg])
        self.fixed_order = self.order(self.fixed)
        self.cash_order = self.order(np.zeros_like(self.fixed))

    def impute(self, w):
        denom = np.bincount(self.s, weights=w)
        check(np.min(denom) > 0, "Empty regular UC state")
        return 0.5 * np.bincount(self.s, weights=w * self.be) / denom

    def order(self, amount):
        r = (600.0 + amount[self.s_extra]) / self.e_extra
        j = np.argsort(r, kind="stable")
        r = r[j]
        return j, r, np.searchsorted(self.x, r, side="right"), np.searchsorted(r, 1.0, side="right")

    def augmented(self, aa, wb, order):
        # aa[k] is the mass of the first k regular observations sorted by their ratio.
        # Insert only 2,059 extra ratios instead of re-sorting the full 66,960 rows.
        j, r, counts, cut = order
        bb = np.empty(len(j) + 1)
        bb[0] = 0
        np.cumsum(wb[j], out=bb[1:])
        total = aa[-1] + bb[-1]
        targets, frac = ranks(total)
        combined = bb[1:] + aa[counts]
        k = np.searchsorted(combined, targets, side="left")
        aidx = np.searchsorted(aa[1:], targets - bb[k], side="left")
        vals = np.minimum(
            np.where(k < len(r), r[np.minimum(k, len(r) - 1)], np.inf),
            np.where(aidx < len(self.x), self.x[np.minimum(aidx, len(self.x) - 1)], np.inf),
        )
        check(np.isfinite(vals).all(), "Rank out of range")
        return np.r_[at_ranks(vals, frac), 1.0 - (aa[self.j1] + bb[cut]) / total]

    def compute(self, fit, sensitivity=True):
        variants = 5 if sensitivity else 2
        out = np.empty((variants, self.K, 4))
        prob = fit[self.reg]
        prob_extra = fit[self.extra]
        aa = np.empty(len(self.reg) + 1)
        aa[0] = 0
        for k in range(self.K):
            wa = self.main_w[k] * prob
            wb = self.ext_w[k] * prob_extra
            np.cumsum(wa, out=aa[1:])
            targets, frac = ranks(aa[-1])
            out[0, k, :3] = at_ranks(self.x[np.searchsorted(aa[1:], targets)], frac)
            out[0, k, 3] = 1.0 - aa[self.j1] / aa[-1]
            current = self.order(self.impute(wa))
            out[1, k] = self.augmented(aa, wb, current)
            if sensitivity:
                if k == 0:
                    outer = current
                out[2, k] = self.augmented(aa, wb, outer)
                out[3, k] = self.augmented(aa, wb, self.fixed_order)
                out[4, k] = self.augmented(aa, wb, self.cash_order)
        return out

    def direct(self, fit, k):
        # Separate reference implementation: impute with grouped sums and sort all persons.
        ok = self.b > 0
        w0 = self.original * fit
        w = (self.raw[:, k - 1] if k else self.original) * fit

        def state_formula(weights):
            state = self.state[ok]
            mean = np.zeros(state.max() + 1)
            np.add.at(mean, state, weights[ok] * self.b[ok])
            mass = np.zeros_like(mean)
            np.add.at(mass, state, weights[ok])
            return 0.5 * mean / mass

        def full(imp):
            y = (np.where(ok, self.b, imp[self.state]) + 600.0) / self.earn
            return simple(y, w)

        return np.array(
            [
                simple((self.b[ok] + 600.0) / self.earn[ok], w[ok]),
                full(state_formula(w)),
                full(state_formula(w0)),
                full(self.fixed),
                full(np.zeros_like(self.fixed)),
            ]
        )


def combine(stats):
    # axis 0: method; axis 1: baseline then 160 replicate estimates; axis 2: statistic
    orig = stats[:, 0, :]
    vals = stats[:, 1:, :]
    check(vals.shape[1] == 160, "Replicate count")
    return orig, vals.mean(axis=1), (4.0 / 160) * np.sum((vals - orig[:, None, :]) ** 2, axis=1)


def se_and_mc(mu, var):
    """Last axis identifies the four statistics. Delete-one outer draws for MC uncertainty."""
    n = len(mu)
    ev = var.mean(axis=0)
    ve = mu.var(axis=0, ddof=1)
    se = 100 * np.sqrt(ev + ve)
    ev_jack = (n * ev - var) / (n - 1)
    ve_jack = ((n - 1) * ve - (n / (n - 1)) * (mu - mu.mean(axis=0)) ** 2) / (n - 2)
    leave_out = 100 * np.sqrt(ev_jack + ve_jack)

    def jack(z):
        return np.sqrt((n - 1) / n * np.sum((z - z.mean(axis=0)) ** 2, axis=0))

    return {
        "se_pp": se,
        "mcse_pp": jack(leave_out),
        "delta_pp": se[1] - se[0],
        "mcse_delta_pp": jack(leave_out[:, 1] - leave_out[:, 0]),
        "asec_variance_pp2": 10000 * ev,
        "morg_variance_pp2": 10000 * ve,
        "mean_of_replicate_means_percent": 100 * mu.mean(axis=0),
    }


def start(data, work, literal):
    global model, dist, ids, n_ids, WEIGHTED_SUM
    WEIGHTED_SUM = literal
    model = Model(data)
    dist = Distribution(model.full, work, model.fit()[0])
    tab = pd.read_csv(data / "logit_data.csv", dtype={"id": str})
    check(
        not tab.id.isna().any() and not tab.duplicated(["id", "month"]).any(),
        "Missing or ambiguous CPS person key",
    )
    people, ids = np.unique(tab.id.to_numpy(), return_inverse=True)
    n_ids = len(people)
    check(n_ids == 29522, "CPSIDP count")


def draw(job):
    clustered, i = job
    # Distinct fixed streams for resampling individual rows or whole respondents.
    seed = [2020, i // 300, i % 300] + ([1] if clustered else [])
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(seed)))
    n = n_ids if clustered else model.n
    counts = np.bincount(rng.integers(0, n, size=n, dtype=np.int64), minlength=n)
    if clustered:
        counts = counts[ids]
    fit, _, _ = model.fit(counts, person_clusters=clustered)
    table = dist.compute(fit, sensitivity=not clustered)
    check(np.isfinite(table).all(), "Nonfinite statistics")
    if i % 50 == 0:
        for j in (0, (i // 50 * 53) % 160 + 1, 160):
            gap = np.max(abs(table[:, j, :] - dist.direct(fit, j)[: len(table)]))
            check(gap < 1e-10, "Full sort cross-check")
    _, mu, var = combine(table)
    return mu, var


def baseline(data, work, literal):
    start(data, work, literal)
    fit, _, _ = model.fit()
    regular = model.full.benefits_amount.to_numpy() > 0
    check_fit = pd.read_csv(
        data / "wages_logit_weights_filtered.csv", float_precision="round_trip"
    )[".fitted"]
    gap = np.max(abs(fit[regular] - check_fit.to_numpy()))
    check(gap < 1e-7, "Main model fit")
    stats = dist.compute(fit)
    for k in range(161):
        check(np.max(abs(stats[:, k, :] - dist.direct(fit, k))) < 1e-10, "Full sort at baseline")
    pct = 100 * stats[:2, 0, :]
    check(np.array_equal(np.rint(pct), [[103, 145, 195, 76], [105, 149, 202, 77]]), "Table points")
    w = model.full.weight.to_numpy() * fit
    return {
        "main_pct": pct[0].tolist(),
        "pua_pct": pct[1].tolist(),
        "extra_weight_pct": float(100 * w[~regular].sum() / w.sum()),
        "max_fitted_gap": float(gap),
        "monthly_records": model.n,
        "complete_records": int(model.eligible.sum()),
        "cpsidp": n_ids,
    }


def simulate(pool, n, clustered):
    batches = []
    means, variances = [], []
    for first in range(0, n, 300):
        tasks = ((clustered, i) for i in range(first, min(first + 300, n)))
        m, v = map(np.asarray, zip(*pool.map(draw, tasks, chunksize=3)))
        means.append(m)
        variances.append(v)
        batches.append((100 * np.sqrt(v.mean(axis=0) + m.var(axis=0, ddof=1)))[:2])
        print(
            "Person clusters" if clustered else "Rows",
            first + len(m),
            "of",
            n,
            file=sys.stderr,
            flush=True,
        )
    stats = se_and_mc(np.concatenate(means), np.concatenate(variances))
    return dict(
        draws=n,
        methods=LABELS[:2] if clustered else LABELS,
        blocks_main_pua_pp=np.asarray(batches).tolist(),
        **{k: v.tolist() for k, v in stats.items()},
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--draws", type=int, default=300, help="Row resampling, multiples of 300")
    parser.add_argument(
        "--clusters", type=int, default=0, help="CPSIDP resampling, multiples of 300"
    )
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument(
        "--literal-interpolation",
        action="store_true",
        help="Use (1-f)*lo+f*hi to assess ties at decile cuts",
    )
    a = parser.parse_args()
    check(
        a.workers > 0 and all(n >= 0 and n % 300 == 0 for n in (a.draws, a.clusters)), "Draw counts"
    )
    data = a.inputs.resolve()
    validate(data)
    with tempfile.TemporaryDirectory(prefix="asec-pua-") as root:
        work = Path(root)
        args = (data, work, a.literal_interpolation)
        result = {
            "seed": 2020,
            "columns": COLUMNS,
            "literal_interpolation": a.literal_interpolation,
            "alignment": align(data, work),
            "points": baseline(*args),
        }
        # Close the parent's read-only memory map before Windows removes the temporary file.
        global dist
        del dist
        with ProcessPoolExecutor(max_workers=a.workers, initializer=start, initargs=args) as pool:
            if a.draws:
                result["rows"] = simulate(pool, a.draws, False)
            if a.clusters:
                result["clusters"] = simulate(pool, a.clusters, True)
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
