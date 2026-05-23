from abc import ABC, abstractmethod
from datetime import datetime


# =========================
# JÁRATOK
# =========================

class Jarat(ABC):
    def __init__(self, jaratszam, celallomas, jegyar):
        self.__jaratszam = jaratszam
        self.__celallomas = celallomas
        self.__jegyar = jegyar

    def get_jaratszam(self):
        return self.__jaratszam

    def get_celallomas(self):
        return self.__celallomas

    def get_jegyar(self):
        return self.__jegyar

    @abstractmethod
    def info(self):
        pass


class BelfoldiJarat(Jarat):
    def info(self):
        return f"Belföldi járat - {self.get_jaratszam()} - {self.get_celallomas()}"


class NemzetkoziJarat(Jarat):
    def info(self):
        return f"Nemzetközi járat - {self.get_jaratszam()} - {self.get_celallomas()}"


# =========================
# JEGYFOGLALÁS
# =========================

class JegyFoglalas:
    def __init__(self, nev, jarat, datum):
        self.__nev = nev
        self.__jarat = jarat
        self.__datum = datum

    def get_nev(self):
        return self.__nev

    def get_jarat(self):
        return self.__jarat

    def get_datum(self):
        return self.__datum

    def __str__(self):
        return (
            f"Név: {self.__nev} | "
            f"Járat: {self.__jarat.get_jaratszam()} | "
            f"Célállomás: {self.__jarat.get_celallomas()} | "
            f"Dátum: {self.__datum} | "
            f"Ár: {self.__jarat.get_jegyar()} Ft"
        )


# =========================
# LÉGITÁRSASÁG
# =========================

class LegiTarsasag:
    def __init__(self, nev):
        self.__nev = nev
        self.__jaratok = []
        self.__foglalasok = []

    def jarat_hozzaadas(self, jarat):
        self.__jaratok.append(jarat)

    def foglalas_hozzaadas(self, foglalas):
        self.__foglalasok.append(foglalas)

    def foglalasok_listazasa(self):
        if not self.__foglalasok:
            print("Nincs foglalás.")
            return

        for i, foglalas in enumerate(self.__foglalasok, start=1):
            print(f"{i}. {foglalas}")

    def jarat_kereses(self, jaratszam):
        for jarat in self.__jaratok:
            if jarat.get_jaratszam() == jaratszam:
                return jarat
        return None

    def jegy_foglalas(self, nev, jaratszam, datum):

        jarat = self.jarat_kereses(jaratszam)

        if jarat is None:
            raise ValueError("Nincs ilyen járat!")

        # dátum validáció
        try:
            foglalasi_datum = datetime.strptime(datum, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Hibás dátumformátum! (ÉÉÉÉ-HH-NN)")

        if foglalasi_datum < datetime.now():
            raise ValueError("Múltbeli dátumra nem lehet foglalni!")

        foglalas = JegyFoglalas(nev, jarat, datum)
        self.__foglalasok.append(foglalas)

        return jarat.get_jegyar()

    def foglalas_lemondasa(self, index):

        if index < 0 or index >= len(self.__foglalasok):
            raise IndexError("Nem létező foglalás!")

        torolt = self.__foglalasok.pop(index)

        return torolt


# =========================
# ADATOK ELŐTÖLTÉSE
# =========================

legitarsasag = LegiTarsasag("Python Air")

j1 = BelfoldiJarat("B101", "Budapest", 15000)
j2 = BelfoldiJarat("B202", "Debrecen", 12000)
j3 = NemzetkoziJarat("N303", "London", 85000)

legitarsasag.jarat_hozzaadas(j1)
legitarsasag.jarat_hozzaadas(j2)
legitarsasag.jarat_hozzaadas(j3)

# 6 előre betöltött foglalás
elore_foglalasok = [
    ("Kiss Anna", j1, "2026-06-01"),
    ("Nagy Péter", j2, "2026-06-03"),
    ("Szabó Erika", j3, "2026-06-05"),
    ("Tóth Gábor", j1, "2026-06-10"),
    ("Varga Júlia", j2, "2026-06-12"),
    ("Molnár Dávid", j3, "2026-06-15"),
]

for nev, jarat, datum in elore_foglalasok:
    legitarsasag.foglalas_hozzaadas(
        JegyFoglalas(nev, jarat, datum)
    )


# =========================
# FELHASZNÁLÓI FELÜLET
# =========================

def menu():
    while True:

        print("\n===== REPÜLŐJEGY FOGLALÁSI RENDSZER =====")
        print("1 - Jegy foglalása")
        print("2 - Foglalás lemondása")
        print("3 - Foglalások listázása")
        print("4 - Kilépés")

        valasztas = input("Választás: ")

        try:

            if valasztas == "1":

                nev = input("Név: ")
                jaratszam = input("Járatszám: ")
                datum = input("Dátum (ÉÉÉÉ-HH-NN): ")

                ar = legitarsasag.jegy_foglalas(
                    nev,
                    jaratszam,
                    datum
                )

                print(f"Sikeres foglalás! Ár: {ar} Ft")

            elif valasztas == "2":

                legitarsasag.foglalasok_listazasa()

                index = int(input("Melyik foglalást törlöd?: ")) - 1

                torolt = legitarsasag.foglalas_lemondasa(index)

                print("Foglalás törölve:")
                print(torolt)

            elif valasztas == "3":

                legitarsasag.foglalasok_listazasa()

            elif valasztas == "4":

                print("Kilépés...")
                break

            else:
                print("Érvénytelen menüpont!")

        except Exception as e:
            print(f"Hiba: {e}")


# =========================
# PROGRAM INDÍTÁSA
# =========================

menu()