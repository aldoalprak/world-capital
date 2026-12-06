"""Step 1: download the raw sources into cache/.

  - World Bank: population (SP.POP.TOTL) and land area (AG.LND.TOTL.K2), latest year with data
  - Wikidata: head of state, head of government and currency for each country
  - Wikipedia: wikitext of "List of current heads of state and government"

Wikidata's query service sometimes rate-limits to 1 request a minute; each answer is cached
so a re-run with --resume skips what is already downloaded. Without --resume the cache is cleared first.

Usage:  python3 scripts/update-facts/fetch_sources.py [--resume]
"""
import hashlib, json, re, shutil, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = HERE / "cache"
UA = {"User-Agent": "capitals-atlas-data-script/1.0", "Accept": "application/sparql-results+json"}

if "--resume" not in sys.argv and CACHE.exists():
    shutil.rmtree(CACHE)
CACHE.mkdir(exist_ok=True)

codes = sorted(set(re.findall(r'"i":"([A-Z]{3})"', (ROOT / "index.html").read_text())))
print(f"{len(codes)} countries in index.html")


def get(url, accept_json=True):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return json.load(r) if accept_json else r.read().decode()


def sparql(q):
    cache = CACHE / f"wd-{hashlib.md5(q.encode()).hexdigest()}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    for _ in range(5):
        try:
            rows = get("https://query.wikidata.org/sparql?" + urllib.parse.urlencode({"query": q}))["results"]["bindings"]
            cache.write_text(json.dumps(rows))
            time.sleep(62)  # stay under the rate limit for the next query
            return rows
        except (urllib.error.HTTPError, TimeoutError) as e:
            if isinstance(e, urllib.error.HTTPError) and e.code != 429:
                raise
            print("  Wikidata busy, retrying in 65 s:", e, flush=True)
            time.sleep(65)
    raise SystemExit("Wikidata kept refusing; run again later with --resume")


vals = " ".join(f'"{c}"' for c in codes)
base = (f"VALUES ?code {{ {vals} }} ?c wdt:P298 ?code . ?c wdt:P31 ?t . "
        "FILTER(?t IN (wd:Q3624078, wd:Q6256, wd:Q3336843, wd:Q7275, wd:Q1520223))")


def people(prop):
    """Current holders of an office: preferred-rank statements if any, else the most recent start date."""
    q = f"""SELECT ?code ?pl ?rank ?start WHERE {{ {base}
      ?c p:{prop} ?st . ?st ps:{prop} ?p . FILTER NOT EXISTS {{ ?st pq:P582 ?end }}
      ?st wikibase:rank ?rank . FILTER(?rank != wikibase:DeprecatedRank) OPTIONAL {{ ?st pq:P580 ?start }}
      ?p rdfs:label ?pl FILTER(lang(?pl)="en") }}"""
    cand = {}
    for r in sparql(q):
        c, n = r["code"]["value"], r["pl"]["value"]
        key = (r.get("start", {}).get("value", ""), r["rank"]["value"].endswith("PreferredRank"))
        cand.setdefault(c, {})[n] = max(cand.get(c, {}).get(n, ("", False)), key)
    out = {}
    for c, ppl in cand.items():
        pref = [n for n, (_, p) in ppl.items() if p]
        if not pref:
            latest = max(s for s, _ in ppl.values())
            pref = [n for n, (s, _) in ppl.items() if s == latest]
        out[c] = sorted(pref)
    return out


print("Wikidata: heads of state…")
hos = people("P35")
print("Wikidata: heads of government…")
hog = people("P6")
print("Wikidata: currencies…")
cur = {}
for r in sparql(f"""SELECT ?code ?ml ?iso WHERE {{ {base}
  ?c p:P38 ?st . ?st ps:P38 ?m . FILTER NOT EXISTS {{ ?st pq:P582 ?end }}
  ?st wikibase:rank ?rank . FILTER(?rank != wikibase:DeprecatedRank)
  ?m rdfs:label ?ml FILTER(lang(?ml)="en") OPTIONAL {{ ?m wdt:P498 ?iso }} }}"""):
    s = r["ml"]["value"] + (f' ({r["iso"]["value"]})' if "iso" in r else "")
    if s not in cur.setdefault(r["code"]["value"], []):
        cur[r["code"]["value"]].append(s)

print("World Bank: population and land area…")
def wb(ind):
    rows = get(f"https://api.worldbank.org/v2/country/all/indicator/{ind}?format=json&mrnev=1&per_page=1000")[1]
    return {r["countryiso3code"]: (r["value"], r["date"]) for r in rows if r["value"] is not None}
pop, land = wb("SP.POP.TOTL"), wb("AG.LND.TOTL.K2")

facts, missing = {}, []
for c in codes:
    f = {}
    if c in hos: f["hs"] = hos[c]
    if c in hog: f["hg"] = hog[c]
    if c in cur: f["cur"] = cur[c]
    if c in pop: f["pop"], f["popY"] = round(pop[c][0]), pop[c][1]
    if c in land: f["land"] = round(land[c][0], 2)
    missing += [(c, k) for k in ("pop", "land") if k not in f]
    facts[c] = f
(CACHE / "wikidata_worldbank.json").write_text(json.dumps(facts, ensure_ascii=False, indent=1))

print("Wikipedia: list of current heads of state and government…")
wp = get("https://en.wikipedia.org/w/api.php?action=parse&page=List_of_current_heads_of_state_and_government"
         "&prop=wikitext&format=json&formatversion=2")
(CACHE / "wikipedia_list.json").write_text(json.dumps(wp))

print("Done. Missing World Bank figures (expected: VAT):", missing)
