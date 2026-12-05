# 003 - Geçerli Palindrom (Valid Palindrome)

**Kaynak:** [LeetCode 125 - Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)
**Konu:** Metin, iki işaretçi (two pointers)
**Zorluk:** Kolay

## Soru

Bir metin veriliyor. Büyük/küçük harf farkı yok sayılıyor, harf ve rakam dışındaki karakterler (boşluk, virgül vb.) atlanıyor. Kalan metin tersten de aynı okunuyorsa `True`, okunmuyorsa `False` döndür.

## Çözüm fikri

İki işaretçi kullanılır: `left` baştan, `right` sondan başlar.

1. `left` harf/rakam değilse atlanır (`left += 1`).
2. `right` harf/rakam değilse atlanır (`right -= 1`).
3. İkisi de harf/rakamsa küçük harfle karşılaştırılır. Farklıysa `False` döndürülür.
4. Aynıysa ikisi de bir adım içeri kayar.
5. İşaretçiler buluşursa fark bulunmamıştır, `True` döndürülür.

**Örnek:** `"Ab,a"`

| Adım | left | right | s[left] | s[right] | Karar |
|---|---|---|---|---|---|
| 1 | 0 | 3 | A | a | a == a ✅ içeri kay |
| 2 | 1 | 2 | b | , | `,` geçersiz → right'ı atla |
| 3 | 1 | 1 | b | b | left == right → `True` |

## Karmaşıklık

- **Zaman:** O(n). Her karakter en fazla bir kez geziliyor.
- **Bellek:** O(1). Temizlenmiş yeni bir metin oluşturulmuyor, sadece iki indeks tutuluyor.

## Öğrendiğim şey

- `isalnum()` karakter harf veya rakamsa `True` döner.
- Kolay yol `temiz == temiz[::-1]` ama O(n) ek bellek harcar. İki işaretçi ek bellek kullanmaz.
- Atlama adımlarından sonra `continue` gerekir. Yoksa geçersiz karakter karşılaştırmaya girer.
