"""
5️⃣ Szó elejének/végének ellenőrzése – email ellenőrzés
Feladat: Kérj be egy email címet a regisztrációhoz, majd ellenőrizd, hogy Gmail-es-e.
"""
user = input("Add meg az email címed! ")
if "@gmail.com" in user:
    print("Az email gmail-es")
else "@gmail":
    print("Az email nem gmail-es")