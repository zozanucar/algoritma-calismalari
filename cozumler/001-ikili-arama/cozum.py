def ikili_arama(liste, hedef):
    """Sıralı listede hedefi arar. Bulursa indeksini, bulamazsa -1 döndürür."""
    sol = 0
    sag = len(liste) - 1

    while sol <= sag:
        orta = (sol + sag) // 2

        if liste[orta] == hedef:
            return orta            # bulduk
        elif liste[orta] < hedef:
            sol = orta + 1         # hedef sağda, sol yarıyı at
        else:
            sag = orta - 1         # hedef solda, sağ yarıyı at

    return -1                      # arama alanı bitti, hedef yok


if __name__ == "__main__":
    sayilar = [3, 8, 12, 17, 23, 31, 40, 52, 66, 79]

    print(ikili_arama(sayilar, 31))   # 5
    print(ikili_arama(sayilar, 3))    # 0  (ilk eleman)
    print(ikili_arama(sayilar, 79))   # 9  (son eleman)
    print(ikili_arama(sayilar, 25))   # -1 (listede yok)
    print(ikili_arama([], 5))         # -1 (boş liste)
