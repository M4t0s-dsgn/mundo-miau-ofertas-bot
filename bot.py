import requests
import time
import schedule
import os

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")
ML_ACCESS_TOKEN = os.environ.get("ML_ACCESS_TOKEN")

def buscar_ofertas():
    url = "https://api.mercadolibre.com/sites/MLB/search"
    params = {
        "q": "produtos para gatos",
        "sort": "price_asc",
        "limit": 5,
        "category": "MLB1944"
    }
    response = requests.get(url, params=params)
    return response.json().get("results", [])

def enviar_mensagem(texto):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_ID,
        "text": texto,
        "parse_mode": "HTML"
    }
    requests.post(url, json=payload)

def postar_ofertas():
    ofertas = buscar_ofertas()
    for oferta in ofertas:
        nome = oferta.get("title")
        preco = oferta.get("price")
        link = oferta.get("permalink")
        mensagem = f"🐱 <b>{nome}</b>\n💰 R$ {preco:.2f}\n🔗 {link}"
        enviar_mensagem(mensagem)
        time.sleep(2)

schedule.every().day.at("09:00").do(postar_ofertas)
schedule.every().day.at("18:00").do(postar_ofertas)

print("Bot iniciado!")
while True:
    schedule.run_pending()
    time.sleep(60)
