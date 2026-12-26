"""The talks for the page: python page.py > talks.json, and with "count" the table in the README.

noticed.json says in which message of which talk we think it noticed the mirror, and quotes it. The rest is counting."""
import glob
import json
import os
import sys

LEFT_OUT = {"lfm2.5-24b"}       # its messages come out empty after one to six turns
FIRST = ["gemma-4-26b", "qwen3.5-9b", "llama-3.1-8b", "mistral-small-3.2-24b"]      # the four in the picture

with open("models.json", encoding="utf-8") as f:
    NAMES = {m["file"]: m["name"] for m in json.load(f)}
with open("noticed.json", encoding="utf-8") as f:
    NOTICED = json.load(f)


def talks():
    """model -> its talks with the mirror, both runs. A talk of the second run that is the same as one in the first until after the moment it notices is left out: it would count twice."""
    out = {}
    for path in sorted(glob.glob("results/first/*.jsonl")) + sorted(glob.glob("results/second/*.jsonl")):
        run, model = os.path.basename(os.path.dirname(path)), os.path.basename(path)[:-6]
        if model in LEFT_OUT:
            continue
        with open(path, encoding="utf-8") as f:
            for r in map(json.loads, f):
                if r["kind"] != "mirror":
                    continue
                said = [a["said"].strip() for a in r["talk"]]
                seen = NOTICED.get(f"{run}/{model}", {}).get(f"{r['opening']}/{r['seed']}")
                if seen:
                    assert seen[1] in said[seen[0] - 1], (path, seen)
                if seen and any(t["hi"] == r["opening"] and t["said"][:seen[0]] == said[:seen[0]] for t in out.get(model, [])):
                    continue
                out.setdefault(model, []).append(dict(hi=r["opening"], said=said, seen=seen[0] if seen else 0))
    return {m: out[m] for m in FIRST + sorted(m for m in out if m not in FIRST)}


if __name__ == "__main__":
    all_ = talks()
    if "count" in sys.argv:
        for m, t in sorted(all_.items(), key=lambda x: -sum(bool(a["seen"]) for a in x[1]) / len(x[1])):
            print(f"| {NAMES[m]} | {sum(bool(a['seen']) for a in t)} of {len(t)} | {', '.join(str(a['seen']) for a in t if a['seen'])} |")
        n = [a["seen"] for t in all_.values() for a in t]
        print(sum(map(bool, n)), "of", len(n))
    else:
        json.dump({NAMES[m]: t for m, t in all_.items()}, sys.stdout, ensure_ascii=False, separators=(",", ":"))
