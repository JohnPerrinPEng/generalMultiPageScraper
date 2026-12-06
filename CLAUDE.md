# generalMultiPageScraper (archived, Nov 2023)

Python scraper (requests + BeautifulSoup, Selenium) that walks multi-page listings and writes timestamped CSVs, plus a clean-up script (`test20231110_CleanResults.py`).

- Branches: `rescue-2023-11` holds the latest work (3 commits plus a WIP snapshot saved during the 2026-12 migration); `main` is older.
- Setup: `py -3.12 -m venv .venv && .venv/Scripts/pip install requests beautifulsoup4 pandas selenium` (Selenium needs Chrome + a matching chromedriver).
- Run: `.venv/Scripts/python <script>.py`. There is no single entry point; scripts are dated experiments.
- Tests: none. Output `*.csv` files are gitignored.
