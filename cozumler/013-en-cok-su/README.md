# 013 - En Çok Su Alan Kap (Container With Most Water)

**Kaynak:** [LeetCode 11 - Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
**Konu:** İki işaretçi
**Zorluk:** Orta

## Soru

`height[i]`, i. konumdaki dikey çizginin yüksekliği. İki çizgi seç, x ekseniyle birlikte bir kap oluştursunlar. Kabın alabileceği **en fazla** su miktarını döndür.

Su miktarı = **genişlik × kısa çizginin boyu**. Su, kısa çizginin üstünden taşar.

```
[1, 8, 6, 2, 5, 4, 8, 3, 7] → 49
1. çizgi (boy 8) ile 8. çizgi (boy 7): genişlik 7, boy 7 → 49
```

## Çözüm fikri

Bütün çizgi ikililerini denemek O(n²). Bunun yerine iki işaretçi en geniş hâlden başlar: `left` en solda, `right` en sağda.

Her adımda:
1. Su hesaplanır: `(right - left) * min(height[left], height[right])`.
2. En iyi sonuç güncellenir.
3. **Kısa olan** çizgi içeri kaydırılır.

**Neden kısa olan?** İçeri kaydıkça genişlik zaten azalıyor. Uzun çizgiyi kaydırırsam su yine kısa çizginin boyuyla sınırlı kalır, yani sonuç **asla** artmaz. Tek umut, kısa çizginin yerine daha uzun bir çizgi bulmak.

**Örnek:** `[1, 8, 6, 2, 5, 4, 8, 3, 7]`

| left | right | Boylar | Genişlik | Su | best | Kayan |
|---|---|---|---|---|---|---|
| 0 | 8 | 1, 7 | 8 | 8 | 8 | left (1 kısa) |
| 1 | 8 | 8, 7 | 7 | 49 | **49** | right (7 kısa) |
| 1 | 7 | 8, 3 | 6 | 18 | 49 | right |
| 1 | 6 | 8, 8 | 5 | 40 | 49 | right (eşitse fark etmez) |
| 1 | 5 | 8, 4 | 4 | 16 | 49 | right |
| ... | | | | | 49 | |

## Karmaşıklık

- **Zaman:** O(n). Her adımda işaretçilerden biri içeri kayıyor.
- **Bellek:** O(1).

## Öğrendiğim şey

- Bu sorudaki iki işaretçi, palindrom ve ters çevirmeden farklı: hangi işaretçinin kayacağına her adımda **karar veriliyor**.
- Açgözlü (greedy) karar: "hangi hamle sonucu iyileştirebilir?" sorusunun cevabı tek bir seçenek bırakıyor.
- Su hesabında `max` değil `min` kullanılır, çünkü kısa çizgi belirler.
