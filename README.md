# Detecting Coordinated Spam/Bot Activity in Public Telegram Crypto Groups

**Part 2 of a two-part project.** [Part 1](https://github.com/Divya2010200/crytpo-signal-channel-price-analysis)
tested whether crypto "signal" Telegram channels predict real price
movement. This part returns to the original motivating question —
detecting coordinated, inauthentic posting behavior — via an honest,
documented pivot.

## What This Project Actually Is

The original plan was to find genuine crypto discussion groups and detect
coordinated hype/pump behavior among real participants. Two candidate groups
were identified via Telegram's own search. On inspection, **neither turned
out to be organic discussion** — both were dominated by repetitive spam/scam
advertising (carding-fraud ads in one, VoIP-spoofing and a "Flash Crypto"
scam in the other).

Rather than force the original framing onto data that didn't fit it, the
project was reframed around what the data actually supports: **detecting
coordinated, likely-automated posting behavior in these groups.**

**Ethical note:** this project only observes and characterizes posting
patterns. It does not engage with, promote, or use any advertised service.

## Method

1. Collect messages from two public Telegram groups via
   [Telethon](https://docs.telethon.dev/) (free API, no approval gate)
2. Detect cross-sender near-duplicate messages using multilingual sentence
   embeddings (`paraphrase-multilingual-MiniLM-L12-v2`) and cosine similarity
3. Build a sender network graph and run Louvain community detection
4. Quantify timing signals: duplicate-pair time gaps, and posting-interval
   regularity (coefficient of variation) per sender

Full methodology and results are in
[`telegram_coordination_analysis.ipynb`](./telegram_coordination_analysis.ipynb).

## Headline Result

- **cryptopumpclub_chat**: 33,713 cross-sender duplicate pairs across 31 of
  70 senders, split into 11 smaller clusters. Several top senders post with
  **coefficient of variation as low as 0.12–0.17** — every ~9–13 minutes,
  ±2 minutes, sustained over 150–275 messages. Not plausible human behavior.
- **crypto_pump_island_main_chat**: 359,454 duplicate pairs across 30 of 55
  senders, 7 clusters. Top senders post the same templated content over
  *months* but with looser timing (CV 0.95–1.99) — automated, but on a
  less rigid schedule.

**A finding worth being explicit about:** an early manual pass turned up a
striking single example of three accounts posting identical text in the
same second — but the full timing-precision analysis showed this was a rare
outlier (only 0.1% of pairs fall within 60 seconds; median gap is ~12 hours).
The real, defensible signal is **posting-interval regularity and sustained
templated-content reuse**, not simultaneous posting. This correction is
documented in the notebook rather than left out.

## Limitations

- Account-age clustering was planned but dropped — Telegram's API doesn't
  expose account creation dates
- Only 2 groups analyzed, found via keyword search, not a systematic sample
- Cannot distinguish "one operator, many accounts" from "many operators,
  same off-the-shelf spam script" — both produce similar signals
- Similarity threshold (0.85) is a reasonable but chosen cutoff, not
  independently validated

## Project Structure

```
├── collect_group_messages.py   # Telethon-based group message collection
├── search_groups.py             # Telegram-native group search (not third-party lists)
├── inspect_group_data.py        # Data sanity checks
├── find_duplicates.py           # Multilingual cross-sender duplicate detection
├── build_network.py             # Graph construction + Louvain community detection
├── inspect_communities.py       # Manual validation of detected clusters
├── timing_analysis.py           # Timing-precision and posting-regularity quantification
├── telegram_coordination_analysis.ipynb   # Full write-up
├── requirements.txt
├── config.py                    # NOT included — personal API credentials
└── data/raw/                    # NOT included — raw scraped data (gitignored)
```

## Requirements

```bash
pip install -r requirements.txt
```

Requires a free Telegram API key from [my.telegram.org](https://my.telegram.org)
in a local `config.py` (excluded via `.gitignore`).

## Ethical Note

Only public group data was collected. No engagement with, promotion of, or
participation in any advertised service. Raw scraped message data is not
published in this repository — only code, methodology, and aggregated
findings.
