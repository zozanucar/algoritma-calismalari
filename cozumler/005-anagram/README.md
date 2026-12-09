# 005 - Geçerli Anagram (Valid Anagram)

**Kaynak:** [LeetCode 242 - Valid Anagram](https://leetcode.com/problems/valid-anagram/)
**Konu:** Harf sayma, sözlük
**Zorluk:** Kolay

## Soru

İki metin veriliyor, `s` ve `t`. `t`, `s`'nin harflerinin yerleri değiştirilerek elde edilebiliyorsa (anagram) `True`, değilse `False` döndür. Her harfin sayısı da aynı olmalı.

## Çözüm fikri

**Yol 1, sayma:**

1. Uzunluklar farklıysa hemen `False` döndürülür.
2. `s`'deki her harf sözlükte bir artırılır.
3. `t`'deki her harf sözlükte bir azaltılır. Bir sayı 0'ın altına inerse `t`'de o harf fazladır, `False` döndürülür.
4. Hiçbiri olmazsa `True` döndürülür.

**Yol 2, sıralama:** İki anagramın harfleri sıralanınca aynı liste çıkar: `sorted(s) == sorted(t)`.

**Örnek:** `s = "aab"`, `t = "abb"`

| Adım | İşlem | counts |
|---|---|---|
| 1 | `s` sayıldı | `{a: 2, b: 1}` |
| 2 | `t`'den `a` | `{a: 1, b: 1}` |
| 3 | `t`'den `b` | `{a: 1, b: 0}` |
| 4 | `t`'den `b` | `b: -1` → `False` |

## Karmaşıklık

- **Sayma:** Zaman O(n), bellek O(k). k farklı harf sayısıdır.
- **Sıralama:** Zaman O(n log n). Kısa ama daha yavaş.

## Öğrendiğim şey

- `dict.get(anahtar, 0)` anahtar yoksa hata vermek yerine 0 döndürür.
- Sadece "aynı harfler var mı" diye bakmak yetmez, harflerin sayısı da tutulmalı (`"aab"` ve `"abb"`).
- Uzunluk kontrolü baştan yapılırsa gereksiz iş yapılmaz.
