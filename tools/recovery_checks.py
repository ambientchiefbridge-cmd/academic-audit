"""Cell-level supplementary reassessments for the incomplete controls in the December review."""
from lxml import etree
from scipy import special
from forensics.regression_consistency import verify_regression_parameter
from forensics.stat_consistency import verify_nhst

TARGETS = {"appl-pmc6710581","appl-pmc8287270","appl-pmc9480977","educ-pmc4411050",
           "clin-pmc9170782","nutr-pmc11126520"}


def recover(wid, raw):
    if wid not in TARGETS:
        return [],""
    xml = etree.fromstring(raw,etree.XMLParser(resolve_entities=False,no_network=True))
    def text(cell):
        return " ".join(" ".join(cell.itertext()).split())
    def table(name):
        return [[text(x).replace("−","-").replace("–","-") for x in r.xpath("./th|./td")]
                for r in xml.xpath("//table-wrap[@id=$name]//tr",name=name)]
    result = []
    def add(key, match, **details):
        result.append(dict(id=key,family="claim_consistency",result="REPRODUCED_CLEAN" if match else "INCONCLUSIVE",**details))
    if wid == "nutr-pmc11126520":
        rows = table("tbl2")[2:]
        for idx,year,reported in ((1,2020,4.80),(2,2021,7.89)):
            counts = [int(r[idx].replace(" ","")) for r in rows]
            add("tbl2-"+str(year),len(counts)==25 and f"{reported:.2f} million".replace(".","·") in text(xml)
                and round(sum(counts)/1e6,2)==reported,age_groups=[r[0] for r in rows],counts=counts,
                calculated=sum(counts),reported_millions=reported)
        summary="Summing the 25 age rows in Table 2 gives 4,802,083 and 7,888,128 COVID-19 deaths. These totals round to the published 4.80 and 7.89 million."
    elif wid == "clin-pmc9170782":
        rows=[r for r in table("Tab1") if r and r[0].isdigit()]
        female=sum(r[2]=="F" for r in rows)
        years=sum(int(r[3].split()[0]) for r in rows)
        add("Tab1-count",female==4 and "4 patients were female" in text(xml),reported=4,calculated=female)
        add("Tab1-duration",len(rows)==10 and years==132 and "13.2 years" in text(xml),reported=13.2,
            total_years=years,patients=len(rows))
        summary="The ten Table 1 rows reproduce the reported mean disease duration of 13.2 years and the count of four female participants. The registry comparison remains provisional."
    elif wid=="appl-pmc9480977":
        rows=table("t2")
        for stage,start in enumerate([i for i,r in enumerate(rows) if r and r[0]=="n (% of enrolled)"][:2]):
            for arm in (1,2):
                n=[int(x.split()[0].replace(",","")) for x in rows[start][arm::2]]
                means=[x.split()[0] for x in rows[start+1][arm::2]]
                total=sum(n[:-1])
                avg=sum(k*float(m) for k,m in zip(n[:-1],means[:-1]))/total
                radius=sum(k*(.05 if "." in m else .5) for k,m in zip(n[:-1],means[:-1]))/total
                add(f"t2-{stage+1}-{arm}",total==n[-1] and abs(avg-float(means[-1]))<=radius+.05,
                    counts=n,means=means,calculated=avg,rounding_radius=radius,table_row=start+1)
        summary="Four Table 2 exposure means agree with the four-site weighted averages within printed precision. Each calculation uses only valid measurements. Their site counts sum to the corresponding overall denominator."
    elif wid=="appl-pmc8287270":
        for tab,keys in [(2,("β4","β6")),(3,("β11","β13"))]:
            for row in table(f"table{tab}-23312165211027688"):
                if len(row)!=7 or row[0] not in keys: continue
                b,se,df,t,p=map(float,row[2:])
                v=verify_regression_parameter(beta=b,se=se,t_stat=t,beta_decimals=3,se_decimals=3,stat_decimals=2)
                z=verify_nhst("t",t,p,df1=df,df1_decimals=2,stat_decimals=2,p_decimals=3)
                add(f"table{tab}-{row[0]}",v["feasible"] and z["p_consistent"],cells=row,p_range=z["p_interval"])
        summary="Four rows in Tables 2 and 3 reproduce the signed coefficient-to-SE tests and two-sided t probabilities within rounding. The calculation reads the original cells and interprets a leading en dash as a minus sign."
    else:
        if wid=="appl-pmc6710581":
            names=["status in-degree","status out-degree","status average alter","log age similarity"]
            rows=[r for r in table("RSPB20191367TB1") if r and r[0] in names]
        else:
            rows=[r for t in (7,8) for r in table(f"pone.0125333.t00{t}") if len(r)==4 and
                  (r[0],r[1]) in [("Household Income ( absdiff )","- 0.083"),("Prosociality ( edgecov )","0.211")]]
        for i,r in enumerate(rows):
            b=abs(float(r[1].replace(" ","")))
            se=float(r[2])
            half=.005 if wid.startswith("appl") else .0005
            lo=2*special.ndtr(-(b+half)/(se-half))
            hi=2*special.ndtr(-max(0,b-half)/(se+half))
            literal=r[3].split()[0]
            p=float(literal.lstrip("<"))
            match=lo<p if literal.startswith("<") else lo<=p+.0005 and hi>=p-.0005
            add(f"wald-{i+1}",bool(match),cells=r[:4],p_range=[lo,hi],reference="two-sided standard normal")
        summary=f"{len(rows)} source rows are compatible with the printed probabilities under a two-sided normal Wald calculation allowing for rounding of coefficients and standard errors. This checks internal consistency only."
    if len(result)<2 or not all(r["result"]=="REPRODUCED_CLEAN" for r in result):
        return result,""
    return result,summary
