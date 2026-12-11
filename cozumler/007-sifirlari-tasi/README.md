# 007 - Sıfırları Sona Taşı (Move Zeroes)

**Kaynak:** [LeetCode 283 - Move Zeroes](https://leetcode.com/problems/move-zeroes/)
**Konu:** Yerinde (in-place) değiştirme, iki işaretçi
**Zorluk:** Kolay

## Soru

Listedeki bütün `0`'ları sona taşı. Sıfır olmayan sayıların kendi aralarındaki sırası bozulmamalı. Yeni liste oluşturulmadan, verilen liste değiştirilmeli.

## Çözüm fikri

İki işaretçi de baştan başlar ve aynı yöne gider:

- `i`: Listeyi baştan sona gezer.
- `write`: Sıfır olmayan bir sonraki sayının yazılacağı yer.

`nums[i]` sıfır değilse `nums[write]` ile yer değiştirilir ve `write` bir artırılır. Böylece sıfır olmayanlar sırayla öne toplanır, sıfırlar arkaya itilir.

**Örnek:** `[0, 1, 0, 3, 12]`

| i | nums[i] | İşlem | Liste (sonra) | write |
|---|---|---|---|---|
| 0 | 0 | atla | `[0, 1, 0, 3, 12]` | 0 |
| 1 | 1 | 0 ↔ 1 | `[1, 0, 0, 3, 12]` | 1 |
| 2 | 0 | atla | `[1, 0, 0, 3, 12]` | 1 |
| 3 | 3 | 1 ↔ 3 | `[1, 3, 0, 0, 12]` | 2 |
| 4 | 12 | 2 ↔ 4 | `[1, 3, 12, 0, 0]` | 3 |

## Karmaşıklık

- **Zaman:** O(n). Liste bir kez geziliyor.
- **Bellek:** O(1). Yeni liste yok, sadece `write` değişkeni var.

## Öğrendiğim şey

- Yerinde değiştirmede fonksiyon `return` etmez, listenin kendisi değişir.
- Python'da yer değiştirme tek satırda yapılır: `a, b = b, a`.
- Aynı yöne giden iki işaretçi, palindromdaki karşılıklı işaretçilerden farklı bir kalıptır.
