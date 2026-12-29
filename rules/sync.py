"""Build Loon lists from ordered public subscriptions. No local profile required."""
import argparse
import ipaddress
import json
import os
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = json.loads((ROOT / "sources.json").read_text())
LIMIT = 16 * 1024 * 1024
RAW = "https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/"


def parse(text):
    out = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", ";", "//")):
            continue
        kind, _, key = line.partition(",")
        kind, key = kind.upper().strip(), key.strip()
        if not key or len(line) > 2048 or any(ord(c) < 32 for c in line):
            raise ValueError("bad line")
        extra = ""
        if key.lower().endswith(",no-resolve"):
            key, extra = key[:-11].strip(), ",no-resolve"
        if kind in {"IP-CIDR", "IP-CIDR6"}:
            network = ipaddress.ip_network(key, strict=False)
            if network.prefixlen == 0 or (network.version == 6) != (kind == "IP-CIDR6"):
                raise ValueError("invalid network")
        elif kind == "IP-ASN" and key.isdigit():
            pass
        elif kind == "GEOIP" and key.lower() == "cn":
            key = "cn"
        elif kind in {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"} and re.fullmatch(r"[\w.-]+",key):
            key = key.lower()
        elif kind == "USER-AGENT" and re.fullmatch(r"[^,\s]+",key):
            pass
        elif kind == "URL-REGEX" and key.startswith("^") and "," not in key:
            re.compile(key)
        elif kind == "AND" and re.fullmatch(r"\(\(\s*DOMAIN-KEYWORD,\s*[\w.-]+\s*\),\s*\(\s*DOMAIN-SUFFIX,\s*[\w.-]+\s*\)\)",key):
            pass
        else:
            raise ValueError("unsupported rule")
        out.append(kind + "," + key + extra)
    if not out:
        raise ValueError("empty list")
    return out


def fetch(source, cache):
    if cache:
        return (cache / (source["tag"] + ".lsr")).read_text(encoding="utf-8-sig")
    req = urllib.request.Request(source["url"],headers={"User-Agent":"LoonRulesSync/1.0 (+https://github.com/wm25726/loon-plugins)"})
    with urllib.request.urlopen(req,timeout=35) as res:
        payload = res.read(LIMIT+1)
        if len(payload)>LIMIT or not res.url.startswith("https://") or res.status != 200:
            raise ValueError("invalid download")
        return payload.decode("utf-8-sig")


def build(pair, cache):
    name, members = pair
    path = ROOT / (name+".lsr")
    try:
        data = {}
        for s in members:
            rows = parse(fetch(s, cache))
            if not .80*s["count"] <= len(rows) <= 1.30*s["count"]:
                raise ValueError("unexpected count")
            data.update(dict.fromkeys(rows))
        if path.exists():
            previous = parse(path.read_text())
            if set(data)==set(previous):
                return name,"unchanged",len(previous)
            if len(data.keys() & set(previous)) < .85 * len(previous):
                raise ValueError("unexpected removals")
        body = "# Sources: " + "  ".join(s["url"] for s in members) + "\n"
        body += "# Attribution: https://github.com/wm25726/loon-plugins/tree/main/rules\n"
        body += "\n".join(data)+"\n"
        if parse(body)!=list(data):
            raise ValueError("roundtrip failed")
        temp=path.with_suffix(".tmp")
        temp.write_text(body,encoding="utf-8")
        temp.replace(path)
        return name,"updated",len(data)
    except Exception as exc:
        return name,"kept",str(exc)[:95]


def groups():
    result={}
    for s in SOURCES:
        k=s["file"]
        if k in result and (list(result)[-1]!=k or s["policy"]!=result[k][0]["policy"]):
            raise ValueError("policy or order conflict")
        result.setdefault(k,[]).append(s)
    return result


if __name__ == "__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cache",type=Path)
    args=cli.parse_args()
    pairs=[p for p in groups().items() if not p[1][0].get("direct")]
    with ThreadPoolExecutor(3) as pool:
        results=list(pool.map(lambda p:build(p,args.cache),pairs))
    for name,status,msg in results:
        print(("::warning::" if status=="kept" else "") + f"{name} {status} {msg}")
    if args.cache and any(r[1]=="kept" for r in results):
        raise SystemExit(1)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"],"a") as f:
            for name,status,msg in results:
                print(f"- {name} {status} {msg}",file=f)
