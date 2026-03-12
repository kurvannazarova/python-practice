#1
# ismlar = ["Dilnura", "Ra'no", "Maftuna"]
# print(f"Assalomu alekum {ismlar[0]}, ertaga maktabga borasanmi?\n{ismlar[1]} kitobimni olib kelishni unutma!\nBugun darsga {ismlar[2]} kelmadi")

#2
# sonlar = [30, 9, -2, -10, 0.1, 1.3]
# print(sonlar[0] / sonlar[2])
#
# sonlar[3] = 44
# print(sonlar)
#
# sonlar.append(123)
# sonlar.insert(2, 345)
#
# sonlar.remove(sonlar[5])
# print(sonlar)

#3
# historical_people = ["Uvaysiy", "Ogahiy", "Zahiriddin Muhammad Bobur"]
# modern_people = ["Said Ahmad", "O'tkir Hoshimov", "Chingiz Aytmatov"]
# deleted_element1 = historical_people.pop(2)
# deleted_element2 = modern_people.pop(0)
# print(f"Men {deleted_element1} va {deleted_element2}larning asarlarini qiziqib o'qiyman")

#list.sort() - alifbo bo'yicha tartiblaydi
# friends = ['mahliyo', 'nodira', 'dilmira', 'lobar', 'zebo']
# friends.sort()
# print(friends)
# friends.sort(reverse=True) 
# print(friends)

#sorted() function
# sorted_list = sorted(friends)
# print(sorted_list)

#list_reverse()
# friends.reverse
# print(friends)


#list() -> function
# users = ['taehyung', 'hyunjin', 'felix', 'niki']
# cars = list(("bmw", "audi", "porsche", "ford"))
# print(cars)

# range -> ma'lum bir oraliqdagi sonlarni shakllantirish uchun ushlatiladi.
# range -> start, stop, step(default value = 1)
# print(list(range(1, 10)))
# even_nums = list(range(2, 20, 2))
# print(even_nums)

#RO"YHAT USTIDA SODDA AMALLAR
# narxlar = [12000, 22500, 23456, 9800, 5600, 9934, 32874]
#min() / max() / sum()
# eng_arzoni = min(narxlar)
# eng_qimmati = max(narxlar)
# yigindi = sum(narxlar)
# print(eng_arzoni, eng_qimmati, yigindi)

#Ro'yhatni kesib olish
# students = ['taehyung', 'jungkook', 'rose', 'jisoo', 'pharita', 'hyunjin']
# students1 = students[2 : 5]
# print(students1)

#RO"YHATDAN NUSXA OLISH
#1. Shallow(sayoz) copy
# sonlar = [1, 5, -5, 12]
# sonlar2 = sonlar
# sonlar2.append(77)
# sonlar.insert(2, -8)
# print(sonlar2)
# print(sonlar)
#1. Deep copy
# sonlar3 = sonlar[:]
# sonlar3.append(6)
# print(sonlar3)
# print(sonlar)

#deep copy using copy library
import copy
original_list = [1, 2, [3, 4], 5]
deep_copy = copy.deepcopy(original_list)

deep_copy[2].append(99)
print(deep_copy)
print(original_list)

#BAJARILMAGAN VAZIFA
sonlar = list(range(120, 1200, 2))
print(sonlar)
#boshidan 20 ta element
print(sonlar[ : 20])
#oxirian 20 ta element
print(sonlar[-20 :])
#o'rtasidan 20 ta element
lenght = len(sonlar)
