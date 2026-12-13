# SPDX-License-Identifier: Apache-2.0
import csv
import json
import math
from pathlib import Path
import numpy as np
from scipy import linalg, stats


def read_csv_rows(path: Path) -> list[list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        return list(csv.reader(fh))


def build_physchem(rows: list[list[str]], res_rows: list[list[str]], pI_col: int, include_pI: bool) -> tuple[list[str], np.ndarray]:
    alph = sorted("ACDEFGHIKLMNPQRSTVWY")
    hyd_map = {r[0]: float(r[3]) for r in res_rows[1:]}
    hydrophobic = {"A", "I", "L", "F", "V"}
    amphipathic = {"W", "Y", "M"}
    polar = {"Q", "N", "S", "T", "C", "M"}
    charged = {"K", "R", "D", "E", "H"}

    seqs = [r[0] for r in rows[1:]]
    dim = 26 if include_pI else 25
    X = np.zeros((len(seqs), dim), dtype=np.float64)
    for i, seq in enumerate(seqs):
        for j, aa in enumerate(alph):
            X[i, j] = seq.count(aa)
        X[i, 20] = sum(1 for c in seq if c in hydrophobic)
        X[i, 21] = sum(1 for c in seq if c in amphipathic)
        X[i, 22] = sum(1 for c in seq if c in polar)
        X[i, 23] = sum(1 for c in seq if c in charged)
        X[i, 24] = float(np.mean([hyd_map[c] for c in seq]))
        if include_pI:
            X[i, 25] = float(rows[i + 1][pI_col])
    return seqs, X


def fit_lda_projector(X: np.ndarray, y: np.ndarray):
    n_samples = len(y)
    means = np.vstack([X[y == 0].mean(axis=0), X[y == 1].mean(axis=0)])
    priors = np.array([(y == 0).mean(), (y == 1).mean()])
    Xc = np.vstack([X[y == 0] - means[0], X[y == 1] - means[1]])
    xbar = priors @ means
    std = Xc.std(axis=0)
    std[std == 0] = 1.0
    U, S, Vt = linalg.svd(math.sqrt(1.0 / (n_samples - 2)) * (Xc / std), full_matrices=False)
    rank = int(np.sum(S > 1e-4))
    scalings = (Vt[:rank] / std[None, :]).T / S[:rank]
    diff_p = (means[1] - means[0]) @ scalings
    w_1d = scalings @ (diff_p / linalg.norm(diff_p))
    return lambda Z: (Z - xbar) @ w_1d


def run_loo_site(
    emi_seqs: list[str],
    iso_seqs: list[str],
    X_emi: np.ndarray,
    X_iso: np.ndarray,
    y_train: np.ndarray,
    y_test: np.ndarray,
    pos_idx: int,
    token: str,
) -> tuple[float, float, int, int]:
    tr = np.array([s[pos_idx] != token for s in emi_seqs])
    te = np.array([s[pos_idx] == token for s in iso_seqs])
    proj = fit_lda_projector(X_emi[tr], y_train[tr])
    res = stats.spearmanr(proj(X_iso[te]), y_test[te])
    return float(res.statistic), float(res.pvalue), int(tr.sum()), int(te.sum())


def main() -> None:
    data_dir = Path("data")
    emi_r = read_csv_rows(data_dir / "emi_binding.csv")
    iso_r = read_csv_rows(data_dir / "iso_binding.csv")
    res_r = read_csv_rows(data_dir / "residue_dict.csv")

    y_ova_train = np.array([int(r[2]) for r in emi_r[1:]])
    yi_ova = np.array([float(r[3]) for r in iso_r[1:]])

    emi_seqs, X_emi_26 = build_physchem(emi_r, res_r, pI_col=3, include_pI=True)
    iso_seqs, X_iso_26 = build_physchem(iso_r, res_r, pI_col=4, include_pI=True)
    _, X_emi_25 = build_physchem(emi_r, res_r, pI_col=3, include_pI=False)
    _, X_iso_25 = build_physchem(iso_r, res_r, pI_col=4, include_pI=False)

    # Site 50 (index 49), most-common mutant E withheld (Supplementary Fig. 10D, top_res_heatmap.csv = 0.70 **)
    rho_50e_26, p_50e_26, n_tr_50e, n_te_50e = run_loo_site(
        emi_seqs, iso_seqs, X_emi_26, X_iso_26, y_ova_train, yi_ova, pos_idx=49, token="E"
    )
    rho_50e_25, p_50e_25, _, _ = run_loo_site(
        emi_seqs, iso_seqs, X_emi_25, X_iso_25, y_ova_train, yi_ova, pos_idx=49, token="E"
    )

    # Site 54 (index 54), WT residue R withheld (Supplementary Fig. 10B = 0.49 *, p=0.039 vs 0.408, p=0.093 ns)
    rho_54r_26, p_54r_26, _, n_te_54r = run_loo_site(
        emi_seqs, iso_seqs, X_emi_26, X_iso_26, y_ova_train, yi_ova, pos_idx=54, token="R"
    )
    rho_54r_25, p_54r_25, _, _ = run_loo_site(
        emi_seqs, iso_seqs, X_emi_25, X_iso_25, y_ova_train, yi_ova, pos_idx=54, token="R"
    )

    out = {
        "declared_methods_run": {
            "feature_count": 26,
            "site_label": "R50E_LOO_OVA_FigS10D",
            "spearman_rho": round(rho_50e_26, 6),
            "p_value": round(p_50e_26, 6),
            "n_train": n_tr_50e,
            "n_test": n_te_50e,
            "site_54r_ova_rho": round(rho_54r_26, 6),
            "site_54r_ova_p": round(p_54r_26, 6),
            "site_54r_n_test": n_te_54r,
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_feature_omission_subset",
            "feature_count": 25,
            "omitted_feature": "isoelectric_point_pI_via_reset_index_inplace_None",
            "site_label": "R50E_LOO_OVA_FigS10D",
            "spearman_rho": round(rho_50e_25, 6),
            "p_value": round(p_50e_25, 6),
            "n_train": n_tr_50e,
            "n_test": n_te_50e,
            "site_54r_ova_rho": round(rho_54r_25, 6),
            "site_54r_ova_p": round(p_54r_25, 6),
            "site_54r_n_test": n_te_54r,
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
