import requests
import hashlib
import json

# ---- CONFIG ----
URLS = {
    "UPV Noticias": "https://www.upv.es",
    "Ejemplo": "https://example.com"
}

TELEGRAM_TOKEN = "AQUI_TU_TOKEN"
CHAT_ID = "AQUI_TU_CHAT_ID"

# ---- FUNCIONES ----

def get_hash(url):
    try:
        response = requests.get(url, timeout=10)
        return hashlib.md5(response.text.encode()).hexdigest()
    except:
        return None

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

# ---- MAIN ----

try:
    with open("hashes.json", "r") as f:
        old_hashes = json.load(f)
except:
    old_hashes = {}

new_hashes = {}

for name, url in URLS.items():
    current_hash = get_hash(url)
    new_hashes[name] = current_hash

    if name not in old_hashes:
        send_telegram(f"✅ Monitor iniciado: {name}")
    elif old_hashes[name] != current_hash:
        send_telegram(f"🚨 CAMBIO detectado en: {name}\n{url}")

with open("hashes.json", "w") as f:
    json.dump(new_hashes, f)
