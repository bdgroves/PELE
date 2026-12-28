import json, urllib.request
out = {}
for n, u in {"monitored": "https://volcanoes.usgs.gov/hans-public/api/volcano/getMonitoredVolcanoes",
             "newest": "https://volcanoes.usgs.gov/hans-public/api/volcano/newestForVolcano/332010"}.items():
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"Origin": "https://brooksgroves.com", "User-Agent": "PELE dashboard"}), timeout=40)
    b = r.read().decode()
    out[n] = {"status": r.status, "headers": {k: v for k, v in r.headers.items() if k.lower() in ("access-control-allow-origin", "cache-control", "content-type", "vary")}, "bytes": len(b), "head": b[:900]}
    if n == "monitored":
        out["kil"] = [v for v in json.loads(b) if "ilauea" in json.dumps(v)]
json.dump(out, open("tools/probe_out.json", "w"), indent=1)
