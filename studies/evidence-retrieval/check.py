"""Offline audit of the published labels, ID sets, queries and search rankings."""
import csv
import json
import re
import unicodedata
from collections import Counter
from hashlib import sha256
from math import log
from pathlib import Path

folder = Path(__file__).resolve().parent
def read_csv(filename):
    with (folder / filename).open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))

def check(condition, label):
    if not condition:
        raise ValueError(label)

cases = json.loads((folder / "cases.json").read_text(encoding="utf8"))
index = {x["id"]: x for x in cases}
check(len(index) == len(cases) == 30, "case count")
check(Counter(x["gold"] for x in cases) == dict(S=10, I=10, C=10), "balance")
check(Counter(x["lang"] for x in cases) == {"pt-BR":15, "en":15}, "languages")
decisions = read_csv("decisions.csv")
models = ["gpt-6.3-astra", "gpt-6.2-sol"]
conditions = {(i, m, o) for i in index for m in models for o in ["F","R"]}
predictions = {}
outcomes = Counter()
for row in decisions:
    i, m, o = row["case"], row["model"], row["order"]
    conditions.remove((i,m,o))
    refs = set(row["evidence"].split())
    check(refs and refs <= set(index[i]["docs"]), "unknown ID")
    y = row["label"]
    predictions[i,m,o] = (y, sorted(refs))
    label_match = y == index[i]["gold"]
    sets = [set(z) for z in index[i]["acceptable"]]
    outcomes["label"] += label_match
    outcomes["complete"] += any(s <= refs for s in sets)
    outcomes["joint"] += label_match and refs in sets
    if refs not in sets:
        print("Review:", i, m, o, sorted(refs))
check(not conditions, "missing condition")
print("Full packets:", dict(outcomes))
pairs = [(predictions[i,m,"F"], predictions[i,m,"R"]) for i in index for m in models]
print("Changed labels / evidence sets:", *(sum(a[j]!=b[j] for a,b in pairs) for j in (0,1)))

# Lexical retrieval on the 48 Portuguese text snippets. Keys are never search terms.
stop = set("a o em para de os da as por uma na no do um ao com pela e dos das ou que foi se ate nas nos pelo sobre após ainda deve".split())
def words(text):
    ascii_text = unicodedata.normalize("NFD",text.lower()).encode("ascii","ignore").decode()
    return [w for w in re.findall("[a-z0-9]+", ascii_text) if w not in stop]

pool = {i+"-"+d: words(v) for i,x in index.items() if i.startswith("P") for d,v in x["docs"].items()}
n = len(pool)
check(n == 48, "corpus size")
avg = sum(map(len,pool.values()))/n
df = Counter(token for tokens in pool.values() for token in set(tokens))

def tiebreak(k):
    return sha256(k.encode()).hexdigest()

def ranking(text):
    query = sorted(set(words(text)))
    def score(key):
        terms = Counter(pool[key])
        norm = 1.2*(0.25+0.75*len(pool[key])/avg)
        return sum(log(1+(n-df[w]+0.5)/(df[w]+0.5))*terms[w]*2.2/(terms[w]+norm) for w in query)
    return sorted(pool, key=lambda k:(-score(k),tiebreak(k)))

queries = json.loads((folder/"queries.json").read_text(encoding="utf8"))
check(set(queries) == {k for k in index if k.startswith("P")}, "queries")
coverage = {}
for i, row in queries.items():
    a = ranking(index[i]["claim"])
    b = ranking(row["query"])
    fused = sorted(pool,key=lambda k:(-1/(11+a.index(k))-1/(11+b.index(k)),tiebreak(k)))
    for arm, ids in (("base",a[:4]), ("expanded",fused[:4])):
        check(ids == row[arm], "ranking drift in "+i)
        coverage[i,arm] = any({i+"-"+j for j in s} <= set(ids) for s in index[i]["acceptable"])
for arm in ["base","expanded"]:
    print("Complete retrieval",arm,sum(coverage[i,arm] for i in queries),"/",len(queries))
rows = read_csv("limited.csv")
expected = {(i,m,t) for i in queries for m in models for t in ("base","expanded")}
for r in rows:
    expected.remove((r["case"],r["model"],r["arm"]))
check(not expected,"missing limited result")
for arm in ["base","expanded"]:
    group = [r for r in rows if r["arm"] == arm]
    same = sum(r["label"]==index[r["case"]]["gold"] for r in group)
    missing = [r for r in group if not coverage[r["case"],arm]]
    print("Agreement with full-case label",arm,same,"/",len(group))
    print("Insufficient when set incomplete",sum(r["label"]=="I" for r in missing),"/",len(missing))
