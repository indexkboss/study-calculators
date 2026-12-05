# StudyMetric — Student Calculators & Study Tools

A static-first website starter for an international student audience. The initial release includes grade, GPA, final-grade, weighted-average and percentage calculators, plus a study planner/focus timer. Calculations run in the visitor's browser. No backend or database is required.

## Important status

This is a functional MVP starter, **not a launched business**. It has not been deployed, indexed, approved by AdSense or connected to production analytics. Search traffic, rankings, revenue and AdSense approval are not guaranteed. The legal pages are templates and must be reviewed and customized before launch.

## Requirements

- Node.js 20.3+ (recommended)
- npm
- Python 3.11+ only for the optional research scripts

## Run locally (Windows PowerShell)

```powershell
cd studymetric
npm install
npm run dev
```

Open the local URL printed by Astro (normally `http://localhost:4321`).

Build and preview:

```powershell
npm run build
npm run preview
```

## Project structure

```text
studymetric/
├── .github/workflows/weekly-review.yml
├── public/                  # favicon, robots, headers, ads.txt placeholder
├── scripts/                 # lightweight Python market-research workflows
│   ├── competitors.csv
│   ├── opportunities.csv
│   ├── monitor_rss.py
│   ├── score_opportunities.py
│   └── weekly_report.py
├── src/
│   ├── layouts/BaseLayout.astro
│   └── pages/                # SEO-friendly static routes and tools
├── .env.example
├── astro.config.mjs
└── package.json
```

## Included tools

1. `/grade-calculator/` — weighted current grade.
2. `/gpa-calculator/` — credit-weighted GPA on a basic 4.0 scale.
3. `/final-grade-calculator/` — required final exam score.
4. `/weighted-average-calculator/` — weighted average for arbitrary values.
5. `/percentage-calculator/` — percentage of, what percent, and percentage change.
6. `/study-planner/` — study time split and browser focus timer.

Each tool page includes an explanation of its formula and assumptions. Institutional grading rules vary; users should verify official policies.

## SEO and deployment checklist

Before deployment:

1. Choose and purchase a domain only after checking availability and cost.
2. Replace `YOUR-DOMAIN.example` in `astro.config.mjs`, `src/layouts/BaseLayout.astro`, and `public/robots.txt` with the actual HTTPS domain.
3. Replace the contact email placeholder on `/contact/`.
4. Review legal pages for the actual operator, jurisdiction, hosting, analytics and advertising configuration.
5. Add original, genuinely useful content and test every calculator.
6. Run `npm run build`; deploy the generated `dist/` folder to a host whose current terms permit your intended commercial use.
7. Verify HTTPS, canonical URLs, sitemap, robots.txt and mobile layouts in production.
8. Create Google Search Console and submit `/sitemap-index.xml` after deployment. Indexing and rankings are not guaranteed.

Astro generates the sitemap when `site` is set in `astro.config.mjs`; confirm the generated sitemap in `dist/` after the first build.

## Advertising

No ad network code is active. The homepage contains a visual placeholder only. Do not add AdSense scripts or seller records until the site is eligible and approved. After approval, add the network-provided code and exact `ads.txt` record, review consent requirements for the target audience, and test layouts. Never click your own ads, encourage clicks, buy fake traffic or create artificial impressions.

## Analytics and privacy

No analytics scripts are enabled by default. If adding GA4 or another analytics provider, document it in the privacy policy, configure appropriate consent controls for applicable jurisdictions, and verify the provider's current requirements. The included notice is not a complete consent-management platform.

## Optional Python research scripts

```powershell
cd scripts
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python score_opportunities.py
python monitor_rss.py
python weekly_report.py
```

- `score_opportunities.py` ranks manually researched topics using adjustable weights. Its sample scores are explicitly illustrative.
- `monitor_rss.py` reads only public RSS/Atom feeds whose URLs you add to `competitors.csv`. It does not scrape competitor pages or bypass restrictions.
- `weekly_report.py` creates a checklist; it does not invent or retrieve analytics.
- Add real feeds and sources only after checking terms and robots/usage policies.

The GitHub Actions workflow creates a weekly review checklist. It does not publish content or modify the live website. Disable it if you do not want scheduled commits.

## Opportunity score formula

Default weights: search interest 25%, trend direction 15%, competition opportunity 20%, relevance 25%, and production effort 15% (reverse-scored so lower effort is better). Rate each factor 1–5 based on evidence. This is a prioritization heuristic, not a prediction of rankings, traffic or revenue.

## Known limitations / next steps

- Domain is a placeholder and must be replaced.
- Contact email and legal operator details must be supplied.
- No real keyword-volume dataset is bundled; obtain and record data from legitimate sources.
- No Search Console, GA4, AdSense, payment or bank integrations are configured.
- No automated AI content publishing is implemented. Human review remains mandatory.
- Add unit tests and manual cross-browser checks before public launch.
- Consider a country-specific GPA scale only after validating search demand and documenting conversion rules.

## Project status

See `PROJECT_STATUS.md`.
