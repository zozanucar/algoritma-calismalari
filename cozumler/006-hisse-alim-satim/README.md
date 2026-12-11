# 006 - Hisse Alım-Satımı için En İyi Zaman (Best Time to Buy and Sell Stock)

**Kaynak:** [LeetCode 121 - Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
**Konu:** Tek geçişte en iyi değer (one pass)
**Zorluk:** Kolay

## Soru

`prices[i]` hissenin i. gündeki fiyatı. Bir gün al, daha sonraki bir gün sat. En yüksek kârı döndür, kâr mümkün değilse `0` döndür.

## Çözüm fikri

Liste bir kez gezilir ve iki değer tutulur:

- `min_price`: Bugüne kadar görülen en düşük fiyat, yani en iyi alış günü.
- `best`: Bugüne kadar bulunan en yüksek kâr.

Her gün önce `min_price` güncellenir, sonra "bugün satsam ne kazanırdım?" (`price - min_price`) hesaplanır ve `best` güncellenir.

**Örnek:** `[7, 1, 5, 3, 6, 4]`

| Gün | Fiyat | min_price | Bugün satarsam | best |
|---|---|---|---|---|
| 0 | 7 | 7 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 2 | 5 | 1 | 4 | 4 |
| 3 | 3 | 1 | 2 | 4 |
| 4 | 6 | 1 | 5 | **5** |
| 5 | 4 | 1 | 3 | 5 |

## Karmaşıklık

- **Kaba kuvvet:** Her alış-satış ikilisini denemek O(n²).
- **Tek geçiş:** Zaman O(n), bellek O(1).

## Öğrendiğim şey

- En düşük ve en yüksek fiyatı ayrı ayrı bulmak yetmez, satış alıştan sonra olmalı. Bu yüzden en düşük fiyat gezerken güncellenir.
- `float("inf")` sonsuz büyük bir sayıdır. İlk karşılaştırmada her fiyat ondan küçük çıkar.
- `best` 0'dan başladığı için fiyat hep düşse de sonuç negatif olmaz.
