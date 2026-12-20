"""Place one part of a WebLLM model in this repo.

A GitHub Pages site holds about 1 GB, so a larger model is spread over
several repos: brentryan/models is part 1, brentryan/models-2 is part 2,
and so on. Part 1 holds the config, the tokenizer and the weight index.
The index is rewritten so weight files in later parts are listed by their
full address, which WebLLM follows.

usage: place_part.py <downloaded model dir> <model name> <part number>
"""
import json
import re
import shutil
import sys
from pathlib import Path

PART_LIMIT = 935 * 1000 * 1000
INDEXES = ("tensor-cache.json", "ndarray-cache.json")

src, name, part = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])


def shard_number(path: Path) -> int:
    return int(re.search(r"(\d+)", path.stem).group(1))


shards = sorted(src.glob("params_shard_*.bin"), key=shard_number)
parts: list[list[Path]] = [[]]
used = 0
for shard in shards:
    size = shard.stat().st_size
    if parts[-1] and used + size > PART_LIMIT:
        parts.append([])
        used = 0
    parts[-1].append(shard)
    used += size

index = json.loads((src / INDEXES[0]).read_text())
for record in index["records"]:
    if record["nbytes"] > 95_000_000:
        tensors = [(t["name"], t["nbytes"], t["dtype"], t["shape"]) for t in record["records"]]
        print(f"large weight file {record['dataPath']}: {record['nbytes']} bytes, format {record['format']}, tensors {tensors}")

for i, files in enumerate(parts, 1):
    print(f"part {i}: {len(files)} weight files, {sum(f.stat().st_size for f in files) / 1e6:.0f} MB")
if part > len(parts):
    sys.exit(f"model has {len(parts)} parts, there is no part {part}")

dest = Path(name) / "resolve" / "main"
shutil.rmtree(name, ignore_errors=True)
dest.mkdir(parents=True)
for shard in parts[part - 1]:
    shutil.copy(shard, dest / shard.name)

if part == 1:
    elsewhere = {
        shard.name: f"https://brentryan.com/models-{i}/{name}/resolve/main/{shard.name}"
        for i, files in enumerate(parts[1:], 2)
        for shard in files
    }
    for item in src.iterdir():
        if item.is_file() and not item.name.startswith("params_shard_") and item.name not in INDEXES:
            shutil.copy(item, dest / item.name)
    for index in INDEXES:
        if not (src / index).exists():
            continue
        data = json.loads((src / index).read_text())
        for record in data["records"]:
            record["dataPath"] = elsewhere.get(record["dataPath"], record["dataPath"])
        (dest / index).write_text(json.dumps(data))
    print(f"{len(elsewhere)} weight files listed at other parts")
