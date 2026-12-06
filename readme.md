Go to https://aldoalprak.github.io/world-capital/

## Landmark photos and memory tips

Each capital has a landmark photo (`const LM=` in `index.html`): the landmark's name, its English Wikipedia article, and a 500px photo from Wikimedia Commons, which the page loads straight from Wikimedia.
Only Commons photos are used, because many images on English Wikipedia itself are non-free. Palau has no photo. If a photo stops loading, the page hides it.
Memory tips for tricky capitals are in `const TIP=`. Edit both by hand.

## Refreshing the country facts

The country panel shows each country's leaders, currency, population, land area and population density.
This data is saved inside `index.html`, so it goes out of date until you refresh it.
Refresh it every few months, or after an election.

You need Python 3.8 or newer and an internet connection. There's nothing to install.

Run these from the project folder:

```bash
# 1. Download the latest data (takes about 4 minutes)
python3 scripts/update-facts/fetch_sources.py

# 2. Check what would change (this step changes nothing)
python3 scripts/update-facts/build.py

# 3. Save the new data and today's date into index.html
python3 scripts/update-facts/build.py --write
```

- If step 1 stops because Wikidata is busy, run it again later with `--resume`. It keeps what it already downloaded.
- If step 2 shows a wrong leader, or stops with "No usable data", fix it in `scripts/update-facts/overrides.py` and run step 2 again.

Then open `index.html` to check a few countries, and commit `index.html`.

The full guide, including how to read the step 2 report and where each figure comes from, is in [scripts/update-facts/README.md](scripts/update-facts/README.md).
