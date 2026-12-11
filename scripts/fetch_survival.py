#!/usr/bin/env python3
"""Long Tail Survival Index — data pipeline.

Fetches Solana liquidity pools from the CoinGecko Onchain Megafilter endpoint,
grouped into age cohorts (1/7/14/30 days), and computes what share of each
cohort is still "alive" (reserve and 24h volume above explicit floors).
Dead pools stay in the denominator — that is the point (no survivorship bias).

Modes:
  live     COINGECKO_API_KEY env var required (Analyst plan, pro-api host).
  fixture  deterministic synthetic data, clearly labelled, for development
           and demo before a key exists. Fixture numbers are NEVER presented
           as real measurements; the output JSON carries mode="fixture".

Output: data/survival.json with full provenance (endpoint, params, timestamp).
"""
import argparse, json, os, random, sys, time, urllib.request, urllib.parse
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "survival.json"
BASE = "https://pro-api.coingecko.com/api/v3"
ENDPOINT = "/onchain/pools/megafilter"

COHORTS = [  # (label, age_min_hours, age_max_hours) — window centred on age
    ("1d", 12, 36),
    ("7d", 6 * 24, 8 * 24),
    ("14d", 13 * 24, 15 * 24),
    ("30d", 28 * 24, 32 * 24),
]
ALIVE_RESERVE_USD = 1000.0   # pool still holds meaningful liquidity
ALIVE_VOLUME24_USD = 100.0   # and someone still trades it
SAMPLE_PAGES = 50            # stratified pages per cohort (20 pools/page)
MAX_PROBE_PAGE = 5000        # depth-probe ceiling, disclosed if hit


def make_getter(key=None, connector=False):
    """Return get(params)->payload. Either a plain API key (env, for judges
    reproducing with their own key) or the Muse Secure Vault surrogate
    (custom.coingecko; the real key never touches this process)."""
    if connector:
        import sys as _sys
        _sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
        _sys.path.insert(0, str(Path.home() /
            "workspace/custom-connectors/custom.coingecko/bin"))
        from coingecko_api import get as cg_get
        def via_connector(params):
            qs = urllib.parse.urlencode(params)
            status, body = cg_get(f"/api/v3{ENDPOINT}?{qs}")
            if status != 200:
                raise RuntimeError(f"megafilter HTTP {status}: {str(body)[:200]}")
            return body
        return via_connector
    def via_key(params):
        url = BASE + ENDPOINT + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={
            "x-cg-pro-api-key": key, "accept": "application/json",
            "user-agent": "long-tail-survival-index/0.1"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode())
    return via_key


def parse_pools(payload):
    """Megafilter returns JSON:API-ish {data:[{id,attributes,relationships}],
    included:[...]}. Field names per CoinGecko docs; verified live once a key
    exists (see BUILD-LOG). Defensive .get everywhere."""
    included = {(i.get("type"), i.get("id")): i for i in payload.get("included", [])}
    pools = []
    for item in payload.get("data", []):
        a = item.get("attributes", {}) or {}
        rel = item.get("relationships", {}) or {}
        dex_id = ((rel.get("dex", {}) or {}).get("data", {}) or {}).get("id", "unknown")
        dex = included.get(("dex", dex_id), {})
        dex_name = (dex.get("attributes", {}) or {}).get("name", dex_id)
        def f(name):
            try: return float(a.get(name) or 0)
            except (TypeError, ValueError): return 0.0
        pools.append({
            "address": a.get("address"),
            "name": a.get("name"),
            "dex": dex_name,
            "reserve_usd": f("reserve_in_usd"),
            "volume24_usd": _vol(a),
            "pool_created_at": a.get("pool_created_at"),
        })
    return pools


def _vol(a):
    v = a.get("volume_usd")
    if isinstance(v, dict):
        try: return float(v.get("h24") or 0)
        except (TypeError, ValueError): return 0.0
    try: return float(v or 0)
    except (TypeError, ValueError): return 0.0


def _params(age_min, age_max, page):
    # Verified live 2026-12-11: age params are pool_created_hour_min/max
    # (pool_age_min/max are silently ignored). Sort chronologically so the
    # sample is not biased toward trending/alive pools.
    return {"networks": "solana", "page": page,
            "pool_created_hour_min": age_min,
            "pool_created_hour_max": age_max,
            "include": "dex,base_token", "sort": "pool_created_at_desc"}


def fetch_cohort_live(get, age_min, age_max):
    """Stratified sample: probe cohort depth (pages of 20), then fetch
    SAMPLE_PAGES pages spread evenly across the whole age window, so the
    sample covers the full window instead of only its newest slice."""
    cache = {}
    def page_pools(page):
        if page not in cache:
            cache[page] = parse_pools(get(_params(age_min, age_max, page)))
            time.sleep(0.15)  # Analyst 500 RPM; stay polite
        return cache[page]
    # exponential probe for first empty page
    lo, hi = 1, 2
    while page_pools(hi) and hi < MAX_PROBE_PAGE:
        lo, hi = hi, min(hi * 2, MAX_PROBE_PAGE)
    capped = bool(page_pools(hi))
    while lo + 1 < hi:  # binary search: lo non-empty, hi empty
        mid = (lo + hi) // 2
        if page_pools(mid):
            lo = mid
        else:
            hi = mid
    total_pages = lo
    if total_pages <= SAMPLE_PAGES:
        sample = list(range(1, total_pages + 1))
    else:
        step = total_pages / SAMPLE_PAGES
        sample = sorted({1 + int(i * step) for i in range(SAMPLE_PAGES)})
    pools, seen = [], set()
    for page in sample:
        for pool in page_pools(page):
            if pool["address"] not in seen:
                seen.add(pool["address"])
                pools.append(pool)
    meta = {"total_pages_est": total_pages, "probe_capped": capped,
            "pages_sampled": sample}
    return pools, meta


def fixture_pools(label, seed):
    """Deterministic synthetic pools. Shape mirrors parse_pools output."""
    rng = random.Random(seed)
    dexes = [("Pump.fun", 0.55), ("Raydium", 0.25), ("Meteora", 0.12), ("Orca", 0.08)]
    alive_rate = {"1d": 0.62, "7d": 0.31, "14d": 0.22, "30d": 0.16}[label]
    pools = []
    for i in range(400):
        r, acc, dex = rng.random(), 0.0, "Pump.fun"
        for name, w in dexes:
            acc += w
            if r <= acc:
                dex = name; break
        dex_factor = {"Pump.fun": 0.7, "Raydium": 1.3, "Meteora": 1.1, "Orca": 1.5}[dex]
        alive = rng.random() < min(0.95, alive_rate * dex_factor)
        pools.append({
            "address": f"FIXTURE{label}{i:04d}",
            "name": f"FIXTURE-{label}-{i} / SOL",
            "dex": dex,
            "reserve_usd": round(rng.uniform(1200, 90000), 2) if alive else round(rng.uniform(0, 900), 2),
            "volume24_usd": round(rng.uniform(150, 40000), 2) if alive else round(rng.uniform(0, 90), 2),
            "pool_created_at": None,
        })
    return pools


def summarise(pools):
    def agg(group):
        n = len(group)
        alive = sum(1 for p in group
                    if p["reserve_usd"] >= ALIVE_RESERVE_USD
                    and p["volume24_usd"] >= ALIVE_VOLUME24_USD)
        return {"pools": n, "alive": alive,
                "survival_pct": round(100 * alive / n, 1) if n else None}
    by_dex = {}
    for p in pools:
        by_dex.setdefault(p["dex"], []).append(p)
    return {"overall": agg(pools),
            "by_dex": {d: agg(g) for d, g in sorted(by_dex.items(),
                                                     key=lambda kv: -len(kv[1]))}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture", action="store_true",
                    help="synthetic labelled data (no API key needed)")
    ap.add_argument("--connector", action="store_true",
                    help="auth via Muse Secure Vault (custom.coingecko)")
    args = ap.parse_args()
    key = os.environ.get("COINGECKO_API_KEY", "")
    if not args.fixture and not key and not args.connector:
        sys.exit("COINGECKO_API_KEY not set. Use --fixture for demo data.")
    get = None if args.fixture else make_getter(key, args.connector)
    cohorts = []
    for label, lo, hi in COHORTS:
        if args.fixture:
            pools = fixture_pools(label, seed=hash(label) & 0xffff)
            meta = {"total_pages_est": None, "probe_capped": False,
                    "pages_sampled": []}
        else:
            pools, meta = fetch_cohort_live(get, lo, hi)
        cohorts.append({
            "label": label, "age_window_hours": [lo, hi],
            "pages_fetched": len(meta["pages_sampled"]),
            "page_cap_hit": meta["probe_capped"],
            "sampling": meta,
            **summarise(pools),
            "sample_pools": sorted(pools, key=lambda p: -p["reserve_usd"])[:5],
        })
        print(label, cohorts[-1]["overall"])
    out = {
        "mode": "fixture" if args.fixture else "live",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": {
            "endpoint": BASE + ENDPOINT,
            "params": "networks=solana&pool_created_hour_min=<h>&pool_created_hour_max=<h>&include=dex,base_token&sort=pool_created_at_desc&page=<n> (stratified page sample, see cohorts[].sampling)",
            "network": "solana",
        },
        "alive_definition": {"reserve_usd_min": ALIVE_RESERVE_USD,
                             "volume24_usd_min": ALIVE_VOLUME24_USD},
        "cohorts": cohorts,
        "attribution": "Data by CoinGecko API",
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2))
    print("wrote", OUT, "mode=", out["mode"])


if __name__ == "__main__":
    main()
