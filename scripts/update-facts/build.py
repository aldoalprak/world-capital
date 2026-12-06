"""Step 2: merge the cached sources and overrides.py into the facts table shown in the page.

Without --write it only prints a review report:
  1. leaders that differ from what index.html shows now
  2. countries where Wikipedia and Wikidata name different people (worth a look)
  3. what the sources now say for each country frozen in overrides.LEADERS
With --write it also replaces the `const F=` data line and the "as of" date in index.html.

Usage:  python3 scripts/update-facts/build.py [--write]
"""
import datetime, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = HERE / "cache"
sys.path.insert(0, str(HERE))
import overrides as ov  # noqa: E402

INDEX = ROOT / "index.html"
html = INDEX.read_text()
names = {m.group(1): m.group(2) for m in re.finditer(r'"i":"([A-Z]{3})","n":"\d+","c":"([^"]+)"', html)}
wd = json.loads((CACHE / "wikidata_worldbank.json").read_text())
wikitext = json.loads((CACHE / "wikipedia_list.json").read_text())["parse"]["wikitext"]

# country names in the page that Wikipedia's list spells differently
ALIAS = {"Côte d'Ivoire": "Ivory Coast", "Czechia": "Czech Republic", "Netherlands": "Kingdom of the Netherlands",
         "Micronesia": "Federated States of Micronesia", "Georgia": "Georgia (country)", "Cabo Verde": "Cape Verde",
         "East Timor": "Timor-Leste", "The Gambia": "Gambia", "The Bahamas": "Bahamas", "State of Palestine": "Palestine",
         "Türkiye": "Turkey", "DR Congo": "Democratic Republic of the Congo", "Congo": "Republic of the Congo"}


# ---- Wikipedia table parsing -------------------------------------------------------------
def strip_efn(s):
    """Remove {{efn ...}} footnotes, which can contain nested templates."""
    while (i := s.find("{{efn")) >= 0:
        depth, j = 0, i
        while j < len(s):
            if s.startswith("{{", j): depth += 1; j += 2; continue
            if s.startswith("}}", j):
                depth -= 1; j += 2
                if depth == 0: break
                continue
            j += 1
        s = s[:i] + s[j:]
    return s


def entry(cell):
    """'[[President of X|President]] – [[Name]]' -> {'title': 'President', 'names': ['Name']}"""
    c = strip_efn(cell)
    c = re.sub(r"\{\{(success|operational)\s*\|", "", c)
    c = re.sub(r"(align=\w+|colspan=\d+|rowspan=\d+)\s*\|?", "", c)
    c = re.sub(r"<ref.*?(/>|</ref>)", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c).replace("}}", "").replace("''", "").strip(" |")
    if " – " not in c:
        return {"title": c.strip(), "names": []}
    title, rest = c.split(" – ", 1)
    return {"title": title.strip(), "names": [n.strip() for n in re.split(r",? and |, ", rest) if n.strip()]}


def parse_wikipedia(t):
    out = {}
    for chunk in t.split('!scope="row"')[1:]:
        m = re.search(r"\{\{flag\|([^}|]+)", chunk)
        if not m: continue
        rec = {"hs": None, "hg": None}
        first = chunk.split("\n|-")[0]
        cells = [l for l in first.split("\n") if l.startswith("|") and not l.startswith(("|-", "|}"))]
        cells = [c for c in cells if "{{small" not in c and "Collapsible" not in c]
        if len(cells) == 1 and "colspan=2" in cells[0]:
            rec["hs"] = rec["hg"] = entry(cells[0])
        elif cells:
            rec["hs"] = entry(cells[0])
            if len(cells) > 1: rec["hg"] = entry(cells[1])
        out.setdefault(m.group(1).strip(), rec)  # first row wins: later rows are disputed territories
    return out


wp = parse_wikipedia(wikitext)


def leaders_from_wikipedia(r):
    """Return [[title, name], ...] or None if the row did not parse cleanly."""
    hs, hg = r["hs"], r["hg"]
    if not hs or not hs["names"]: return None
    L = [[hs["title"], " & ".join(hs["names"])]]
    if hg and hg is not hs and hg["names"]:
        if hg["names"] == hs["names"]: L = [[f'{hs["title"]} and {hg["title"]}', L[0][1]]]
        else: L.append([hg["title"], " & ".join(hg["names"])])
    if any(not t or "=" in t or "|" in n or "-->" in n for t, n in L): return None
    return L


# ---- merge -------------------------------------------------------------------------------
out, unparsed, disagree, frozen = {}, [], [], []
for code, name in names.items():
    row = wp.get(ALIAS.get(name, name))
    from_wp = leaders_from_wikipedia(row) if row else None
    f = wd[code]
    wd_people = set(f.get("hs", []) + f.get("hg", []))
    if code in ov.LEADERS:
        L = ov.LEADERS[code]
        frozen.append((code, L, from_wp, wd_people))
    elif from_wp:
        L = from_wp
        # same person if they share a name word (ignores spelling variants such as "Nicos"/"Nikos Christodoulides")
        words = lambda s: {w for w in re.findall(r"\w+", s.lower()) if len(w) >= 3}
        wp_people = [p for _, n in L for p in n.split(" & ")]
        if wd_people and any(not any(words(p) & words(q) for q in wd_people) for p in wp_people):
            disagree.append((code, L, wd_people))
    else:
        unparsed.append(code); continue

    cur = ov.CURRENCY.get(code) or [c for c in f.get("cur", []) if re.search(r"\([A-Z]{3}\)$", c)]
    e = {"L": L, "C": [c[0].upper() + c[1:] for c in cur]}
    if code in ov.NOTE: e["N"] = ov.NOTE[code]
    fig = ov.EXTRA_FIGURES.get(code, f)
    if "pop" not in fig or "land" not in fig:
        unparsed.append(code); continue
    e.update(P=fig["pop"], A=fig["land"], Y=fig["popY"])
    if code in ov.EXTRA_SOURCE: e["S"] = ov.EXTRA_SOURCE[code]
    if not e["C"]:
        unparsed.append(code); continue
    out[code] = e

# ---- report ------------------------------------------------------------------------------
show = lambda L: " | ".join(f"{t}: {n}" for t, n in L)
m = re.search(r"^const F=(.*);$", html, re.M)
old = json.loads(m.group(1)) if m else {}

print("== 1. Leaders that change compared with index.html ==")
changed = [(c, old[c]["L"], e["L"]) for c, e in out.items() if c in old and old[c]["L"] != e["L"]]
for c, a, b in changed: print(f"{c}  {show(a)}\n  -> {show(b)}")
print(f"({len(changed)} changed)\n")

print("== 2. Wikipedia and Wikidata name different people (check these) ==")
for c, L, w in disagree: print(f"{c}  Wikipedia: {show(L)}   Wikidata: {', '.join(sorted(w))}")
print()

print("== 3. Frozen in overrides.LEADERS: what the sources say now ==")
for c, L, w_, d_ in frozen:
    print(f"{c}  override: {show(L)}\n     Wikipedia: {show(w_) if w_ else '(not parsed)'}   Wikidata: {', '.join(sorted(d_)) or '-'}")
print()

if unparsed:
    print("!! No usable data for:", ", ".join(unparsed))
    print("   Add them to overrides.py (LEADERS, CURRENCY or EXTRA_FIGURES) and run again.")
    sys.exit(1)

if "--write" in sys.argv:
    today = datetime.date.today()
    data = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
    new = re.sub(r"^const F=.*;$", lambda _: f"const F={data};", html, count=1, flags=re.M)
    new = re.sub(r'^const FACTS_ASOF=".*";$', f'const FACTS_ASOF="{today.day} {today:%B %Y}";', new, count=1, flags=re.M)
    INDEX.write_text(new)
    print(f"Wrote {len(out)} countries to index.html (as of {today.day} {today:%B %Y}).")
else:
    print("Dry run. Re-run with --write to update index.html.")
