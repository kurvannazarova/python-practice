#19.03.26.
# 1
pyhton_dict = {
    'integer': 'butun son',
    'float': "o'nlik son",  
    'string': 'matn',
    'boolean': 'mantiqiy qiymat',
    'list': "ro'yxat",
    'tuple': "o'zgarmas ro'yxat",
    'input': 'foydalanuvchi kiritishi',
    'print': 'natijani ekranga chiqarish',
    'if': 'agar',
    'for': 'uchun',
    'while': 'qachonki',
}
for key, value in sorted(pyhton_dict.items()):
    print(f"{key.title()} - {value}")

# 2
davlatlar = {
    "O'zbekiston": "Tashkent",
    "Rossiya": "Moskva",
    "AQSH": "Vashington",
    "Fransiya": "Parij",
    "Germaniya": "Berlin",
    "Italiya": "Rim",
    "Ispaniya": "Madrid",
    "Xitoy": "Pekin",
    "Yaponiya": "Tokio",
    "Qozog'iston": "Nur-Sulton",
}
print('Davlatlar: ')
for davlat in sorted(davlatlar.keys()):
    print(davlat.title())

print('Poytaxtlar: ')
for poytaxt in sorted(davlatlar.values()):
    print(poytaxt.title())

# 3
davlat = input("Davlat nomi: ").title()
if davlat in davlatlar:
    print(f"{davlat}ning poytaxti {davlatlar[davlat]}")
else:
    print("Bizda bunday ma'lumot yo'q")

