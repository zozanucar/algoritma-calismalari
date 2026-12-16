# 011 - Tekrarsız En Uzun Alt Metin (Longest Substring Without Repeating Characters)

**Kaynak:** [LeetCode 3 - Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
**Konu:** Kayan pencere (sliding window)
**Zorluk:** Orta

## Soru

Bir metin veriliyor. İçinde **hiçbir harfin iki kez geçmediği** en uzun ardışık parçanın uzunluğunu bul.

```
"abcabcbb" → 3   ("abc")
"bbbbb"    → 1   ("b")
"pwwkew"   → 3   ("wke")
```

## Çözüm fikri

Bütün alt metinleri denemek O(n²) ya da daha yavaş olur. Bunun yerine metin üzerinde bir **pencere** kaydırırım. Pencerenin içinde hiç tekrar yoktur.

- `end`: pencerenin sağ ucu, her adımda bir ileri gider.
- `start`: pencerenin sol ucu.
- `last_seen`: her harfin en son görüldüğü yeri tutan sözlük.

Yeni harfi pencereye alırken, bu harf **pencerenin içinde** zaten varsa sol ucu o harfin eski yerinin bir sağına atarım. Sonra pencere uzunluğunu (`end - start + 1`) hesaplayıp en iyiyle karşılaştırırım.

**Örnek:** `"abcabcbb"`

| end | Harf | Eski yeri (pencerede?) | start | Pencere | Uzunluk |
|---|---|---|---|---|---|
| 0 | a | yok | 0 | `a` | 1 |
| 1 | b | yok | 0 | `ab` | 2 |
| 2 | c | yok | 0 | `abc` | 3 |
| 3 | a | 0 (evet) | 1 | `bca` | 3 |
| 4 | b | 1 (evet) | 2 | `cab` | 3 |
| 5 | c | 2 (evet) | 3 | `abc` | 3 |
| 6 | b | 4 (evet) | 5 | `cb` | 2 |
| 7 | b | 6 (evet) | 7 | `b` | 1 |

En iyi uzunluk 3.

## Karmaşıklık

- **Zaman:** O(n). `end` metni bir kez geziyor, `start` hiç geri gitmiyor.
- **Bellek:** O(k). `k`, metindeki farklı karakter sayısı.

## Öğrendiğim şey

- `last_seen[ch] >= start` kontrolü şart. `"abba"` örneğinde son `a`'nın eski yeri 0, ama pencere zaten 2'den başlıyor. Kontrol olmasa `start` geriye gider (0 + 1 = 1) ve sonuç 3 çıkar, doğrusu 2.
- Kayan pencere: sağ uç hep ilerler, sol uç sadece gerektiğinde ilerler. Sol uç hiç geri gitmediği için toplam iş O(n).
- Pencerede kalan harfleri tek tek silmek yerine "en son nerede gördüm" tutmak sol ucu tek hamlede atlatıyor.
