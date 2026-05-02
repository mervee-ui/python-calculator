print("mini hesap makinesi başladı")

while True:

    cıkıs = input("çıkmak istiyorsan ' q ' yaz, devam için Enter:")
    if cıkıs == "q":
         break
    
    sayı1 = int(input("1.sayı:"))
    sayı2 = int(input("2.sayı:"))


    
    islem = input("işlem seç ( + , - , * , / ) ")


    if islem == "+":
         sonuc = sayı1 + sayı2

    elif islem == "-":
          sonuc = sayı1 - sayı2

    elif islem == "*":
          sonuc = sayı1 * sayı2

    elif islem == "/":
         if sayı2 == 0:
             print("0'a bölünemez!")
             continue
         sonuc = sayı1 /sayı2

    else:
         print("geçersiz işlem")
         continue
    
    print(f"sonuç: {sayı1} {islem} {sayı2} = {sonuc}")

    
    