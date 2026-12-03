# =============================================================
# ZADATAK 5: Rječnici i skupovi - "Rođendani u grupi"  (~5 minuta)
# Veza sa predavanjem: Birthday Paradox
# =============================================================

rodjendani = [
    "03-14", "07-22", "11-05", "03-14", "01-30", "09-09",
    "12-25", "07-22", "05-17", "02-28", "10-10", "07-22",
    "04-01", "08-15", "06-06", "11-05", "03-03", "09-18",
]

# a) Koliko je ukupno rođendana u listi?
# TODO
print("Ukupno:", len(rodjendani))

# b) Koliko ima JEDINSTVENIH rođendana?  Savjet: set()
# TODO
jedinstveni = set(rodjendani)
print("Ukupno:", len(rodjendani), "| Jedinstvenih:", len(jedinstveni))

# c) Postoje li duplikati? Ispiši True/False.
# TODO
postoje_duplikati = len(rodjendani) != len(jedinstveni)
print("Postoje li duplikati:", postoje_duplikati)

# d) Pomoću rječnika (ili Counter-a) prebroj koliko se puta
#    pojavljuje svaki datum i ispiši SAMO datume koji se ponavljaju.
#    Očekivano:  03-14 -> 2 puta,  07-22 -> 3 puta,  11-05 -> 2 puta
# TODO
frekvencije = {}
for datum in rodjendani:
    frekvencije[datum] = frekvencije.get(datum, 0) + 1

print("\nDatumi koji se ponavljaju:")
for datum, broj in frekvencije.items():
    if broj > 1:
        print(f"{datum} -> {broj} puta")
# e) BONUS: Koliko je studenata rođeno u martu (mjesec "03")?
#    Savjet: datum[:2] daje mjesec
# TODO
broj_u_martu = 0
for datum in rodjendani:
    if datum[:2] == "03":
        broj_u_martu += 1

print(f"\nBroj studenata rođenih u martu: {broj_u_martu}")
