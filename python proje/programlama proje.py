
sayi1 = float(input("Birinci sayıyı gir: "))
islem = input("İşlemi gir (+, -, *, /): ")
sayi2 = float(input("İkinci sayıyı gir: "))

if islem == "+":
    print("Sonuç:", sayi1 + sayi2)

elif islem == "-":
    print("Sonuç:", sayi1 - sayi2)

elif islem == "*":
    print("Sonuç:", sayi1 * sayi2)

elif islem == "/":
    print("Sonuç:", sayi1 / sayi2)

else:
    print("Geçersiz işlem!")