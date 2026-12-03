# 001 - İkili Arama (Binary Search)

**Kaynak:** [LeetCode 704 - Binary Search](https://leetcode.com/problems/binary-search/)
**Konu:** Arama, böl ve yönet
**Zorluk:** Kolay

## Soru

Küçükten büyüğe sıralı bir sayı listesi ve bir hedef sayı veriliyor. Hedef listede varsa indeksini, yoksa `-1` döndür.

## Çözüm fikri

Sözlükte kelime aramak gibi: listeyi baştan tek tek taramak yerine ortadaki elemana bakılır.

1. `sol` listenin başını, `sag` sonunu gösterir.
2. Ortadaki eleman hedefse indeksi döndürülür.
3. Ortadaki eleman hedeften küçükse hedef sağ yarıdadır, `sol = orta + 1` yapılır.
4. Büyükse hedef sol yarıdadır, `sag = orta - 1` yapılır.
5. `sol`, `sag`'ı geçerse bakılacak alan kalmamıştır, `-1` döndürülür.

**Örnek:** `[3, 8, 12, 17, 23, 31, 40, 52, 66, 79]` içinde 31 aranıyor.

| Adım | sol | sag | orta | liste[orta] | Karar |
|---|---|---|---|---|---|
| 1 | 0 | 9 | 4 | 23 | 31 > 23 → sağa git |
| 2 | 5 | 9 | 7 | 52 | 31 < 52 → sola git |
| 3 | 5 | 6 | 5 | 31 | Bulundu ✅ |

## Karmaşıklık

- **Zaman:** O(log n). Her adımda arama alanı yarıya iniyor. 1 milyon elemanda en fazla 20 adım.
- **Bellek:** O(1). Sadece `sol`, `sag`, `orta` değişkenleri kullanılıyor.

## Öğrendiğim şey

- Döngü koşulu `sol <= sag` olmalı. `<` yazılırsa tek eleman kaldığında ona bakılmadan çıkılır.
- `sol = orta` değil `orta + 1` olmalı, yoksa bazı durumlarda sonsuz döngü oluşur.
- İkili arama sadece **sıralı** listede çalışır.
