# Funnel Studio | E-commerce Conversion Funnel Analysis

## Overview
Funnel Studio tracks the shopping journey from website visit to purchase. The analysis uses 2,400 simulated sessions to identify the largest drop-off and compare checkout completion across devices.

## Features
- Responsive dashboard with device and acquisition-channel filters, four KPIs and stage conversion bars.
- Reproducible Python dataset generation, SQLite schema and segmented SQL queries.
- JavaScript aggregation tests and Python/SQL reconciliation.

## Technology Stack
Python 3 (standard library), SQLite, HTML, CSS, vanilla JavaScript. Node.js is optional for tests.

## How to Run
Open `index.html` in a browser after extracting all files. No server or dependencies needed. Run `python analysis.py` to regenerate the CSV and dashboard data and verify totals. Run `node test.js` to test dashboard aggregation. To explore SQL, create a SQLite database using `schema.sql`, import `sessions.csv` (skip header), and execute `queries.sql`.

## Data dictionary
One row per session. `session_id`: unique integer; `device`: Mobile/Desktop; `channel`: Organic/Paid/Email; `visit`, `product`, `cart`, `checkout`, `purchase`: binary indicators of sequential stage completion. No user-level identifiers, revenue or timestamps. Conversion = purchases / visits; step completion = current stage / previous stage; zero denominator = unavailable.

## Results
| Stage | Sessions | Step completion |
|---|---:|---:|
| Visit | 2400 | 100% |
| Product | 1885 | 78.5% |
| Cart | 1061 | 56.3% |
| Checkout | 687 | 64.8% |
| Purchase | 434 | 63.2% |

Overall conversion is 18.1%. Product-to-cart loses 824 sessions (43.7%), the largest absolute and proportional step loss. Mobile checkout completion is 43.9% (145/330), versus desktop 81.0% (289/357). Investigate mobile checkout first alongside product-page friction.

![Static funnel preview](preview.png)

## Project Scope
Entirely synthetic data generated with seed 42. Device differences were deliberately encoded in checkout probabilities; findings demonstrate analytical methods, not actual customer behavior or causal evidence. Channel labels are randomly assigned and have no designed causal effect.

## Skills Demonstrated
KPI definition, funnel analysis, segmentation, SQL aggregation, data validation, dashboard design and business recommendations.
