# 004 - Tekrar Eden Eleman (Contains Duplicate)

**Kaynak:** [LeetCode 217 - Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)
**Konu:** Küme (set)
**Zorluk:** Kolay

## Soru

Bir sayı listesi veriliyor. Bir sayı en az iki kez geçiyorsa `True`, bütün sayılar farklıysa `False` döndür.

## Çözüm fikri

**Yol 1, gezerken kümede tut:**

1. Boş bir küme (`seen`) oluşturulur.
2. Liste gezilir. Sayı kümede varsa daha önce görülmüştür, `True` döndürülür.
3. Yoksa kümeye eklenir.
4. Liste biterse tekrar yoktur, `False` döndürülür.

**Yol 2, tek satır:** Küme tekrarları siler. `set(nums)` listeden kısaysa tekrar vardır.

**Örnek:** `[1, 2, 3, 1]`

| Adım | num | Kümede var mı? | Küme (sonra) |
|---|---|---|---|
| 1 | 1 | ❌ | `{1}` |
| 2 | 2 | ❌ | `{1, 2}` |
| 3 | 3 | ❌ | `{1, 2, 3}` |
| 4 | 1 | ✅ | `True` döndürülür |

## Karmaşıklık

- **Zaman:** O(n). Kümede arama ve ekleme tek adım.
- **Bellek:** O(n). En kötü durumda bütün sayılar kümeye girer.
- Yol 1 tekrarı bulunca hemen durur. Yol 2 her zaman bütün listeyi kümeye çevirir.

## Öğrendiğim şey

- Boş küme `set()` ile oluşturulur. `{}` boş sözlük olur.
- Kümede `in` ile arama, listede aramaktan çok daha hızlıdır.
