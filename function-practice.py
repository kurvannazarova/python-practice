# Amaliyot
# # 1 
# def tugilgan_yilni_topish(ism,yosh)
#      yil = 2026 - yosh
#      print(f"{ism},{yil} yilda tug`ilgansiz")
# ism = input("Ismingizni kiriting: ")
# yosh = int(input("Yoshingizni kiriting: "))
# tugilgan_yilni_topish(ism, yosh)

# # 2
# def kvadrat_kub_hisobla(son):
#     kvadrat = son ** 2
#     kub = son ** 3
#     print(f"{son} ning kvadrati: {kvadrat}, kubi: {kub}")
# son = int(input("Son kiriting: "))
# kvadrat_kub_hisobla(son)

# # 3
# son = int(input("Son kiriting: "))
# def tekshir_son(son):
#     if son % 2 == 0:
#         print("bu son juft")
#     else:
#         print("bu son toq")

# 4.
# def solishtirish(a, b):
#     if a > b:
#         print(f"{a} katta {b} dan")
#     elif a < b:
#         print(f"{a} kichik {b} dan")
#     else:
#         print(f"{a} va {b} teng")
# solishtirish(5, 10) 
# solishtirish(10, 5)
# solishtirish(7, 7)

# 5.
# def daraja_hisobla(son, daraja):
#     natija = son ** daraja
#     print(f"{son} ning {daraja} darajasi: {natija}")
# son = int(input("Son kiriting: "))
# daraja = int(input("Daraja kiriting: "))  
# daraja_hisobla(son, daraja)

#7 
def sonni_bol(son):
    for s in range(2, 11):
        if son % s == 0:
            print(f"{son} {s} ga qoldiqsiz bo'linadi")

a = int(input("Son kiriting: "))
sonni_bol(a)
