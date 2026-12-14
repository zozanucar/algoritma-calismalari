# 009 - Sıralı Dizileri Birleştir (Merge Sorted Array)

**Kaynak:** [LeetCode 88 - Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)
**Konu:** İki işaretçi, sıralı birleştirme
**Zorluk:** Kolay

## Soru

Küçükten büyüğe sıralı iki liste veriliyor: `nums1` ve `nums2`. `nums1`'in uzunluğu `m + n`. İlk `m` elemanı gerçek sayılar, son `n` elemanı `0` ile doldurulmuş boş yerler. `nums2`'yi `nums1`'in içine sıralı kalacak şekilde, yerinde birleştir.

```
nums1 = [1, 2, 3, 0, 0, 0], m = 3
nums2 = [2, 5, 6],          n = 3
sonuç → [1, 2, 2, 3, 5, 6]
```

## Çözüm fikri

Baştan yerleştirmeye çalışınca `nums1`'deki sayıların üzerine yazılır. Bu yüzden **sondan** başlanır, çünkü `nums1`'in sonu boş.

Üç işaretçi kullanılır:

- `i`: `nums1`'deki son gerçek sayı.
- `j`: `nums2`'deki son sayı.
- `write`: `nums1`'de yazılacak son boş yer.

Her adımda `nums1[i]` ve `nums2[j]`'den **büyük olan** `write` konumuna yazılır ve o işaretçi bir sola kayar. `nums2` bitince (`j < 0`) durulur. `nums1`'de kalanlar zaten doğru yerdedir.

**Örnek:** `nums1 = [1, 2, 3, 0, 0, 0]`, `nums2 = [2, 5, 6]`

| Adım | nums1[i] | nums2[j] | Yazılan | write | nums1 (sonra) |
|---|---|---|---|---|---|
| 1 | 3 | 6 | 6 | 5 | `1 2 3 0 0 6` |
| 2 | 3 | 5 | 5 | 4 | `1 2 3 0 5 6` |
| 3 | 3 | 2 | 3 | 3 | `1 2 3 3 5 6` |
| 4 | 2 | 2 | 2 (nums2) | 2 | `1 2 2 3 5 6` |
| 5 | - | j < 0 | dur | | `1 2 2 3 5 6` |

## Karmaşıklık

- **Zaman:** O(m + n). Her eleman bir kez yazılıyor.
- **Bellek:** O(1). Yeni liste yok.

## Öğrendiğim şey

- Yerinde birleştirmede boş yer sondaysa, sondan doldurmak üzerine yazma sorununu çözer.
- Döngü koşulu `j >= 0`. `nums2` bitince `nums1`'in kalanı zaten yerindedir.
- `i >= 0` kontrolü unutulursa `nums1`'in gerçek sayıları bittiğinde `nums1[-1]` okunur ve sonuç bozulur.
