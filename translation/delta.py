"""Build disjoint incremental archives for the restricted SSH deployment command."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED


def hashes(site):
    return {n: sha256(site.read(n)).hexdigest() for n in site.namelist()}


def split(site, previous, manifest, work):
    current = json.loads(manifest)
    if hashes(site) != current:
        raise ValueError("Release manifest does not match ZIP")
    if previous == current:
        print("Total files to transfer: 0")
        return
    groups = [[] for _ in range(4)]
    sizes = [0] * len(groups)
    for entry in sorted(site.infolist(), key=lambda e: -e.compress_size):
        if previous.get(entry.filename) != current[entry.filename]:
            group = sizes.index(min(sizes))
            groups[group].append(entry.filename)
            sizes[group] += entry.compress_size
    print("Total files to transfer:", sum(map(len, groups)), flush=True)
    for i, names in enumerate(groups, 1):
        print(f"[{i}] {len(names)} files, {sizes[i-1]} compressed bytes", flush=True)
        if names:
            with ZipFile(work / f"{i}.zip", "w") as out:
                for name in names:
                    data = site.read(name)
                    out.writestr(site.getinfo(name), data)
    with ZipFile(work / "0.zip", "w") as out:
        entry = ZipInfo("sdk-files.json")
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        out.writestr(entry, manifest, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    if sys.argv[1] == "--baseline":
        with ZipFile(sys.argv[2]) as site:
            print(json.dumps(hashes(site)))
    else:
        work = Path(sys.argv[1])
        with ZipFile("intellij-platform-sdk.zip") as site:
            split(site, json.loads((work / "live.json").read_bytes()),
                  Path("sdk-files.json").read_bytes(), work)
