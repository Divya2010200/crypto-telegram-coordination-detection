"""
Manual validation: for the largest detected community in each group, show the
actual messages and timestamps from each sender, so we can judge whether this
is genuine coordinated behavior or a graph-theory artifact.
"""

import pandas as pd

for group in ['cryptopumpclub_chat', 'crypto_pump_island_main_chat']:
    print(f"\n{'=' * 60}")
    print(f"=== {group} ===")
    print('=' * 60)

    messages = pd.read_csv(f'data/raw/{group}.csv')
    communities = pd.read_csv(f'data/raw/{group}_communities.csv')

    # Find the largest community
    comm_sizes = communities['community_id'].value_counts()
    largest_comm_id = comm_sizes.index[0]
    members = communities[communities['community_id'] == largest_comm_id]['sender_id'].tolist()

    print(f"\nLargest community: {len(members)} senders (community_id={largest_comm_id})")
    print(f"Sender IDs: {members}\n")

    # Show each member's messages, sorted by time, so we can see if they
    # post the same content close together in time
    subset = messages[messages['sender_id'].isin(members)].copy()
    subset['date'] = pd.to_datetime(subset['date'])
    subset = subset.sort_values('date')

    print(f"All messages from this community's members, in time order:\n")
    for _, row in subset.iterrows():
        text_preview = str(row['text'])[:70].replace('\n', ' ')
        print(f"  [{row['date']}] sender={row['sender_id']}: {text_preview}")