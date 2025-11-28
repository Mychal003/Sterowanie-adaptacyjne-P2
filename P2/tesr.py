import socket
import sys
from machine import Pin
import time

# Konfiguracja WiFi AP
ap = network.WLAN(network.AP_IF)
ap.active(True)
ap.config(essid='ESP8266_AP', password='12345678')  # Ustawienie SSID i hasła

while not ap.active():
    pass

print('Konfiguracja punktu dostępowego zakończona:')
print(ap.ifconfig())

# Konfiguracja serwera TELNET
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('', 23))
server_socket.listen(1)

print('Serwer TELNET nasłuchuje na porcie 23...')

# Definicja kodu Morse'a i funkcji
MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..'
}

# Inicjalizacja diody LED
led = Pin(2, Pin.OUT)
led.value(1)  # Wyłączenie diody na start

def blink(duration):
    led.value(0)  # Włączenie diody
    time.sleep(duration)
    led.value(1)  # Wyłączenie diody
    time.sleep(0.2)  # Krótkie opóźnienie między sygnałami

def text_to_morse(text):
    try:
        return ' '.join(MORSE_CODE[char] for char in text.upper() if char in MORSE_CODE)
    except KeyError:
        return None 

def blink_morse(morse_code):
    for symbol in morse_code:
        if symbol == '.':
            blink(0.2)  # Krótki sygnał dla kropki
        elif symbol == '-':
            blink(0.6)  # Długi sygnał dla kreski
        else:
            time.sleep(0.6)  # Przerwa między literami
    led.value(1)  # Wyłączenie diody po zakończeniu

try:
    while True:
        # Akceptowanie połączenia z klientem
        client_socket, client_address = server_socket.accept()
        print('Połączenie z klientem:', client_address)
        client_socket.send(b'Witaj na serwerze TELNET ESP8266!\n')
        client_socket.send(b'Podaj słowo do przetłumaczenia na kod Morse\'a: ')

        # Odbiór danych od klienta
        data = client_socket.recv(1024).decode('utf-8').strip()
        if data:
            print('Odebrano od klienta:', data)
            if not data.isalpha():
                response = 'Nieprawidłowe znaki! Dozwolone są tylko litery.\n'
                client_socket.send(response.encode('utf-8'))
            else:
                morse_code = text_to_morse(data)
                if morse_code:
                    response = 'Kod Morse\'a: {}\n'.format(morse_code)
                    client_socket.send(response.encode('utf-8'))
                    blink_morse(morse_code)
                else:
                    response = 'Błąd podczas tłumaczenia.\n'
                    client_socket.send(response.encode('utf-8'))
        else:
            client_socket.send(b'Brak danych.\n')

        # Zamknięcie połączenia z klientem
        client_socket.close()
        print('Połączenie z klientem zakończone.')

except Exception as e:
    print('Wystąpił błąd:', e)
    server_socket.close()
    sys.exit()