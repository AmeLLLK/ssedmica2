# =============================================================
# ZADATAK 4: Funkcije   (~8 minuta)
# =============================================================

# a) Napiši funkciju prosjek(lista) koja vraća prosjek brojeva u listi.
#    Ako je lista prazna, neka vrati 0.
def prosjek(lista):
    if not lista:
        return 0
    return sum(lista) / len(lista)


# b) Napiši funkciju je_paran(n) koja vraća True ako je n paran,
#    a False ako nije.
def je_paran(n):
    return n % 2 == 0


# c) Napiši funkciju ocjena(bodovi) koja vraća ocjenu prema
#    pravilima iz Zadatka 3a.
def ocjena(bodovi):
    if 0 <= bodovi <= 54:
        return 5
    elif 55 <= bodovi <= 64:
        return 6
    elif 65 <= bodovi <= 74:
        return 7
    elif 75 <= bodovi <= 84:
        return 8
    elif 85 <= bodovi <= 94:
        return 9
    elif 95 <= bodovi <= 100:
        return 10
    else:
        return "Nevažeći unos"


# d) Napiši funkciju samo_parni(lista) koja vraća NOVU listu
#    samo sa parnim brojevima. Iskoristi funkciju je_paran!
def samo_parni(lista):
    nova_lista = []
    for broj in lista:
        if je_paran(broj):
            nova_lista.append(broj)
    return nova_lista


# --- Testiranje (ne mijenjaj) -------------------------------
print(prosjek([8, 9, 10]))          # 9.0
print(prosjek([]))                  # 0
print(je_paran(4), je_paran(7))     # True False
print(ocjena(50), ocjena(78), ocjena(100))   # 5 8 10
print(samo_parni([1, 2, 3, 4, 5, 6]))        # [2, 4, 6]