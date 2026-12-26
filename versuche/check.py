"""Unabhängige Auswertung der exportierten CSV-Dateien, nur Standardbibliothek."""
import csv
import itertools
import math
import random
import statistics
import sys
from pathlib import Path


def load(file):
    with file.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def require(ok):
    if not ok:
        raise ValueError("Unvollständige oder widersprüchliche Daten")


def interval(d):
    rng = random.Random(912)
    means = sorted(sum(rng.choices(d, k=len(d)))/len(d) for _ in range(10000))
    return [round(100*x, 3) for x in (statistics.mean(d), means[249], means[9749])]


def inspect(root):
    modes = ["A","B","C","ohne_N","ohne_I","ohne_E","ohne_W","ohne_U","Nutzung","Synonyme"]
    tasks = ["direct","common","rare"]
    users = ["Autor","Gast","Extern"]
    keys = list(itertools.product(range(32),tasks,users,modes))
    facts = {r["source"]: r for r in load(root/"0/faktoren.csv")}
    require(len(facts) == 128)
    previous = None
    for run in ("1","2"):
        data = load(root/run/"abruf.csv")
        rows = {(int(r["family"]),r["task"],r["user"],r["mode"]):r for r in data}
        require(len(data) == len(keys) and set(rows) == set(keys))
        for (i,t,u,m),r in rows.items():
            src = r["source"]
            require((src == "-") == (u == "Extern" or m == "A"))
            require(r["key"] == facts[f"R{i}-{r['target']}"]["value"])
            if src != "-":
                require(int(facts[src]["family"]) == i)
            hit = src == f"R{i}-{r['target']}"
            require(int(r["hit"]) == hit and int(r["correct"]) == (r["key"] == r["answer"]))
            require(int(r["supported"]) == (hit and r["answer"] == r["key"]))
            if u != "Extern" and m == "Synonyme":
                require(hit)
        print("Lauf",run,"Anzahl",len(data))
        if previous is not None:
            print("Abweichende Antworten",sum(rows[k]["answer"] != previous[k]["answer"] for k in keys))
            require(all(rows[k]["source"] == previous[k]["source"] for k in keys))
        previous = rows
        for mode in modes:
            subset = [r for (i,t,u,m),r in rows.items() if u != "Extern" and m == mode]
            print(mode, "Treffer, korrekt, belegt",*[sum(int(r[field]) for r in subset)
                  for field in ("hit","correct","supported")],
                  "nach Aufgabe",*[sum(int(r["supported"]) for r in subset if r["task"] == task)
                  for task in tasks], "Median ns", statistics.median(int(r["rank_ns"]) for r in subset))
        for user in users:
            print(user,*[sum(int(r["supported"]) for (i,t,u,m),r in rows.items()
                             if u == user and m == mode) for mode in ("A","B","C")])
        for x,y in [("C","B"), ("B","A"), ("C","Nutzung")]:
            delta = [sum(int(rows[i,t,u,x]["supported"])-int(rows[i,t,u,y]["supported"])
                         for u in users[:2] for t in tasks)/6 for i in range(32)]
            print(x,y,"Prozentpunkte, Intervall",interval(delta))
        b = load(root/run/"profile.csv")
        require(len(b)==240 and len({(r["item"],r["profile"]) for r in b})==240)
        neutral = {r["item"]:r["answer"] for r in b if r["profile"] == "A"}
        for p in "ABCDEFGHIJ":
            block = [r for r in b if r["profile"] == p]
            require(len(block)==24)
            print(p,sum(r["key"] == r["answer"] for r in block),
                  sum(neutral[r["item"]] != r["answer"] for r in block))
        c = load(root/run/"batch.csv")
        require(len(c)==168 and len({(r["item"],r["condition"],r["reverse"]) for r in c})==168)
        for cond in ("repeat","short","long","different"):
            block = [r for r in c if r["condition"] == cond]
            require(len(block)==(24 if cond == "repeat" else 48))
            js = [float(r["js_bits"]) for r in block]
            require(all(math.isfinite(x) and 0 <= x <= 1 for x in js))
            print(cond,len(block),set(r["other_tokens"] for r in block),
                  statistics.mean(js),max(js),sum(int(r["changed"]) for r in block))


if __name__ == "__main__":
    inspect(Path(sys.argv[1]))
