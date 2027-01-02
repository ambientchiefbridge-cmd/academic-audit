"""Independently verify the OSF Table 1 extract without running Stata.

Choose --online for two small HTTPS ranges, --local for saved ranges, or
--archive to read just those ranges from an existing copy of the archive.
This optional provenance check is separate from the offline replay.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import urllib.parse
import urllib.request
import zlib

BASE = Path(__file__).resolve().parent
PINS = json.loads((BASE / "source_snapshot.json").read_text(encoding="utf-8"))["extract_provenance"]
OSF = "https://osf.io/download/8xckg/"


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def verify(buf, row):
    check(len(buf) == row["bytes"], "Length mismatch in " + row["name"])
    check(hashlib.sha256(buf).hexdigest() == row["sha256"], "Digest mismatch in " + row["name"])
    return buf


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, message, headers, newurl):
        check(urllib.parse.urlsplit(newurl).scheme == "https", "Refusing an insecure redirect")
        target = super().redirect_request(req, fp, code, message, headers, newurl)
        if target and req.has_header("Range"):
            target.add_header("Range", req.get_header("Range"))
        return target


def block(row, args):
    url, n, name = row["url"], row["bytes"], row["name"]
    check(0 < n <= 200000 and url == OSF and name == Path(name).name, "Unexpected input")
    region = f"{row['offset']}-{row['last']}"
    check(region in ("3057783-3112660", "4656901-4749219"), "Unrecognized ZIP byte range")
    check(row["last"] - row["offset"] + 1 == n, "Unexpected size")
    if args.local is not None:
        return verify((args.local / name).read_bytes(), row)
    if args.archive is not None:
        with args.archive.open("rb") as f:
            f.seek(row["offset"])
            return verify(f.read(n), row)
    check(args.online, "Network access requires --online")
    headers = {"Accept-Encoding": "identity", "User-Agent": "AcademicAudit-Replication/1.0 (read-only research)",
               "Range": "bytes=" + region}
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.build_opener(SafeRedirect()).open(req, timeout=40) as r:
        check(r.status == 206 and r.headers.get("Content-Range") == "bytes " + region + "/867683781",
              "Server refused partial read, stopping before reading body")
        check(int(r.headers.get("Content-Length", n)) == n, "Unexpected response size")
        return verify(r.read(n), row)


def member(m, blocks):
    origin, data = blocks[m["block"]]
    i = m["offset"] - origin
    h = struct.unpack_from("<4s5H3L2H", data, i)
    check(h[0] == b"PK\x03\x04" and not h[2] & 1 and h[3] == 8, "Unexpected compressed member")
    i += 30
    check(data[i:i+h[9]].decode() == m["name"], "Member path mismatch")
    i += h[9] + h[10]
    inflater = zlib.decompressobj(-15)
    out = inflater.decompress(data[i:i+m["compressed"]], 120000)
    check(inflater.eof and ("%08x" % zlib.crc32(out) == m["crc32"]), "Unexpected CRC")
    return verify(out, m).decode("utf-8-sig").splitlines()


def records(files):
    # Encode formulas as dependencies, excluding third-party implementation text.
    do = files["code/cost_per_absence.do"]
    check("cost_per_absence.do" in files["code/01paper.do"][21], "Wrong table driver")
    data = files["tables/estimates/cost_per_absence.csv"]
    values = {}
    for line in data:
        key, value = line.split(",", 1)
        if "_effect_" in key or key in ("avg_earnweek", "stderr_earnweek"):
            check(key not in values, "Duplicated table key")
            values[key] = int(value.strip().replace(",", ""))
    addends = {}
    for no, text in enumerate(do, 1):
        m = re.fullmatch(r"\s*local\s+(\w+_effect_(?:est|stderr))\s*=\s*(.+)", text)
        if not m or not m[1].startswith("tot_") and "_tot_" not in m[1]:
            continue
        terms = [re.fullmatch(r"\(\x60(\w+)'\)", bit.strip()) for bit in m[2].split("+")]
        check(all(terms) and m[1] not in addends, "Unrecognized formula at line " + str(no))
        addends[m[1]] = {"line": no, "keys": [t[1] for t in terms]}
    check(len(addends) == 12, "Unexpected count of total formulas")
    return {"osf_project": "hrdu3", "zip_version": 1,
            "member_sha256": {m["name"].split("/", 1)[1]: m["sha256"] for m in PINS["members"]},
            "totals": addends, "printed_dollars": values}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--online", action="store_true")
    mode.add_argument("--local", type=Path, help="directory with code-window.bin and table-window.bin")
    mode.add_argument("--archive", type=Path, help="existing local file 8xckg, version 1")
    args = parser.parse_args()
    blocks = {r["name"]: (r["offset"], block(r, args)) for r in PINS["byte_ranges"]}
    files = {m["name"].split("/", 1)[1]: member(m, blocks) for m in PINS["members"]}
    rebuilt = (json.dumps(records(files), indent=2, sort_keys=True) + "\n").encode()
    check(rebuilt == (BASE / "data/osf_table1.json").read_bytes(), "Local extract differs from OSF")
    digest = hashlib.sha256(rebuilt).hexdigest()
    check(digest == PINS["sha256"], "Unexpected extract digest")
    print("Verified three OSF members and twelve formulas. Extract SHA-256", digest)


if __name__ == "__main__":
    main()
