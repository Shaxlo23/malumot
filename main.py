son=float(input("biror son kirit: "))
if son > 0:
    print("Bu musbat son.")
elif son < 0:
    print("Bu manfiy son.")
else:
    print("Narmalni son yoz.")
yosh=int(input("Yoshingizni kiriting: "))
if yosh < 18:
    print("Yoshingiz yetarli emas.")
elif yosh > 18:
    print("Xush kelibsiz!")
son1=int(input("Son kiriting: "))
son2=int(input("Son kiriting: "))
if son1 > 0 and son2 > 0:
    if son1 > son2:
        print("Son1 son2 dan katta.")
    elif son1 < son2:
        print("Son1 son2 dan kichik.")
    else:
        print("Ikkalasi teng.")
#Foydalanuvchidan 5 ta baho olib, ularning umumiy bahosini hisoblash (not operatori yordamida)
login = (input("login parolingizni kiriting: "))
kod = int(input("parolingizni kiriting: "))
if login == "Shahlo" and kod == 20130923:
    print("Tizimga xush kelibsiz!")
else:
    print("Xato login yoki parol.")