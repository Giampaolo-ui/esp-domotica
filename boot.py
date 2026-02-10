import network
import time
from machine import Pin

# Configura il LED (acceso durante la connessione)
led = Pin(2, Pin.OUT)
led.value(0) # Acceso

ssid = "TUO_NOME_WIFI"
password = "TUA_PASSWORD_WIFI"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

if not wlan.isconnected():
    print('Connessione al Wi-Fi in corso...')
    wlan.connect(ssid, password)
    while not wlan.isconnected():
        time.sleep(0.5)

print('Connesso! IP:', wlan.ifconfig()[0])
led.value(1) # Spento