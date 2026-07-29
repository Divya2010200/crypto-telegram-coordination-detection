"""
Builds a network graph where nodes = senders and edges = cross-sender
near-duplicate message pairs (weighted by how many duplicate pairs connect them).
Runs community detection to find clusters of senders likely operating together.
"""

import pandas as pd
import networkx as nx
import community as community_louvain  # python-louvain package
import matplotlib.pyplot as plt

for group in ['cryptopumpclub_chat', 'crypto_pump_island_main_chat']:
    print(f"\n=== {group} ===")
    dupes = pd.read_csv(f'data/raw/{group}_duplicates.csv')

    # Build weighted graph: edge weight = number of duplicate pairs between two senders
    G = nx.Graph()
    for _, row in dupes.iterrows():
        a, b = row['sender_a'], row['sender_b']
        if G.has_edge(a, b):
            G[a][b]['weight'] += 1
        else:
            G.add_edge(a, b, weight=1)

    print(f"  Nodes (senders involved in duplicates): {G.number_of_nodes()}")
    print(f"  Edges (sender pairs with shared content): {G.number_of_edges()}")

    if G.number_of_nodes() == 0:
        print("  No graph to analyze - skipping.")
        continue

    # Community detection - finds clusters of senders more connected to each
    # other than to the rest of the network
    partition = community_louvain.best_partition(G, weight='weight')

    # Group senders by community
    communities = {}
    for sender, comm_id in partition.items():
        communities.setdefault(comm_id, []).append(sender)

    # Sort communities by size, largest first
    sorted_communities = sorted(communities.items(), key=lambda x: len(x[1]), reverse=True)

    print(f"  Found {len(sorted_communities)} communities")
    print(f"  Largest 5 communities by size:")
    for comm_id, members in sorted_communities[:5]:
        print(f"    Community {comm_id}: {len(members)} senders")

    # Save community assignments for manual inspection
    comm_df = pd.DataFrame([
        {'sender_id': sender, 'community_id': comm_id}
        for comm_id, members in communities.items()
        for sender in members
    ])
    comm_df.to_csv(f'data/raw/{group}_communities.csv', index=False)
    print(f"  Saved community assignments to data/raw/{group}_communities.csv")

    # Visualize the largest community's subgraph
    largest_comm_id, largest_members = sorted_communities[0]
    subgraph = G.subgraph(largest_members)

    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(subgraph, seed=42)
    nx.draw(subgraph, pos, node_size=100, node_color='steelblue',
            edge_color='gray', with_labels=False)
    plt.title(f'{group}: Largest Community ({len(largest_members)} senders)')
    plt.savefig(f'{group}_largest_community.png', dpi=150)
    print(f"  Saved network visualization to {group}_largest_community.png")
    plt.close()