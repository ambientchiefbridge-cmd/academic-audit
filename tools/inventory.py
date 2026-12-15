"""Evidence requirements for new submissions, separate from historical replay."""
import re
from decimal import Decimal, InvalidOperation


def validate_inventory(proof, report):
    errors = []
    checks = {c.get("id"):c for c in proof.get("checks", [])}
    items = proof.get("examination_inventory", [])
    if not isinstance(items, list) or not all(isinstance(i,dict) for i in items):
        return ["examination_inventory must be a list of claims"]
    if items:
        if not any(i.get("role")=="primary" for i in items):
            errors.append("identify the primary result, even if untested")
        if set(checks)-{i.get("check_id") for i in items}:
            errors.append("inventory must cover submitted checks")
    for i in items:
        status = i.get("status")
        if not str(i.get("claim") or "").strip() or not str(i.get("location") or "").strip():
            errors.append("claim and location required")
        if status in ("pass","discrepancy"):
            c = checks.get(i.get("check_id"))
            if not c or (c.get("claimed_verdict")=="REPRODUCED_CLEAN") != (status=="pass"):
                errors.append("claim disposition conflicts with proof")
        elif status not in ("explained","inconclusive","unavailable","untested") or not str(i.get("reason") or "").strip():
            errors.append("unresolved or excluded claims require a disposition and reason")
    if re.search(r"\b(?:not counted|excluded from (?:the )?(?:proof|verdict)|not scored)\b",
                 report+"\n"+str(proof.get("plain_summary") or ""),re.I) and not any(i.get("reason") for i in items):
        errors.append("record excluded observations in examination_inventory with reasons")
    if proof.get("headline_finding_impact")=="affects_headline":
        e = proof.get("headline_evidence") or {}
        c = checks.get(e.get("check_id")) or {}
        quotes = [loc.get("verbatim_quote","") for loc in [c.get("source_locator") or {},*c.get("additional_locators",[])]]
        if (not c or c.get("claimed_verdict")=="REPRODUCED_CLEAN" or
                not all(str(e.get(k) or "").strip() for k in ("primary_claim","reason","reviewed_by","corrected_result")) or
                not any(e["primary_claim"] in q for q in quotes)):
            errors.append("headline impact needs a linked primary quote, changed result, explanation and reviewer")
    return errors


def check_bindings(check):
    """JSON paths address params, locator 0 is primary. Preserve the printed token."""
    locators = [check.get("source_locator") or {}, *check.get("additional_locators",[])]
    params = check.get("params",{})
    errors = []
    for key, binding in (check.get("input_bindings") or {}).items():
        try:
            node = params
            for item in key.split("."):
                node = node[int(item)] if isinstance(node,list) else node[item]
            if type(binding["locator"])!=int or binding["locator"] < 0:
                raise ValueError("invalid locator")
            loc = locators[binding["locator"]]
            token = str(binding["literal"])
            if not binding["cell"] or not token or not re.search(r"(?<![\d.+−-])"+re.escape(token)+r"(?!\d|\.\d)", loc["verbatim_quote"]):
                raise ValueError("cell or token missing")
            if binding.get("operation") in ("sum","difference","ratio"):
                args=[]
                for operand in binding["operands"]:
                    q=locators[operand["locator"]]["verbatim_quote"]
                    raw=str(operand["literal"])
                    if not operand["cell"] or not re.search(r"(?<![\\d.+−-])"+re.escape(raw)+r"(?!\\d|\\.\\d)",q):
                        raise ValueError("operand absent")
                    args.append(Decimal(raw))
                if len(args)!=2:
                    raise ValueError("two operands required")
                val=(args[0]+args[1] if binding["operation"]=="sum" else args[0]-args[1] if binding["operation"]=="difference" else args[0]/args[1])
                if abs(val-Decimal(str(node)))>Decimal("1e-10"):
                    raise ValueError("derived value differs")
            elif isinstance(node,(float,int)) and not isinstance(node,bool):
                if Decimal(token.replace("−","-").replace(",","")) != Decimal(str(node)):
                    raise ValueError("numeric mismatch")
            elif str(node) != token:
                raise ValueError("literal mismatch")
        except (KeyError,TypeError,ValueError,IndexError,InvalidOperation,ZeroDivisionError):
            errors.append("invalid input binding for "+key)
    if check.get("check_type")=="nhst":
        q = locators[0].get("verbatim_quote","")
        p = params.get("reported_p")
        ops = {op.replace("≤","<=").replace("≥",">=") for op,v in
               re.findall(r"\b(?:p|sig\.?)\s*(<=|>=|[≤≥=<>])\s*(0?\.\d+)",q,re.I) if float(v)==p}
        if ops and params.get("p_operator","=") not in ops:
            interpretation=check.get("operator_interpretation") or {}
            if (not isinstance(interpretation,dict) or interpretation.get("literal") not in ops
                    or not str(interpretation.get("reason") or "").strip()):
                errors.append("p operator differs from source, record literal and interpretation")
    return errors


def publication_requirements(proof):
    """Require explicit accounting at the publication gate for new sealed proofs."""
    errors=[]
    items=proof.get("examination_inventory",[])
    if not items:
        errors.append("supply examination_inventory including primary claim and checked and omitted results")
    else:
        roles={i.get("role") for i in items if isinstance(i,dict)}
        missing={"primary","abstract","table","supplement"}-roles
        if missing:
            errors.append("inventory missing roles "+str(sorted(missing))+" (use untested with reason where inapplicable)")
    for c in proof.get("checks",[]):
        kind=c["check_type"]
        p=c.get("params",{})
        if kind=="contingency" and p.get("reported_p") is not None and not p.get("test_method"):
            errors.append("specify the test_method used in the table")
        if kind=="nhst" and ("stat_decimals" not in p or "p_operator" not in p):
            errors.append("declare printed statistic precision and p operator")
        if kind=="registry_diff" and (p.get("paper_claims") or {}).get("disclosed_in_paper") and not p["paper_claims"].get("disclosures"):
            errors.append("specify each amendment and its quoted basis")
        if kind=="registry_diff" and not p.get("historical_source_id") and not p.get("first_public_source_id"):
            if not any(i.get("role")=="registry_history" and i.get("reason") for i in items if isinstance(i,dict)):
                errors.append("document missing registry history in the inventory")
        keys={"nhst":{"stat","reported_p","df1","df2"}, "regression_consistency":{"beta","se","t_stat","f_stat","ci_low","ci_high","reported_p","df_resid"},
              "contingency":{"table","reported_percentages","reported_row_totals","reported_col_totals","stated_subject_n","reported_p"},
              "claim_consistency":{"inputs"}}.get(kind,set())
        def values(name,node):
            if isinstance(node,dict):
                for k,v in node.items():
                    if k not in ("decimals","stat_decimals","p_decimals","weight_decimals"):
                        yield from values(name+"."+k,v)
            elif isinstance(node,list):
                for i,v in enumerate(node):
                    yield from values(name+"."+str(i),v)
            elif type(node) in (int,float):
                yield name
        needed={x for k in keys for x in values(k,p.get(k))}
        bindings=c.get("input_bindings") or {}
        missing = needed-set(bindings)
        if missing:
            errors.append(f"{c.get('id')} missing source cell bindings for {sorted(missing)}")
        if kind=="claim_consistency" and p.get("mode")=="matched":
            left={b["locator"] for k,b in bindings.items() if k.startswith("inputs.left.")}
            right={b["locator"] for k,b in bindings.items() if k.startswith("inputs.right.")}
            if left & right:
                errors.append("use independent locators for the two reported results")
            for side in ("left","right"):
                if not any(x.startswith(side+".") for x in (k.removeprefix("inputs.") for k in bindings)):
                    errors.append("bind both matched values to source locations")
        if kind=="reexecution_sandbox" and not p.get("datasets") and not c.get("summary_only_reason"):
            errors.append("declare data files or explain the summary-only calculation")
    return errors
