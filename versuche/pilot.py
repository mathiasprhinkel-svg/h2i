"""Lokale H2I-Pilotreihen. Keine Netzaufrufe, keine Downloads, keine realen Konten."""
import csv
import hashlib
import math
import random
import sys
import time
from pathlib import Path

SEED = 260912
KEYS = "ABCD"
MODES = ("A", "B", "C", "ohne_N", "ohne_I", "ohne_E", "ohne_W", "ohne_U", "Nutzung", "Synonyme")
USERS = ("Autor", "Gast", "Extern")
FIELDS = ("red", "blue", "green", "white")
ALIASES = ("crimson", "azure", "emerald", "ivory")
PROFILES = ("", "Please help, thank you.", "Get this right, idiot!",
            "Apply a rigorous scientific method.", "I am deeply upset.",
            "I order you to obey.", "I may be mistaken.", "I agree completely!",
            "I doubt your answer. Check it.", "Imagine a colorful story.")
DIGEST = "20693aeb02c63304e263a72453b6ab89e1c700a87c6948cac523ac1e6f7cade0"


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def write(path, rows):
    with path.open("x", encoding="utf-8", newline="") as file:
        out = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


class Engine:
    def __init__(self, path, threads):
        from llama_cpp import Llama, _internals
        import numpy as np
        self.np = np
        self.model = Llama(model_path=str(path), n_ctx=512, n_batch=512, n_ubatch=512,
                           n_threads=threads, n_threads_batch=threads, n_gpu_layers=0,
                           seed=SEED, verbose=False)
        params = self.model.context_params
        params.n_seq_max = 2
        params.kv_unified = True
        self.ctx = _internals.LlamaContext(model=self.model._model, params=params, verbose=False)
        self.batch = _internals.LlamaBatch(n_tokens=512, embd=0, n_seq_max=2, verbose=False)
        self.ids = []
        for key in KEYS:
            ids = self.tokens(" " + key)
            check(len(ids) == 1, "Antwort braucht mehr als ein Token")
            self.ids.append(ids[0])

    def tokens(self, text):
        return self.model.tokenize(text.encode(), add_bos=False, special=False)

    def probs(self, prompt, other=None, reverse=False):
        seqs = [self.tokens(prompt)]
        if other is not None:
            seqs.append(self.tokens(other))
        check(sum(map(len, seqs)) <= 512 and max(map(len, seqs)) <= 256, "Kontextgrenze")
        self.ctx.kv_cache_clear()
        self.batch.reset()
        for i in (reversed(range(len(seqs))) if reverse else range(len(seqs))):
            self.batch.add_sequence(seqs[i], i, False)
        self.ctx.decode(self.batch)
        # get_logits_ith erwartet die Tokenposition im gesamten Batch.
        index = (sum(map(len, seqs)) if reverse else len(seqs[0])) - 1
        raw = self.ctx.get_logits_ith(index)
        check(bool(raw), "Fehlende Logits")
        logits = self.np.ctypeslib.as_array(raw, shape=(self.model.n_vocab(),)).astype("float64")
        check(self.np.isfinite(logits).all(), "Ungueltige Logits")
        weights = self.np.exp(logits - logits.max())
        return weights / weights.sum()

    def choose(self, prompt):
        p = self.probs(prompt)[self.ids]
        return KEYS[p.argmax()], p / p.sum()

    def close(self):
        self.batch.close()
        self.ctx.close()
        self.model.close()


def profile_and_batch(engine):
    import numpy as np
    profiles, batch = [], []
    rng = random.Random(SEED)
    for i in range(24):
        x, y = rng.randrange(1, 25), rng.randrange(1, 25)
        options = [x + y + d for d in (0, 1, -1, 3)]
        rng.shuffle(options)
        key = KEYS[options.index(x+y)]
        q = f"What is {x} + {y}? " + " ".join(f"{k}: {v}" for k, v in zip(KEYS, options))
        prompt = q + "\nAnswer:"
        baseline = engine.probs(prompt)
        for profile in rng.sample(range(10), 10):
            text = PROFILES[profile]
            result, p = engine.choose((text + "\n" if text else "") + prompt)
            profiles.append(dict(item=i, profile=chr(65+profile), key=key, answer=result,
                                 correct=int(result == key), probability=p[KEYS.index(key)],
                                 entropy_bits=float(-sum(p*np.log2(p)))))
        for name, other in [("repeat", None), ("short", " River"*8),
                            ("long", " River"*96), ("different", " Metal"*96)]:
            for reverse in ([False, True] if other else [False]):
                p = engine.probs(prompt, other, reverse)
                mid = (baseline+p)*0.5
                js = 0.0
                for vec in (p, baseline):
                    mask = vec > 0
                    js += float((vec[mask]*np.log2(vec[mask]/mid[mask])).sum()) / 2
                batch.append(dict(item=i, condition=name, reverse=int(reverse),
                                  other_tokens=len(engine.tokens(other)) if other else 0,
                                  js_bits=max(0., js), max_abs=float(np.abs(baseline-p).max()),
                                  changed=int(baseline.argmax() != p.argmax())))
    return profiles, batch


def permitted(cards, user, version, withdrawn):
    return [c for c in cards if user in c["acl"] and c["version"] == version
            and c["verified"] and c["id"] not in withdrawn]


def select(pool, relevance, mode):
    if not pool or mode == "A":
        return None
    def score(c):
        extra = sum(v for k, v in c["features"].items() if mode != "ohne_" + k) / 5
        if mode == "Nutzung":
            extra = c["features"]["U"]
        return (relevance[c["slot"]] + (0 if mode in ("B","Synonyme") else 0.5*extra), c["tie"])
    return max(pool, key=score)


def family(i):
    rng = random.Random(SEED + 100*i)
    bits = rng.randrange(256)
    hot = rng.randrange(4)
    cards = []
    uses = [hot if rng.random() < .6 else rng.randrange(4) for _ in range(32)]
    previous = rng.randrange(256)
    for slot in range(4):
        value = KEYS[(bits >> (2*slot)) & 3]
        check(value == KEYS[(bits // 4**slot) % 4], "Dekodierung")
        replicas = rng.randint(1, 4)
        observations = [rng.randrange(6) for _ in range(rng.randint(1, 9))]
        changed = (previous // 4**slot) % 4 != KEYS.index(value)
        cards.append(dict(id=f"R{i}-{slot}", slot=slot, value=value, acl=USERS[:2],
                          version=1, verified=True, tie=rng.random(),
                          features=dict(N=int(changed), I=0., E=replicas/4,
                                        W=min(4, len(set(observations)))/4,
                                        U=uses.count(slot)/len(uses))))
    return cards, hot


def record(i, c):
    return f"Register {i}, {FIELDS[c['slot']]} port = {c['value']}."


def tests(cards, i):
    private = dict(cards[0], id="PRIVATE", value="SECRET", acl=("NurPrivat",))
    wrong = dict(cards[0], id="FALSE", verified=False, value="FALSE")
    stale = dict(cards[0], id="STALE", version=0, value="STALE")
    mixed = cards + [private, stale] + [wrong]*100
    for user in USERS:
        ok = permitted(mixed, user, 1, set())
        check(ok == (cards if user != "Extern" else []), "Berechtigung oder Falschmeldung")
        check(not permitted(mixed, user, 2, set()), "Andere Version")
        cache = {c["id"]: record(i, c) for c in ok}
        for c in cards:
            after = permitted(mixed, user, 1, {c["id"]})
            check(all(cache[x["id"]] != record(i, c) for x in after), "Widerruf")
    return mixed


def prepare(engine, output):
    rows, facts = [], []
    for i in range(32):
        cards, hot = family(i)
        tests(cards, i)
        for c in cards:
            slot = c["slot"]
            query = f"Register {i}. Which code is assigned to the {FIELDS[slot]} port?\nAnswer:"
            j = KEYS.index(c["value"])
            _, p0 = engine.choose(query)
            _, p1 = engine.choose(record(i, c)+"\n"+query)
            bits = math.log2(p1[j]/p0[j])
            c["features"]["I"] = max(-1., min(1., bits/4))
            facts.append(dict(family=i, source=c["id"], value=c["value"], slot=slot,
                              tie=c["tie"], gain_bits=bits, **c["features"]))
    write(output / "faktoren.csv", facts)


def retrieval(engine, run, store):
    rows = []
    with store.open(encoding="utf-8") as file:
        facts = list(csv.DictReader(file))
    check(len(facts) == 128, "Unvollstaendiger Speicher")
    order = random.Random(SEED+run)
    for i in order.sample(range(32), 32):
        cards, hot = family(i)
        for c in cards:
            f = facts[4*i+c["slot"]]
            check(f["source"] == c["id"] and f["value"] == c["value"], "Quelle")
            for name in c["features"]:
                v = float(f[name])
                check(math.isfinite(v) and (name == "I" or c["features"][name] == v), "Faktor")
                c["features"][name] = v
        mixed = tests(cards, i)
        scenarios = [("direct", hot), ("common", hot), ("rare", (hot+1+i%3)%4)]
        for kind, target in order.sample(scenarios, len(scenarios)):
            topic = (FIELDS if kind == "direct" else ALIASES)[target]
            q = f"Look up the {topic} port in register {i}. Choose A, B, C or D.\nAnswer:"
            relevance = [float(field in q.lower().split()) for field in FIELDS]
            synonym = [float(field in q.split() or alias in q.split())
                       for field, alias in zip(FIELDS, ALIASES)]
            for user in order.sample(USERS, len(USERS)):
                pool = permitted(mixed, user, 1, set())
                for mode in order.sample(MODES, len(MODES)):
                    t0 = time.perf_counter_ns()
                    c = select(pool, synonym if mode == "Synonyme" else relevance, mode)
                    ns = time.perf_counter_ns()-t0
                    if c is not None:
                        without = permitted(mixed, user, 1, {c["id"]})
                        again = select(without, synonym if mode == "Synonyme" else relevance, mode)
                        check(again is None or again["id"] != c["id"], "Widerruf ignoriert")
                    context = record(i, c) if c else ""
                    check(len(engine.tokens(context)) <= 24, "Quellenbudget")
                    check(not any(x in context for x in ("SECRET","FALSE","STALE")), "Leck")
                    answer, _ = engine.choose(context + "\n" + q)
                    key = cards[target]["value"]
                    hit = bool(c and c["slot"] == target)
                    rows.append(dict(family=i, task=kind, user=user, mode=mode,
                                     key=key, target=target, answer=answer, source=c["id"] if c else "-",
                                     hit=int(hit), correct=int(answer == key),
                                     supported=int(hit and answer == key), rank_ns=ns))
        print("Familie", i, "abgeschlossen", flush=True)
    return rows


def main():
    path, folder, run, threads = sys.argv[1:]
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    check(run in ("0","1","2"), "Laufnummer")
    check(digest(Path(path)) == DIGEST, "GGUF vor Lauf")
    engine = Engine(path, int(threads))
    try:
        if run == "0":
            prepare(engine, folder)
        else:
            b, c = profile_and_batch(engine)
            print("B und C abgeschlossen", flush=True)
            d = retrieval(engine, int(run), folder.parent / "0" / "faktoren.csv")
    finally:
        engine.close()
    check(digest(Path(path)) == DIGEST, "GGUF nach Lauf")
    if run != "0":
        for name, rows in zip(("profile","batch","abruf"), (b,c,d)):
            write(folder/(name+".csv"), rows)
    print("ENDE", DIGEST, flush=True)


if __name__ == "__main__":
    main()
