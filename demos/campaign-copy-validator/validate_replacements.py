"""Lokalny przykład kontroli kopii kampanii. Wyłącznie fikcyjne dane, bez API."""
import csv
from pathlib import Path
import re
from urllib.parse import unquote


def sprawdz(oryginal, kopia, formy):
    klucze = sorted(formy, key=len, reverse=True)
    wzor = re.compile(r"(?<!\w)(?:" + "|".join(re.escape(x) for x in klucze) + r")(?!\w)", re.I)
    mapa = {k.casefold(): v for k, v in formy.items()}
    oczekiwane = wzor.sub(lambda m: mapa[m[0].casefold()], unquote(oryginal))
    tekst = unquote(kopia)
    if wzor.search(tekst):
        wynik = "Pozostała stara nazwa"
    elif tekst != oczekiwane:
        wynik = "Sprawdź odmianę lub inne zmiany"
    else:
        wynik = "OK"
    return oczekiwane, wynik


if __name__ == "__main__":
    formy = {"Warszawa": "Kraków", "Warszawy": "Krakowa",
             "Warszawie": "Krakowie", "warszawa-centrum": "krakow-centrum"}
    dane = [
        ("A", "Nagłówek", "Serwis w Warszawie", "Serwis w Krakowie"),
        ("A", "Słowo kluczowe", "[serwis Warszawa]", "[serwis Kraków]"),
        ("A", "Opis", "Dojazd do Warszawy", "Dojazd do Kraków"),
        ("B", "Link", "https://example.org/warszawa-centrum", "https://example.org/krakow-centrum"),
        ("B", "Nagłówek", "Biuro w Warszawie", "Biuro w Warszawie"),
        ("B", "Opis", "Kontakt w 24 h", "Kontakt w 24 h"),
    ]
    wynik = [(*r, *sprawdz(r[2], r[3], formy)) for r in dane]
    assert [r[-1] == "OK" for r in wynik] == [True, True, False, True, False, True]
    assert wynik[2][-2] == "Dojazd do Krakowa"
    assert wynik[4][-2] == "Biuro w Krakowie"
    with Path(__file__).with_name("sample-results.csv").open("w", encoding="utf-8-sig", newline="") as plik:
        zapis = csv.writer(plik, delimiter=";")
        zapis.writerow(["Próbka", "Pole", "Oryginał", "Kopia", "Oczekiwane", "Kontrola"])
        zapis.writerows(wynik)
    print("6 pol | 4 OK | 2 rozbieznosci")
