from senko import Senko
import time
from machine import Pin

# --- CONFIGURAZIONE OTA ---
OTA = Senko(
  user="TUO_NOME_UTENTE_GITHUB",  # Es. "mariorossi"
  repo="esp-domotica",            # Il nome della tua repo
  branch="main",                  # Solitamente "main" o "master"
  files=["main.py"]               # I file che vuoi tenere aggiornati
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