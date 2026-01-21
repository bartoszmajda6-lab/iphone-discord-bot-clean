import os

# Pobiera token bota z Railway (nie zapisuj tokena w pliku!)
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

# ID kanału Discord, w którym bot będzie działał
CHANNEL_ID = 123456789012345678  # podmień na swój numer kanału, liczba bez cudzysłowów

# Częstotliwość sprawdzania (w sekundach)
SCAN_INTERVAL = 300  # 5 minut

# Ceny modeli i nazwy
MODELS = {
    "iphone 14 pro": 1900,
    "iphone 15": 1700,
    "iphone 15 pro": 2300,
    "iphone 16": 2100,
}

# Minimalny procent baterii do powiadomienia
MIN_BATTERY = 80  # %