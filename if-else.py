#
# age = int(input("Yoshingizni kiriting: "))
# if age > 18:
#     print("Kirish huquqiga egasiz")
# else:
#     print("Siz hali yoshsiz")

#
# ball = 86 
# if ball < 56:
#     print("Siz imtihondan o'ta olmadingiz")
# else:
#     print("Siz imtihondan o'tdingiz")

#
# age = int(input("Yoshingizni kiriting: "))
# if age >= 16:
#     print("Siz passport olishingiz mumkin.")
# else:
#     print("Siz passport ololmaysiz.")

#
# number = int(input("Son kiriting: "))
# if number > 0:
#     print("Bu musbat son.")
# else:
#     print("Bu manfiy son.")

#
# number = int(input("Son kiriting: "))
# if number % 2 == 0:
#     print("Bu juft son.")
# else:
#     print("Bu toq son.")

#AMALIYOT
# son = int(input("Son kiriting: "))
# if son % 2 == 0 and son % 3 == 0:
#     print("Bu son 6ga bo'linadi.")
# else:
#     print("Bu son 6ga bo'linmaydi.")

# 
# a = int(input("Uchburchakning 1-tomonini kiriting: "))
# b = int(input("Uchburchakning 2-tomonini kiriting: "))
# c = int(input("Uchburchakning 3-tomonini kiriting: "))
# if a + b > c and a + c > b and b + c > a:
#     print("Uchburchak yasab bo'ladi.")
# else:
#     print("Uchburchak yasab bo'lmaydi.")

#034-topshiriq
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))
# if a < b < c:
#     print("YES")
# else:
#     print("NO")

#036-topshiriq
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# if a > b:
#     print(a)
# else:
#     print(a, b)

#037-topshiriq
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# if a <= b:
#     a = 0 
#     print(a, b)
# else:
#     print(a, b)

#035-topshiriq
# import math
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))
# if a >= b >= c:
#     print(a * 2, b * 2, c * 2)
# else:
#     print(math.fabs(a), math.fabs(b), math.fabs(c))

#039-topshiriq
# x = int(input("1-sonni kiriting: "))
# y = int(input("2-sonni kiriting: "))
# if x > y:
#     x = 2 * (x * y)
#     y = (x + y) / 2
#     print(x, y)
# else:
#     x = (x + y) / 2
#     y = 2 * (x * y)
#     print(x, y)

#38-topshiriq
# x = float(input("1-sonni kiriting: "))
# y = float(input("2-sonni kiriting: "))
# z = float(input("3-sonni kiriting: "))
# if 1 <= x <= 3:
#     print(x)
# if 1 <= y <= 3:
#     print(y)
# if 1 <= z <= 3:
#     print(z)

#40-topshiriq
# x = int(input("1-sonni kiriting: "))
# y = int(input("2-sonni kiriting: "))
# z = int(input("3-sonni kiriting: "))
# if x > 0:
#     x = x ** 2
# if y > 0:
#     y = y ** 2
# if z > 0:
#     z = z ** 2
#     print(x, y, z)

#31-topshiriq
# x = float(input("1-sonni kiriting:"))
# y = float(input("2-sonni kiriting:"))
# print(max(x, y), min(x, y))

#32-topshiriq
# x = float(input("1-sonni kiriting:"))
# y = float(input("2-sonni kiriting:"))
# z = float(input("3-sonni kiriting:"))
# print(max(x, y, z), min(x, y, z))

#33-topshiriq
# x = float(input("1-sonni kiriting:"))
# y = float(input("2-sonni kiriting:"))
# z = float(input("3-sonni kiriting:"))
# print(max(x + y + z, x, y, z), min(x + y / 2, x, y, z) ** 2) 

#42-topshiriq
a = float(input("1-sonni kiriting:"))
b = float(input("2-sonni kiriting:"))
c = float(input("3-sonni kiriting:"))
d = float(input("4-sonni kiriting:"))
max = max(a, b, c, d)
min = min(a, b, c, d)
if a <= b <= c <= d:
    a = b = c = d = max
else:
    a = b = c = d = min
    print(a, b, d, c)