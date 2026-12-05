"""Create a lightweight weekly research checklist/report; no invented analytics."""
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'reports' / f'weekly-review-{date.today().isoformat()}.md'
OUT.parent.mkdir(exist_ok=True)
REPORT = f"""# StudyMetric weekly review — {date.today().isoformat()}

## Search Console
- Clicks / impressions / CTR / average position:
- Top landing pages:
- Queries gaining or losing impressions:
- Indexing or Core Web Vitals issues:

## Analytics
- Sessions / engaged sessions / returning visitors:
- Top acquisition channels:
- Top tools by visits and engagement:

## Advertising (only after approval)
- Estimated revenue / finalized revenue / payments received:
- Ad impressions / page RPM:

## Content and competitors
- New public competitor pages or feed items:
- Content gaps supported by evidence:
- Pages requiring updates:

## Decisions requiring owner approval
- [ ]

## Next three priorities
1.
2.
3.

> Do not fill missing metrics with estimates. Label external traffic figures as third-party estimates.
"""
OUT.write_text(REPORT, encoding='utf-8')
print(f'Created {OUT}')

if __name__ == '__main__':
    main = lambda: None
