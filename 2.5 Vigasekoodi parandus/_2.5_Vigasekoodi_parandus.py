#coding: cp1257

try:
    print("Suurim arv")
    a = float(input("Sisesta 1. arv => "))
    b = float(input("Sisesta 2. arv => "))
    c = float(input("Sisesta 3. arv => "))

    if a >= b and a >= c:
        print("Suurim on", a)
    elif b >= a and b >= c:
        print("Suurim on", b)
    else:
        print("Suurim on", c)

    print()
    print("Valuutavahetus")
    summa = float(input("Sisesta summa eurodes => "))
    valuuta = input("Sisesta valuuta (USD/GBP) => ").upper()

    if valuuta == "USD":
        print("Saad", round(summa * 1.08, 2), "USD")
    elif valuuta == "GBP":
        print("Saad", round(summa * 0.85, 2), "GBP")
    else:
        print("Tundmatu valuuta")

    print()
    print("Jõusaali kuutasu")
    vanus = int(input("Sisesta vanus => "))
    tudeng = input("Kas oled tudeng (jah/ei)? => ").lower()

    if vanus < 16:
        print("Alla 16-aastased jõusaali ei pääse")
    elif tudeng == "jah":
        print("Kuutasu: 25 €")
    elif vanus >= 65:
        print("Kuutasu: 20 €")
    else:
        print("Kuutasu: 40 €")

except ValueError:
    print("Vigane sisend! Palun sisesta arv.")

#Rida 4 lisasin õiged jutumärgid
#Rida 5 lisasin float(), sest input() tagastab teksti, vaja on arvulist andmetüüpi.
#Rida 6 lisasin sulgeva sulu
#Rida 9 asendasin or-i and-iga, sest a peab olema suurem  või võrdne mõlema ülejäänud arvuga ja lisasin ka tingimuse lõppu puuduva kooloni.
#Rida 14 parandasin taande, print peab olema else-ploki sees
#Rida 19 lisasin .upper(), et saaks valuuta sisestada suurte ja väikeste tähtedega
#Rida 21 eemaldasin and tingimuse, sest valuuta ei saa olla korraga USD ja usd
#Rida 22 asendasin liitmise korrutamisega.
#Rida 23 Asendasin = märgi ==, sest on vaja väärtusi võrrelda
#Rida 32 lisasin .lower(), et programm võtaks vastu vastuseid JAH ja Jah
#Rida 34 Asendasin vigase =< märgi tingimusega < 16, sest alla selle ei tohi jõusaali minna
#Ridade 35 ja 36 vahelt võtsin ära algse vanus >= 16 tingimuse, sest see takistaks tudengi ja pensionääri sooduka kontrolli 
#Rida 36 asendasin else if-i elif-iga, sest see on see mida pythonis kasutatakse
#Rida 40 lisasin puuduva kooloni
#Rida 41 Lisasin sulgeva sulu
#Read 3 ja 42-43 lisasin try/except ValueError, et progamm ei jookseks kohe errorisse kui sisestada arvu asemel tekst . 