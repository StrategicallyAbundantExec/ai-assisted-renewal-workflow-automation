"""Local renewal triage demo. No external services or customer data."""
import csv, datetime, argparse, collections
from pathlib import Path

def classify(row, as_of):
    if row['status']=='Renewed': return 'Closed', 'No action', None
    try:
        days=(datetime.date.fromisoformat(row['expiry'])-as_of).days
    except ValueError: return 'Exception','Validate expiry date',None
    if days<0: band='Expired'
    elif days<=30: band='0–30 days'
    elif days<=60: band='31–60 days'
    elif days<=90: band='61–90 days'
    else: band='90+ days'
    action='Confirm renewal readiness' if days<=90 else 'Monitor'
    if days<0: action='Escalate expired service'
    if row['migration']=='Yes' and days<=90: action+='; coordinate migration'
    if row['etf_review']=='Yes' and days<=90: action+='; request contract review'
    return band,action,days

def run(source, destination, as_of):
    rows=list(csv.DictReader(source.open())); seen=set(); output=[]
    for row in rows:
        if row['circuit_id'] in seen: raise ValueError('Duplicate circuit ID: '+row['circuit_id'])
        seen.add(row['circuit_id']); band,action,days=classify(row,as_of)
        output.append({**row,'days_remaining':days,'queue':band,'recommended_action':action,'annualized_revenue':round(float(row['mrr'])*12,2)})
    destination.mkdir(parents=True,exist_ok=True)
    with (destination/'renewal_queue.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(output[0])); w.writeheader(); w.writerows(output)
    summary=collections.defaultdict(lambda:[0,0.0])
    for r in output:
        s=summary[r['queue']]; s[0]+=1; s[1]+=r['annualized_revenue']
    with (destination/'summary.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['queue','circuits','annualized_revenue']); w.writerows((k,v[0],round(v[1],2)) for k,v in sorted(summary.items()))
    return output

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--as-of',default='2026-12-10'); parser.add_argument('--input',type=Path,default=Path('synthetic_circuits.csv')); parser.add_argument('--output',type=Path,default=Path('output')); a=parser.parse_args(); run(a.input,a.output,datetime.date.fromisoformat(a.as_of))
