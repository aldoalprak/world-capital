# Updating the country facts

The country panel shows leaders, currency, population, land area and density. That data is a
snapshot saved in `index.html` (the `const F=` line and `FACTS_ASOF`), so the page works offline.
These scripts rebuild it. Run them every few months, or after an election you know about.

Needs Python 3.8+ and internet access. No packages to install.

## Steps

From the project folder:

```bash
# 1. Download the sources into scripts/update-facts/cache/ (takes about 4 minutes)
python3 scripts/update-facts/fetch_sources.py

# 2. Review what would change (changes nothing)
python3 scripts/update-facts/build.py

# 3. Write the new data and today's date into index.html
python3 scripts/update-facts/build.py --write
```

If Wikidata refuses requests (it sometimes rate-limits to 1 query a minute), step 1 stops
with a message. Run it again later with `--resume` to keep what was already downloaded.

## Reading the report from step 2

1. **Leaders that change**: compared with what the page shows now. Check that each one is a real change.
2. **Wikipedia and Wikidata disagree**: the page uses Wikipedia. Most entries here are Wikidata
   being out of date, but look at any you don't recognise.
3. **Frozen in overrides**: countries whose leaders are set by hand in `overrides.py`, next to what
   the sources say now. If the sources show a new person, update that entry in `overrides.py`
   or delete it so the Wikipedia value is used.

If the script stops with "No usable data", add the country to `overrides.py`.

## Where the data comes from

| Field | Source |
|---|---|
| Leaders | Wikipedia, [List of current heads of state and government](https://en.wikipedia.org/wiki/List_of_current_heads_of_state_and_government), with fixes from `overrides.py`. Wikidata is used only as a cross-check. |
| Currency | Wikidata (property P38), cleaned up by `overrides.CURRENCY` |
| Population | World Bank, SP.POP.TOTL (latest year available) |
| Land area | World Bank, AG.LND.TOTL.K2 (land only, excluding lakes and rivers) |
| Density | Calculated in the page: population ÷ land area |

The World Bank does not cover Vatican City, so its figures are in `overrides.EXTRA_FIGURES`.

## Files

- `fetch_sources.py`: step 1, downloads everything into `cache/` (ignored by git)
- `build.py`: steps 2 and 3, merges the sources and prints the review report
- `overrides.py`: hand-made corrections; the only file you normally edit
