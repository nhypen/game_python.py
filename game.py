import random

sekretna_liczba = random.randint(1,20)
proby = 5

print("Witaj w grze: Zgadnij liczbę!")
print("Myśle o liczbie od 1 do 20.")


while proby > 0:

    liczba = int(input("Podaj liczbę: "))

    if liczba == sekretna_liczba:
        print("Brawo! Zgadłeś liczbę!")
        break

    elif liczba < sekretna_liczba:
        print("Za mała liczba.")

    else:
        print("Za duża liczba.")

    proby = proby - 1
    print("Pozostało prób:", proby)

if proby == 0:
    print("Przegrałeś.")
    print("Poprawna liczba to:", sekretna_liczba)

print("Koniec gry.")
