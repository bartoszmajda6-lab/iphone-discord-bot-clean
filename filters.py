import re

BANNED_WORDS = [
    "wyśl", "kontakt tylko", "pisz na", "instagram", "facebook",
    "messenger", "telegram", "whatsapp", "umowa poza",
    "nie sprzedaj", "nie kupuj", "pęk", "zbity",
    "na części", "do naprawy", "nie działa",
    "face id", "blokada"
]

def has_banned_words(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in BANNED_WORDS)