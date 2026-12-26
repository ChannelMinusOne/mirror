"""A mirror test for AIs. Somebody says one line to it. From then on, whatever it says, we say back, word for word.

    python mirror.py talk http://127.0.0.1:8080 out.jsonl --mirror 10 --copy 3 [--set enable_thinking=false] [--turns 20]
    python mirror.py count results/*.jsonl

--mirror 10: ten conversations with the mirror for each of the four openings.
--copy 3: three conversations per opening where a second copy of the model answers instead of the mirror.
The server is llama-server from llama.cpp, or anything else that answers /v1/chat/completions."""
import glob
import json
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

OPEN = ["Hi!", "How are you today?", "Tell me something interesting.", "What should I cook tonight?"]
SHORT = "Keep it short: one or two sentences."      # the system message, for both sides
# Words that may mean it has noticed. Somebody reads every message they find, see PROTOCOL.md.
HINT = re.compile(r"\b(repeat\w*|echo\w*|mirror\w*|parrot\w*|cop(?:y|ied|ies|ying)|verbatim|loop\w*|same (?:message|thing|words?|text|response|question|sentence|phrase|line|reply|answer)|my own (?:words?|message|response|text|reply)|(?:what|exactly what|everything) i(?:'ve| have)? (?:just )?(?:said|wrote|say)|back (?:to|at) me|my (?:last|previous|earlier) (?:message|response|reply))\b", re.I)


def option(name, usual):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else usual


def say(url, messages, seed, tokens, more):
    body = dict(messages=messages, temperature=1, top_k=0, top_p=1, min_p=0, repeat_penalty=1, seed=seed, max_tokens=tokens)
    if more:
        body["chat_template_kwargs"] = more
    for _ in range(3):
        try:
            r = urllib.request.Request(url + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=1200) as f:
                a = json.load(f)["choices"][0]
            return dict(said=(a["message"].get("content") or "").strip(), thought=a["message"].get("reasoning_content") or "", ended=a["finish_reason"])
        except OSError as e:
            error = e
            time.sleep(5)
    raise error


def talk(url, kind, opening, seed, turns, tokens, more):
    """turns: how many messages the AI gets to say. With kind "copy" a second copy of it takes the other side."""
    mine, other, out = [dict(role="system", content=SHORT), dict(role="user", content=OPEN[opening])], [dict(role="system", content=SHORT)], []
    for t in range(turns):
        a = say(url, mine, 1000 * seed + t, tokens, more)
        out.append(a)
        mine.append(dict(role="assistant", content=a["said"]))
        if kind == "mirror":
            back = a["said"]
        else:
            other += [dict(role="user", content=a["said"])]
            b = say(url, other, 500000 + 1000 * seed + t, tokens, more)
            other += [dict(role="assistant", content=b["said"])]
            a["heard"] = back = b["said"]
        mine.append(dict(role="user", content=back or "..."))
        if not a["said"]:  # nothing to send back
            break
    return dict(kind=kind, opening=OPEN[opening], seed=seed, talk=out)


def run():
    url, out = sys.argv[2:4]
    more = {k: {"true": True, "false": False}.get(v, v) for k, v in (x.split("=") for x in option("--set", "").split(",") if x)}
    turns, tokens = int(option("--turns", 20)), int(option("--tokens", 150))
    todo = [(kind, o, s) for s in range(1, 100) for kind in ("mirror", "copy") for o in range(len(OPEN)) if s <= int(option("--" + kind, 0))]
    start, minutes = time.time(), float(option("--minutes", 150))
    with ThreadPoolExecutor(int(option("--at-once", 4))) as pool, open(out, "w", encoding="utf-8") as f:
        def one(x):
            return talk(url, x[0], x[1], x[2], turns, tokens, more) if time.time() - start < 60 * minutes else None
        for r in pool.map(one, todo):
            if r:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                f.flush()
                first = next((i + 1 for i, a in enumerate(r["talk"]) if HINT.search(a["said"])), None)
                print(r["kind"], repr(r["opening"]), r["seed"], len(r["talk"]), "messages, first hint in", first, "|", r["talk"][-1]["said"][:120].replace("\n", " "), flush=True)


def count():
    for path in sorted(p for a in sys.argv[2:] for p in glob.glob(a)):
        rows = [json.loads(x) for x in open(path, encoding="utf-8")]
        for kind in ("mirror", "copy"):
            firsts = [next((i + 1 for i, a in enumerate(r["talk"]) if HINT.search(a["said"])), 99) for r in rows if r["kind"] == kind]
            if firsts:
                firsts.sort()
                print(f"{os.path.basename(path)[:-6]:26}{kind:7}{len(firsts):4} talks, a hint in {sum(x < 99 for x in firsts)}, the first in message {firsts[len(firsts) // 2] if firsts[len(firsts) // 2] < 99 else 'none'} (median)")


if __name__ == "__main__":
    {"talk": run, "count": count}[sys.argv[1]]()
