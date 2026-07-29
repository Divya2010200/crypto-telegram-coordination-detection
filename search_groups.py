"""
Searches Telegram's own global search for chats matching a query,
and reports which results are real multi-member groups (not broadcast channels).

This is more reliable than guessing usernames from external "best of" lists,
since it queries Telegram directly.
"""

from telethon.sync import TelegramClient
from telethon.tl.functions.contacts import SearchRequest
from config import api_id, api_hash, session_name

SEARCH_TERMS = [
    'crypto pump chat',
    'crypto signals discussion',
    'altcoin trading chat',
]

with TelegramClient(session_name, api_id, api_hash) as client:
    for term in SEARCH_TERMS:
        print(f"\n=== Search: '{term}' ===")
        result = client(SearchRequest(q=term, limit=15))

        for chat in result.chats:
            is_broadcast = getattr(chat, 'broadcast', None)
            is_megagroup = getattr(chat, 'megagroup', None)
            participants = getattr(chat, 'participants_count', 'unknown')

            chat_type = 'GROUP (megagroup)' if is_megagroup else (
                'BROADCAST channel' if is_broadcast else 'other/basic group'
            )

            print(f"  {chat.title}")
            print(f"    username: @{getattr(chat, 'username', None)}")
            print(f"    type: {chat_type}")
            print(f"    members: {participants}")
            print("    ---")