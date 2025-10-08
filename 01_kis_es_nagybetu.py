"""
1️⃣ Kis- és nagybetűssé alakítás – névformázás
Feladat: Kérj be egy felhasználónevet a regisztrációhoz, majd jelenítsd meg háromféleképpen:
nagybetűs (pl. címkén vagy azonosítóban),


kisbetűs (pl. email összehasonlításhoz),


csak az első betű nagy (személyes üdvözlésnél).
"""
user = input("Add meg a felhasználó neved! ")
nagybetus = user.upper()
kisbetus = user.lower()
kezdobetus = user.capitalize()
print(f"Nagy betűs: {nagybetus}")
print(f"Kis betűs: {kisbetus}")
print(f"Nagy kezdő betűs: {kezdobetus}")