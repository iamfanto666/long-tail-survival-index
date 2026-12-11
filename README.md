# Long Tail Survival Index

**How long do Solana long-tail tokens actually live?**

Most token dashboards only show survivors. The Long Tail Survival Index
measures survival properly: take every Solana liquidity pool launched in an
age window around 1, 7, 14 and 30 days ago, and ask what share is still
alive today — broken down by launchpad/DEX. Dead pools stay in the
denominator. That is the whole point.

Built for the Superteam × CoinGecko **Long Tail** hackathon
(Analytics, Data & Media track), December 2026.

> **Data by CoinGecko API.**

## Live demo

**https://iamfanto666.github.io/long-tail-survival-index/**

## Setup

Requirements: Python 3.10+ (standard library only), any static file server.

```bash
cp .env.example .env        # put your own CoinGecko API key in .env
export $(grep -v '^#' .env | xargs)
python3 scripts/fetch_survival.py          # live data -> data/survival.json
cp data/survival.json site/survival.json
python3 -m http.server 8000 -d site        # open http://localhost:8000
```

No key yet? Demo mode with clearly-labelled synthetic fixture data:

```bash
python3 scripts/fetch_survival.py --fixture
cp data/survival.json site/survival.json
python3 -m http.server 8000 -d site
```

Fixture mode renders a prominent "DEMO DATA" banner and suppresses the
headline figure. Fixture numbers are never presented as measurements.

## How CoinGecko API is used

- **Endpoint:** `GET https://pro-api.coingecko.com/api/v3/onchain/pools/megafilter`
  (Analyst plan and above), header `x-cg-pro-api-key`.
- **Cohorts:** `networks=solana` plus `pool_created_hour_min` /
  `pool_created_hour_max` (hours; verified live 2026-12-11 — the similarly
  named `pool_age_min/max` are silently ignored) windows centred on
  1/7/14/30 days, `include=dex,base_token`,
  `sort=pool_created_at_desc` (chronological, so the sample is not biased
  toward trending pools), paginated with `page`.
- **Sampling:** each cohort is a stratified sample of 50 pages spread evenly
  across the full age window (1,000 pools/cohort), after probing the
  cohort's total page depth. Sampled pages and total depth are recorded in
  the dataset provenance.
- **Alive definition (explicit, in code):** reserve ≥ $1,000 AND
  24h volume ≥ $100 at fetch time. Change the constants in
  `scripts/fetch_survival.py` and re-run to test sensitivity.
- Every generated dataset carries provenance: endpoint, params, timestamp,
  mode (`live`/`fixture`), sampled pages and total cohort depth.
- **Measured 2026-12-11 (live):** survival 21.2% at ~1d (212/1,000),
  **0.7% at ~7d (7/1,000)**, 8.3% at ~14d (83/999), 10.6% at ~30d
  (106/1,000).
- **Honest limitation:** the CoinGecko/GeckoTerminal index appears to keep
  every pool created in roughly the last 8 days, then drops inactive ones
  (indexed pools per 48h window: ≈57,700 at ~7d → ≈1,800 at ~14d). The
  14d/30d figures are survival among pools still indexed and overstate true
  survival; the cleanest read is the 1d → 7d decay.
- Endpoint research notes: [`docs/endpoints.md`](docs/endpoints.md).

## How Solana is used

The dataset is Solana-native: every pool and token measured is a Solana
onchain liquidity pool (Pump.fun, Raydium, Meteora, Orca, …) as indexed by
CoinGecko's onchain API. The index answers a Solana-specific question —
launchpad token mortality — that only exists because Solana's launchpad
ecosystem creates tokens at this scale.

## Screenshots

![Dashboard top](docs/screenshots/dashboard-top.png)

![Dashboard full](docs/screenshots/dashboard-full.png)

## Repository layout

```
scripts/fetch_survival.py   data pipeline (live + fixture modes)
data/survival.json          generated dataset with provenance
site/index.html             dependency-free static dashboard (inline SVG)
docs/endpoints.md           CoinGecko endpoint research
PLAN.md                     hackathon plan and rules summary
BUILD-LOG.md                build progress and blockers
```

## Attribution

Data by **CoinGecko API**. Not financial advice.
