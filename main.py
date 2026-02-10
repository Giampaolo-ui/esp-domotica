from senko import Senko
import time
from machine import Pin

# --- CONFIGURAZIONE OTA ---
OTA = Senko(
  user="Giampaolo-ui",
  repo="esp-domotica",
  files=["boot.py", "main.py"] # NON includere secrets.py qui!
)

# --- CONTROLLO AGGIORNAMENTI ---
# Se l'aggiornamento va a buon fine, l'ESP si riavvia qui dentro
if OTA.update():
    print("Aggiornato e riavviato!")

# --- IL TUO CODICE VERO E PROPRIO ---
print("Benvenuto nella versione 1.0 del firmware!")

led = Pin(2, Pin.OUT)
while True:
    led.value(not led.value()) # Lampeggio lento
    time.sleep(2)