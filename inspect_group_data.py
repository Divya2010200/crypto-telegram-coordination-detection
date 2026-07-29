"""
Sanity check on collected group data before building anything on top of it.
"""

import pandas as pd

for group in ['cryptopumpclub_chat', 'crypto_pump_island_main_chat']:
    print(f"=== {group} ===")
    df = pd.read_csv(f'data/raw/{group}.csv')

    print(f"Rows: {len(df)}")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"Unique senders: {df['sender_id'].nunique()}")
    print(f"Messages per sender (avg): {len(df) / df['sender_id'].nunique():.1f}")

    # How concentrated is activity? Top 5 senders by message count
    top_senders = df['sender_id'].value_counts().head(5)
    print(f"Top 5 senders account for {top_senders.sum()} / {len(df)} messages "
          f"({top_senders.sum() / len(df) * 100:.1f}%)")

    print("\nSample messages:")
    for text in df['text'].head(5):
        print(f"  - {str(text)[:100]}")
    print("\n")