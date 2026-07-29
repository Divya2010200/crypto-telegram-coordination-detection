"""
Collects messages from target multi-member Telegram groups.
Unlike Part 1's broadcast channels, these are real discussion groups with
many senders - this data supports coordination-pattern analysis
(text similarity, timing synchrony, sender clustering).
"""

import csv
import os
from telethon.sync import TelegramClient
from telethon.tl.functions.channels import JoinChannelRequest
from config import api_id, api_hash, session_name

GROUPS = ['crypto_pump_island_main_chat']
MESSAGES_PER_GROUP = 3000
OUTPUT_DIR = 'data/raw'

os.makedirs(OUTPUT_DIR, exist_ok=True)


def collect_group(client, username, limit):
    print(f"Collecting from {username}...")
    entity = client.get_entity(username)

    # Try joining first - some public groups require membership to read full history
    try:
        client(JoinChannelRequest(entity))
        print(f"  Joined (or already a member of) {username}")
    except Exception as e:
        print(f"  Could not join (may already be joined, or join not required): {e}")

    rows = []
    for message in client.iter_messages(entity, limit=limit):
        if message.text:
            rows.append({
                'group': username,
                'message_id': message.id,
                'date': message.date.isoformat(),
                'text': message.text,
                'sender_id': message.sender_id,
                'reply_to_msg_id': message.reply_to_msg_id,
                'forwards': getattr(message, 'forwards', None),
            })

    output_path = os.path.join(OUTPUT_DIR, f'{username}.csv')
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"  Saved {len(rows)} messages to {output_path}")
    return len(rows)


def main():
    with TelegramClient(session_name, api_id, api_hash) as client:
        total = 0
        for group in GROUPS:
            count = collect_group(client, group, MESSAGES_PER_GROUP)
            total += count
        print(f"\nDone. Collected {total} total messages across {len(GROUPS)} groups.")


if __name__ == '__main__':
    main()