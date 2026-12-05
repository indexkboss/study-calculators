"""Score manually researched content opportunities. Scores are prioritization aids, not traffic forecasts."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
INPUT=ROOT/'opportunities.csv'
OUTPUT=ROOT/'reports'/'opportunity_scores.csv'
WEIGHTS={'search_interest_1_5':0.25,'trend_1_5':0.15,'competition_opportunity_1_5':0.20,'relevance_1_5':0.25,'effort_1_5':0.15}
def main():
    OUTPUT.parent.mkdir(exist_ok=True)
    with INPUT.open(newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
    scored=[]
    for row in rows:
        score=0
        for key,weight in WEIGHTS.items():
            value=max(1,min(5,float(row[key])))
            if key=='effort_1_5': value=6-value # lower effort is better
            score+=value*weight
        row['opportunity_score_100']=round(score*20,1)
        scored.append(row)
    scored.sort(key=lambda r:r['opportunity_score_100'],reverse=True)
    with OUTPUT.open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(scored[0].keys()) if scored else [])
        if scored: writer.writeheader();writer.writerows(scored)
    print(f'Wrote {len(scored)} scored opportunities to {OUTPUT}')
    print('Scores are heuristic priorities, not measured search volume, ranking probability or revenue.')
if __name__=='__main__': main()
