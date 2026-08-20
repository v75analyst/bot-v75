import jsonimport json
import time
import requests
import websocket
import os
import _thread
from http.server import HTTPServer, BaseHTTPRequestHandler

# CONFIGURATION
TOKEN = "8945725535:AAFY3yBdygjd3ubAVl2EtnAi-s6rN_w4NDk"
CHAT_ID = "7141999617"
APP_ID = "1089"

# Serveur Web factice pour valider le Health Check de Render
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot V75 is running!")

def démarrer_serveur_web():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), SimpleHTTPRequestHandler)
    server.serve_forever()

_thread.start_new_thread(démarrer_serveur_web, ())

# LOGIQUE DU BOT
def envoyer_alerte(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Erreur d'envoi Telegram : {e}")

def analyser_structure(candles):
    if len(candles) < 5:
        return
    
    derniere_bougie = candles[-1]
    prix_actuel = derniere_bougie["close"]
    
    hauts = [c["high"] for c in candles[-20:-1]]
    bas = [c["low"] for c in candles[-20:-1]]
    
    buy_side_liquidity = max(hauts)
    sell_side_liquidity = min(bas)
    
    if prix_actuel > buy_side_liquidity:
        msg = f"🚨 *ALERTE V75 : Balayage de Liquidité (BUY-SIDE)*\n\nLe prix `{prix_actuel}` a cassé le plus haut récent (`{buy_side_liquidity}`).\n👉 *Zone d'intérêt :* Recherche de retournement ou Order Block baissier."
        envoyer_alerte(msg)
    elif prix_actuel < sell_side_liquidity:
        msg = f"🚨 *ALERTE V75 : Balayage de Liquidité (SELL-SIDE)*\n\nLe prix `{prix_actuel}` a cassé le plus bas récent (`{sell_side_liquidity}`).\n👉 *Zone d'intérêt :* Recherche de retournement ou Order Block haussier."
        envoyer_alerte(msg)

def on_message(ws, message):
    data = json.loads(message)
    if "candles" in data:
        analyser_structure(data["candles"])
        ws.close()

def on_open(ws):
    request = json.dumps({
        "ticks_history": "R_75",
        "adjust_start_time": 1,
        "count": 30,
        "end": "latest",
        "granularity": 3600,
        "style": "candles"
    })
    ws.send(request)

envoyer_alerte("🤖 *Bot V75 Actif !*\n\nSurveillance des Order Blocks et de la liquidité lancée en temps réel.")

url = f"wss://ws.derivws.com/websockets/v3?app_id={APP_ID}"

while True:
    try:
        ws = websocket.WebSocketApp(url, on_message=on_message, on_open=on_open)
        ws.run_forever()
    except Exception as e:
        print(f"Erreur de connexion : {e}")
    time.sleep(60)
    
import time
import requests
import websocket

# CONFIGURATION
TOKEN = "8945725535:AAFY3yBdygjd3ubAVl2EtnAi-s6rN_w4NDk"
CHAT_ID = "7141999617"
APP_ID = "1089"

def envoyer_alerte(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Erreur d'envoi Telegram : {e}")

def analyser_structure(candles):
    if len(candles) < 5:
        return
    
    derniere_bougie = candles[-1]
    prix_actuel = derniere_bougie["close"]
    
    hauts = [c["high"] for c in candles[-20:-1]]
    bas = [c["low"] for c in candles[-20:-1]]
    
    buy_side_liquidity = max(hauts)
    sell_side_liquidity = min(bas)
    
    if prix_actuel > buy_side_liquidity:
        msg = f"🚨 *ALERTE V75 : Balayage de Liquidité (BUY-SIDE)*\n\nLe prix `{prix_actuel}` a cassé le plus haut récent (`{buy_side_liquidity}`).\n👉 *Zone d'intérêt :* Recherche de retournement ou Order Block baissier."
        envoyer_alerte(msg)
    elif prix_actuel < sell_side_liquidity:
        msg = f"🚨 *ALERTE V75 : Balayage de Liquidité (SELL-SIDE)*\n\nLe prix `{prix_actuel}` a cassé le plus bas récent (`{sell_side_liquidity}`).\n👉 *Zone d'
