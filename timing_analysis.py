"""
Quantifies two timing-based coordination signals:
1. How close in time are cross-sender duplicate/near-duplicate pairs?
   (seconds vs minutes vs hours apart - "same-second" duplication is a much
   stronger signal than "same day")
2. How regular is each high-frequency sender's posting interval?
   (bots often post at suspiciously consistent intervals; humans don't)
"""

import pandas as pd
import numpy as np

print("### 1. Timing precision of cross-sender duplicate pairs ###\n")

for group in ['cryptopumpclub_chat', 'crypto_pump_island_main_chat']:
    print(f"=== {group} ===")
    dupes = pd.read_csv(f'data/raw/{group}_duplicates.csv')
    dupes['date_a'] = pd.to_datetime(dupes['date_a'])
    dupes['date_b'] = pd.to_datetime(dupes['date_b'])
    dupes['time_diff_seconds'] = (dupes['date_a'] - dupes['date_b']).abs().dt.total_seconds()

    total = len(dupes)
    within_1s = (dupes['time_diff_seconds'] <= 1).sum()
    within_60s = (dupes['time_diff_seconds'] <= 60).sum()
    within_1h = (dupes['time_diff_seconds'] <= 3600).sum()

    print(f"  Total cross-sender duplicate pairs: {total}")
    print(f"  Within 1 second:  {within_1s} ({within_1s/total*100:.1f}%)")
    print(f"  Within 60 seconds: {within_60s} ({within_60s/total*100:.1f}%)")
    print(f"  Within 1 hour:    {within_1h} ({within_1h/total*100:.1f}%)")
    print(f"  Median time gap:  {dupes['time_diff_seconds'].median():.1f} seconds")
    print()

print("\n### 2. Posting interval regularity for high-frequency senders ###\n")

for group in ['cryptopumpclub_chat', 'crypto_pump_island_main_chat']:
    print(f"=== {group} ===")
    messages = pd.read_csv(f'data/raw/{group}.csv')
    messages['date'] = pd.to_datetime(messages['date'])

    # Look at the top 5 most active senders
    top_senders = messages['sender_id'].value_counts().head(5)

    for sender_id, count in top_senders.items():
        if count < 5:
            continue
        sender_msgs = messages[messages['sender_id'] == sender_id].sort_values('date')
        intervals = sender_msgs['date'].diff().dt.total_seconds().dropna()

        if len(intervals) < 2:
            continue

        mean_interval = intervals.mean()
        std_interval = intervals.std()
        # Coefficient of variation: lower = more regular/robotic posting rhythm
        cv = std_interval / mean_interval if mean_interval > 0 else float('nan')

        print(f"  Sender {sender_id}: {count} messages")
        print(f"    Mean interval: {mean_interval/3600:.2f} hours, "
              f"Std: {std_interval/3600:.2f} hours, CV: {cv:.2f}")
    print()