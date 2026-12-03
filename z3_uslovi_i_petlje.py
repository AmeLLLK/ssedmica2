# =============================================================
# ZADATAK 3: Uslovi i petlje   (~10 minuta)
# =============================================================
import random

# a) Korisnik unese broj bodova (0-100). Ispiši ocjenu:
#      0-54 -> 5,  55-64 -> 6,  65-74 -> 7,
#      75-84 -> 8, 85-94 -> 9,  95-100 -> 10

bodovi = int(input("Unesi broj bodova (0-100): "))

if 0 <= bodovi <= 54:
    ocjena = 5
elif 55 <= bodovi <= 64:
    ocjena = 6
elif 65 <= bodovi <= 74:
    ocjena = 7
elif 75 <= bodovi <= 84:
    ocjena = 8
elif 85 <= bodovi <= 94:
    ocjena = 9
elif 95 <= bodovi <= 100:
    ocjena = 10
else:
    ocjena = "Nevažeći unos (bodovi moraju biti između 0 i 100)"

print(f"Ocjena: {ocjena}")

# b) Pomoću for petlje izračunaj sumu svih PARNIH brojeva od 1 do 100.
#    (Rezultat treba biti 2550)

suma_parnih = 0
for broj in range(1, 101):
    if broj % 2 == 0:
        suma_parnih += broj

print(f"Suma svih parnih brojeva od 1 do 100 je: {suma_parnih}")

# c) MINI IGRA "Pogodi broj"
#    Računar zamisli broj od 1 do 20 (već napisano ispod).
#    Pomoću while petlje traži od korisnika da pogađa dok ne pogodi.
#    Nakon svakog pokušaja ispiši "Više!" ili "Manje!".
#    Na kraju ispiši iz koliko pokušaja je pogodio.

tajni_broj = random.randint(1, 20)
pokusaji = 0
pogodjeno = False

print("\n--- IGRA: Pogodi broj (1 do 20) ---")

while not pogodjeno:
    korisnikov_unos = int(input("Unesi svoj pokušaj: "))
    pokusaji += 1

    if korisnikov_unos < tajni_broj:
        print("Više!")
    elif korisnikov_unos > tajni_broj:
        print("Manje!")
    else:
        pogodjeno = True
        print(f"Bravo! Pogodio si tajni broj {tajni_broj} iz {pokusaji}. pokušaja.")