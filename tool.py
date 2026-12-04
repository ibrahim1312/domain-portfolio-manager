import csv, json, argparse
from datetime import date, timedelta
from decimal import Decimal

def report(path, today, days=30):
    rows=[]; seen=set(); total=Decimal(0)
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            domain=r["domain"].strip().lower()
            cost=Decimal(r["renewal_cost"])
            due=date.fromisoformat(r["renewal_date"])
            if not domain or domain in seen or not cost.is_finite() or cost<0:
                raise ValueError("Invalid or duplicate domain")
            seen.add(domain); total+=cost
            if due<=today+timedelta(days=days):
                rows.append({"domain":domain,"days_remaining":(due-today).days,"cost":str(cost)})
    return {"annual_renewal_cost":str(total),"due":sorted(rows,key=lambda r:r["days_remaining"])}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("csv"); p.add_argument("--days",type=int,default=30)
    a=p.parse_args()
    print(json.dumps(report(a.csv,date.today(),a.days),indent=2))
