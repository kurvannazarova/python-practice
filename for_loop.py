#TAKRORLANISH OPERATORLARI
# loop - sikl
# 1. for loop
# 2. while loop
# students = ['Elbek', 'Maftuna', "G'ulomjon", 'Mahliyo', 'Dilbek']
# for student in students:
#     print(student)

# for guest in students:
#     print(f'Hurmatli {guest}, sizni interviewga taklif qilmoqchiman.')
#     print('Hurmat bilan Al-Xorazmiy vorislari.')

#Sonlar bilan ishlash
# even_numbers = list(range(2, 51, 2))
# print(even_numbers)

#
# sonlar = list(range(1, 11))
# for son in sonlar:
#     print(f'{son} ning kvadrati {son ** 2} ga teng')


#1 dan 100 gacha chiqarish
# sonlar2 = list(range(1, 100))
# for son in sonlar2:
#     print(son)
# for son in range(1, 100):
#     print(son)

#Ro'yhat elementlarini index orqali olish
# for index in range(len(sonlar2)):
#     print(index)
#     print(sonlar2[index])

#
# for son in list(range(1, 11)):
#     print(f'{son} ning kvadrati {son ** 2} ga teng')

#AMALIYOT
# number_of_friends = int(input("Do'stlaringiz sonini kiriting: "))
# friends = []
# if (number_of_friends == 0):
#     print("Sizning do'stlaringiz yo'qmi?")

# else:
#     for n in range(number_of_friends):
#         friend = input(f"{n + 1}-do'stingizning ismini kiriting: ")
#         friends.append(friend)

#     print(friends)

#
# s = 0
# numbers = [12, 5, 18, 25, 23]
# for number in numbers:
    # print(number)
    # x += 5 => x = x + 5
    # s += number
    # print(s)

# 1dan 50gacha toq sonlar yig'indisi
# summa = 0
# for son in range(1, 50, 2):
#     summa += son

# print(summa)

#
# import math
# k = 1
# numbers = [12, 5, 18, 25, 23, 88]
# # o'rtacha qiymati = s / length
# for number in numbers:
#     s += number

# average_value = s / len(numbers)
# print(average_value)
#o'rta geometrik
# for number in numbers:
#     k *= number
# l = len(numbers)
# a = math.pow(k, 1 / l)
# print(a)


#1 dan 20 gacha bo'lgan juft sonlar o'rta arifmetigini topish
# numbers = list(range(2, 20, 2))
# for number in numbers:
#     s += number

# average_value = s / len(numbers)
# print(average_value)

# n! = 1 * 2 * 3 * ... (n - 1) * n
# k = 1
# for son in range(1, 20):
#     k *= son => k * son

# print(k)


#VAZIFA
# k =1
# s = 0
# even_numbers = list(range(2, 21, 2))
# for number in even_numbers:
#     k *= number
#     s += number

# answer = k / s
# print(answer)

#21.02.2026

# s = 0
# counter = 0
# numbers = [7, 97, -58, 90]
# for number in numbers:
#     if number % 2 == 0:
#         s += number
#         counter += 1
        
# print(s / counter)

#
# numbers = [97, 97, -92, 14, 22]
# for number in numbers:
#     if number % 2 == 0 or number % 5 == 0 or number % 3 == 0:
#         s += number

# print(s)

#BAJARILMAGAN VAZIFAM
# 115
# numbers = [85, 15, 57, 68, 18, 67, 7, 45, 69, 21, 1, 5, 98, 34]
# m = int(input("m sonini kiriting: "))
# s = 0
# for number in numbers:
#     if number < m:
#         s += number ** 2

# print(s)

# 122
# sonlar = [44, 59, -75, 73]
# s = 0
# p = 0
# for son in sonlar:
#     p += son ** 2
#     s += son

# ortacha_qiymat = s / len(sonlar)
# print(p)
# print(ortacha_qiymat)

#24.02.2026
#126
import math
# nums = [7, 24, -5, 23, 99, -3, 24, 51]
# s = 0
# for num in nums:
#     s += num
# lenght = len(nums)
# average_value = s / lenght
# log_value = math.log(average_value)

# for index in range(lenght):
#     if nums[index] < 0:
#         nums[index] = log_value

# print(nums)

# 127 <= HOMEWORK

# 123
nums = [3, 17, -59]
#plan: 1) juft o'rinli elementlar 2) 1ni yig'indisi 3) toq qiymatli elementlar 4) 3ni 2ga bo'lish
s = 0
for index in range(len(nums)):
    if (index + 1) % 2 == 0:
        s += nums[index]

for num in nums:
    if num % 2 == 1:
        print(num / s, " ")


