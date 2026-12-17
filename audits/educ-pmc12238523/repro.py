"""Replay from public files whose SHA-256 digests are checked by the verifier."""
import csv
import io
import json
from pathlib import Path

def raw(index):
    return Path(f"blob_file{index}.bin").read_bytes()

def rows(index, delimiter=","):
    return list(csv.DictReader(io.StringIO(raw(index).decode("utf-8-sig")), delimiter=delimiter))

import numpy as np
from scipy.stats import ttest_ind

def fit(filtered):
    data = [r for r in rows(5) if float(r["HearingStatus"])<=3 and (not filtered or float(r["Gender"])<=4)]
    def col(key):
        return np.array([float(r[key]) if r[key] not in ("NA","") else np.nan for r in data])
    def z(v):
        return (v-np.nanmean(v))/np.nanstd(v,ddof=1)
    asl = (z(9-col("ASL_Age")) + z(col("Lang_pref_ASL")+col("Lang_Pref_Rec_ASL"))+z(col("ASL_Comfort")))/3
    hearing = col("HearingStatus")==3
    cols = [z(col(key)) for key in ("SPANX_MM","AAI_MATH","AAI_SCIENCE","SHOMI_VIS","VVQ_Visual")]
    X = np.column_stack([np.ones(len(data)),*cols,asl,hearing])
    errors = col("err_comm_rate")
    interest = (col("StudyInterest_1")+col("StudyInterest_2"))/2
    out = {}
    for key,x,y in (("rotation",X,errors),("interest",np.column_stack([X,errors]),interest)):
        valid = np.isfinite(y) & np.all(np.isfinite(x),axis=1)
        x,y = x[valid],y[valid]
        b = np.linalg.lstsq(x,y,rcond=None)[0]
        out[key+"N"] = len(y)
        out[key+"R"] = 1-sum((y-x@b)**2)/sum((y-y.mean())**2)
        for i,v in enumerate(b):
            out[key+str(i)] = float(v)
    for i,v in enumerate(cols):
        test = ttest_ind(v[~hearing],v[hearing],equal_var=False,nan_policy="omit")
        out["t"+str(i)] = test.statistic
        out["p"+str(i)] = test.pvalue
    return out
print(json.dumps({"declared_methods_run":fit(False),"mechanism_counterfactual_run":fit(True)}))
