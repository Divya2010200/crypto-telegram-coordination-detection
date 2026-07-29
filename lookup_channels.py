"""
Channel lookup script.
Checks whether candidate public channels exist, are accessible, and how large they are,
before we commit to collecting data from them.
"""

from telethon.sync import TelegramClient

# --- Your credentials (same as test_connection.py) ---
api_id = 123456
api_hash = 'your_api_hash_here'
# -------------------------------------------------------

# Candidate channel usernames to check.
# These are guesses based on public naming conventions — we're verifying them here.
# Telegram usernames don't include the @ when passed to get_entity, but either works.
candidates = [
    'BigPumpBinance',
    'PumpLeaks',
    'CryptoPumpClub',
    'CryptoPumpSignalsforBinance',
]

with TelegramClient('my_session', api_id, api_hash) as client:
    for username in candidates:
        try:
            entity = client.get_entity(username)
            # Try to get participant count if it's a channel/supergroup
            try:
                full = client.get_entity(entity)
                participants = client.get_participants(entity, limit=0).total
            except Exception:
                participants = "unknown"

            print(f"FOUND: {username}")
            print(f"  Title: {entity.title}")
            print(f"  ID: {entity.id}")
            print(f"  Approx. members: {participants}")
            print(f"  Is public/broadcast channel: {getattr(entity, 'broadcast', 'n/a')}")
            print("-" * 40)

        except Exception as e:
            print(f"NOT FOUND or inaccessible: {username}")
            print(f"  Reason: {e}")
            print("-" * 40)