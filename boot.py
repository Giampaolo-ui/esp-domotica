import network
import webrepl
import time
from machine import Pin
import secrets  # <--- Importiamo il file con le password

# Configura il LED (acceso durante la connessione)
led = Pin(2, Pin.OUT)
led.value(0) # Acceso

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

if not wlan.isconnected():
    print('Connessione al Wi-Fi in corso...')
    wlan.connect(secrets.SSID, secrets.PASSWORD)
    while not wlan.isconnected():
        time.sleep(0.5)

webrepl.start()
print('Connesso! IP:', wlan.ifconfig()[0])
led.value(1) # Spento