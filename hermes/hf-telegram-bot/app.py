import os
import time
from flask import Flask
from threading import Thread
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return "Jarvis Telegram Bot is alive and running on Hugging Face Spaces!"

def run_flask():
    app.run(host="0.0.0.0", port=7860)

def bot_worker():
    # Placeholder for Telegram bot polling loop
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        print("WARNING: TELEGRAM_BOT_TOKEN not set in environment variables.")
    
    print("Bot worker started...")
    while True:
        # Add bot polling logic here
        time.sleep(30)

if __name__ == "__main__":
    # Start web server on port 7860 to keep HF space alive
    t = Thread(target=run_flask)
    t.start()
    
    # Start bot worker
    bot_worker()
