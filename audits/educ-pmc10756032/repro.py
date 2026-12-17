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
from scipy.optimize import minimize
from scipy.stats import t

data = [{key.strip(): val if key.strip() == "student_id" else val.strip() for key,val in row.items()} for row in rows(1)]
rmd = raw(4).decode("utf-8-sig")
out, alternate = {}, {}
courses = ["Anatomy & Physiology", "Microbiology", "Genetics"]
fields = ("read_notes quiz explain paraphrase_notes review_session problem_set "
          "old_exams rewrote_notes watch_lecture diagrams read_textbook").split()
for course, label in zip(courses, ["ap", "micro", "gen"]):
    for exam in (1, 3):
        group = [r for r in data if r["class"] == course and r["exam"] == f"Exam {exam}"]
        for name in fields:
            key = f"{label}{exam}_{name}"
            out[key] = sum(r[name+"_count"] == "1" for r in group)
        if label == "gen":
            # Match the two-place truncation used for the printed diagram percentage.
            out[f"gen{exam}_diagram_share"] = (out[f"gen{exam}_diagrams"]*10000 // len(group))/100
for name in fields[3:] + ["diagram_share"]:
    alternate["gen1_"+name] = out["gen3_"+name]
# Test a permutation of the last five row labels in the anatomy column.
for exam in (1,3):
    for name, other in zip(fields[6:], [7,9,10,8,6]):
        alternate[f"ap{exam}_{name}"] = out[f"ap{exam}_{fields[other]}"]


def score_model(term):
    assert f"lme(Score~{term} + Class, random=~1|instructoranon/Student" in rmd
    column = term.lower()+"_strat_count"
    sample = [r for r in data if r["Zexamscore"] not in ("NA","")
              and float(r["exam_score"]) > 0 and r[column] not in ("NA","")]
    z = np.array([[1, float(r[column]), r["class"] == courses[2],
                   r["class"] == courses[1], float(r["exam_score"])] for r in sample])
    n, p = len(z), 4
    teachers, teacher = np.unique([r["instructoranon"] for r in sample], return_inverse=True)
    pairs = np.array([[u, r["student_id"]] for u,r in zip(teacher.ravel(),sample)])
    groups, ind, count = np.unique(pairs, axis=0, return_inverse=True, return_counts=True)
    owner = groups[:,0].astype(int)
    sums = np.zeros((len(groups),p+1))
    np.add.at(sums, ind.ravel(), z)
    cross = z.T @ z

    def fit(v, full=False):
        # Invert the nested random-intercept covariance using two low-rank updates.
        s, g = v
        divisor = 1+s*count
        adjusted = sums / divisor[:,None]
        by_teacher = np.zeros((len(teachers),p+1))
        np.add.at(by_teacher,owner,adjusted)
        weights = np.bincount(owner,weights=count/divisor)
        gram = cross - s*(sums.T @ adjusted)
        gram -= g*(by_teacher.T @ (by_teacher/(1+g*weights[:,None])))
        m = gram[:p,:p]
        b = np.linalg.solve(m,gram[:p,-1])
        mse = (gram[-1,-1]-b@gram[:p,-1])/(n-p)
        if full:
            return b[1], np.sqrt(mse*np.linalg.inv(m)[1,1])
        return (np.log(divisor).sum()+np.log1p(g*weights).sum()+
                np.linalg.slogdet(m)[1]+(n-p)*np.log(mse))

    optimum = minimize(fit,[2.,0.01],bounds=[(0,60)]*2,method="Powell",
                       options={"xtol":1e-9,"ftol":1e-11})
    assert optimum.success
    slope, se = fit(optimum.x, True)
    df = n - len(groups) - 1
    return float(slope), float(2*t.sf(abs(slope)/se,df))


out["active"], out["active_p"] = score_model("Active")
passive, out["passive_p"] = score_model("Passive")
out["passive_loss"] = -passive
print(json.dumps({"declared_methods_run":out, "mechanism_counterfactual_run":alternate}))
