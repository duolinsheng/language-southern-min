"""Example only. Run in the extracted v1 directory with Python 3.9+."""
import hashlib
import json
from collections import Counter
from contextlib import ExitStack
from pathlib import Path

def partition(episode):
    bucket = int(hashlib.sha256(episode.encode("utf-8")).hexdigest()[:8], 16) % 100
    return "train" if bucket < 80 else "dev" if bucket < 90 else "test"

def main():
    counts, frames = Counter(), Counter()
    with ExitStack() as stack:
        source = stack.enter_context(open("segments.jsonl", encoding="utf-8"))
        out = Path("example_split")
        out.mkdir(exist_ok=False)
        files = {k: stack.enter_context((out / (k + ".jsonl")).open("x", encoding="utf-8"))
                 for k in ("train", "dev", "test")}
        for line in source:
            r = json.loads(line)
            k = partition(r["episode_id"])
            sample = {i: r[i] for i in ("id", "audio", "episode_id")}
            if k == "train":
                sample["mandarin_subtitle"] = r["text"]
            files[k].write(json.dumps(sample, ensure_ascii=False) + "\n")
            counts[k] += 1
            frames[k] += r["frames"]
    for k in files:
        print(k, counts[k], round(frames[k] / 16000 / 3600, 2), "hours")

if __name__ == "__main__":
    main()

