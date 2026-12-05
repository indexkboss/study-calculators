"""Fetch only explicitly configured public RSS/Atom feeds; no scraping or access-control bypass."""
import csv, json
from pathlib import Path
from datetime import datetime, timezone
import feedparser
ROOT=Path(__file__).resolve().parent
INPUT=ROOT/'competitors.csv'; OUT=ROOT/'reports'/'competitor_feed_snapshot.json'
def main():
    items=[]
    with INPUT.open(newline='',encoding='utf-8') as f:
        for row in csv.DictReader(f):
            feed_url=(row.get('rss_url') or '').strip()
            if not feed_url: continue
            parsed=feedparser.parse(feed_url)
            if getattr(parsed,'bozo',False): print(f"Feed warning: {row['name']}: {parsed.bozo_exception}")
            for entry in parsed.entries[:15]:
                items.append({'competitor':row['name'],'topic':row.get('topic',''),'title':entry.get('title',''),'url':entry.get('link',''),'published':entry.get('published','')})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({'checked_at':datetime.now(timezone.utc).isoformat(),'items':items},indent=2,ensure_ascii=False),encoding='utf-8')
    print(f'Collected {len(items)} public feed entries. Add verified RSS URLs to competitors.csv to monitor sources.')
if __name__=='__main__': main()
