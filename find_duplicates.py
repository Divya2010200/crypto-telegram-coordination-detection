"""
Detects near-duplicate messages posted by DIFFERENT senders - a core signal of
coordinated/bot-driven spam activity, where the same ad template gets reposted
by many accounts with minor variations.

Uses a multilingual embedding model since our data spans Chinese and English.
"""

import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

SIMILARITY_THRESHOLD = 0.85  # messages above this cosine similarity are considered near-duplicates
MODEL_NAME = 'paraphrase-multilingual-MiniLM-L12-v2'


def find_duplicate_pairs(df, model):
    """
    Computes pairwise similarity between all messages and returns pairs
    from DIFFERENT senders that exceed the similarity threshold.
    """
    texts = df['text'].astype(str).tolist()
    print(f"  Embedding {len(texts)} messages...")
    embeddings = model.encode(texts, show_progress_bar=True, batch_size=64)

    print("  Computing pairwise similarity...")
    sim_matrix = cosine_similarity(embeddings)

    pairs = []
    n = len(df)
    for i in range(n):
        for j in range(i + 1, n):
            if sim_matrix[i, j] >= SIMILARITY_THRESHOLD:
                # Only interested in cross-sender duplicates - same sender
                # repeating themselves is a different (less interesting) pattern
                if df.iloc[i]['sender_id'] != df.iloc[j]['sender_id']:
                    pairs.append({
                        'sender_a': df.iloc[i]['sender_id'],
                        'sender_b': df.iloc[j]['sender_id'],
                        'similarity': sim_matrix[i, j],
                        'text_a': df.iloc[i]['text'],
                        'text_b': df.iloc[j]['text'],
                        'date_a': df.iloc[i]['date'],
                        'date_b': df.iloc[j]['date'],
                    })
    return pd.DataFrame(pairs)


def main():
    print(f"Loading model: {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)

    for group in ['cryptopumpclub_chat', 'crypto_pump_island_main_chat']:
        print(f"\n=== {group} ===")
        df = pd.read_csv(f'data/raw/{group}.csv')
        df = df.dropna(subset=['text']).reset_index(drop=True)

        dupes = find_duplicate_pairs(df, model)
        print(f"  Found {len(dupes)} cross-sender near-duplicate message pairs")

        if len(dupes) > 0:
            output_path = f'data/raw/{group}_duplicates.csv'
            dupes.to_csv(output_path, index=False)
            print(f"  Saved to {output_path}")

            # Show a couple of examples
            print("\n  Sample duplicate pairs:")
            for _, row in dupes.head(3).iterrows():
                print(f"    Similarity: {row['similarity']:.3f}")
                print(f"    Sender A: {row['text_a'][:80]}")
                print(f"    Sender B: {row['text_b'][:80]}")
                print("    ---")


if __name__ == '__main__':
    main()
