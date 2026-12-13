# 008 - Metni Ters Çevir (Reverse String)

**Kaynak:** [LeetCode 344 - Reverse String](https://leetcode.com/problems/reverse-string/)
**Konu:** İki işaretçi, yerinde (in-place) değiştirme
**Zorluk:** Kolay

## Soru

Karakterlerden oluşan bir liste veriliyor, örneğin `["h", "e", "l", "l", "o"]`. Listeyi yeni bir liste oluşturmadan, yerinde ters çevir.

## Çözüm fikri

İki işaretçi karşılıklı başlar: `left` baştan, `right` sondan.

1. `s[left]` ile `s[right]` yer değiştirir.
2. `left` bir sağa, `right` bir sola kayar.
3. İşaretçiler ortada buluşunca durulur. Ortadaki eleman (tek uzunlukta) yerinde kalır.

**Örnek:** `["h", "e", "l", "l", "o"]`

| Adım | left | right | Yer değiştirme | Liste (sonra) |
|---|---|---|---|---|
| 1 | 0 | 4 | h ↔ o | `o e l l h` |
| 2 | 1 | 3 | e ↔ l | `o l l e h` |
| 3 | 2 | 2 | left == right → dur | `o l l e h` |

## Karmaşıklık

- **Zaman:** O(n). Her eleman en fazla bir kez yer değiştirir (n/2 takas).
- **Bellek:** O(1). Yeni liste oluşturulmuyor.

## Öğrendiğim şey

- `s[::-1]` ve `s.reverse()` kısa yollar ama soruda yöntemi kendimiz yazmamız isteniyor. `s[::-1]` ayrıca yeni bir liste oluşturur.
- Palindromdaki (003) karşılıklı iki işaretçi kalıbı burada karşılaştırma yerine takas için kullanılıyor.
- Döngü koşulu `left < right`. Tek uzunlukta ortadaki elemanın kendisiyle takas edilmesine gerek yok.
