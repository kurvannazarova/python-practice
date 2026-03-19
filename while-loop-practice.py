#10.03.2026y
#1-masala
savol = "Yaxshi ko'rgan kitobingizni kiriting kiriting."
savol += "(dasturni to'xtatish uchun 'stop' deb yozing): "
kitob = ""
while kitob != 'stop':
    kitob = input(savol)
    if kitob != 'stop':
        print(kitob)
    else:
        print("Dastur ishlashdan to'xtadi.")
#2-masala
savol = "Yoshingizni kiriting, chipta narxini aytamiz: "

while True:
    print("Agar, 'exit' yoki 'quit' deb yozsangiz, dastur to'xtaydi!")
    yosh = input(savol)
    if yosh == 'exit' or yosh == 'quit':
        print("Dastur to'xtadi.")
        break

    yosh = int(yosh)
    if yosh < 7:
        print("2000 so'm")
    elif yosh >= 7 and yosh < 18:
        print("3000 so'm")
    elif yosh >= 18 and yosh < 65:
        print("10000 so'm") 
    else:
        print("Chipta bepul")

# 

