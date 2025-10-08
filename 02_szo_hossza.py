"""
2️⃣ Szóhossz meghatározása – tweet vagy SMS ellenőrzés
Feladat: Kérj be egy üzenetet a felhasználótól, majd írd ki, hány karakterből áll. Hasznos lehet például Twitter/SMS hosszkorlátozás ellenőrzéséhez.
"""
user = input("Adj meg egy üzenetet! ")
uzenet_hossza = len(user)
print(uzenet_hossza)