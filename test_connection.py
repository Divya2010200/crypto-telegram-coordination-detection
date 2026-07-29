"""
Simple connection test for Telethon.
Run this once to confirm your api_id / api_hash work and to log in.
This will create a session file (e.g. my_session.session) that saves your login
so you don't have to re-enter the code every time you run a script.
"""

from telethon.sync import TelegramClient

# --- Fill these in with YOUR values from my.telegram.org ---
api_id = 30311620          # replace with your actual api_id (a number, no quotes)
api_hash = '662a1a67b1800b92f415b92d25262ff9'   # replace with your actual api_hash (a string, in quotes)
# ------------------------------------------------------------

# 'my_session' is just a name for the session file that will be created locally.
# It stores your login so you don't have to verify every time.
with TelegramClient('my_session', api_id, api_hash) as client:
    me = client.get_me()
    print("Successfully connected!")
    print(f"Logged in as: {me.first_name} (@{me.username})")