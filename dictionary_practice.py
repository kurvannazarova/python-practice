#14.03.2026
# 1-AMALIYOT
python_words = {
    'integer': 'butun son', 
    'float': "o'nlik son",
    'string': 'matn',
    'list': "ro'yxat",
    'tuple': "o'zgarmas ro'yxat",
    'dictionary': "lug'at",
    'boolean': 'mantiqiy qiymat',
    'if': 'agar',
    'else': 'aks holda',
    'elif': 'aks holda agar',

}
text = input("Kalit so'zni kiriting: ")
print(python_words.get(text))
if python_words.get(text) == None:
    print("Bunday so'z topilmadi.")
else:
    print(python_words.get(text))

# # 2-AMALIYOT
# country_capitals = {
#     'Uzbekistan': 'Tashkent',
#     'Russia': 'Moscow',
#     'USA': 'Washington D.C.',
#     'France': 'Paris',
#     'Germany': 'Berlin',
#     'Italy': 'Rome',
#     'Spain': 'Madrid',
#     'China': 'Beijing',
#     'Japan': 'Tokyo',
#     'India': 'New Delhi',
# }
# print(country_capitals)
# # 3-AMALIYOT
# print("Qaysi davlatning poytaxtini bilishni xohlaysiz? ")
# country = input("Davlat nomini kiriting: ")
# capital = country_capitals.get(country)
# if capital:
#     print(f"{country}ning poytaxti {capital}.")
# else:
#     print(f"Kechirasiz, {country} haqida ma'lumot topilmadi.")

