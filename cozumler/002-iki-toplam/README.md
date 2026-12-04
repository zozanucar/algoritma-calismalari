# 002 - İki Toplam (Two Sum)

**Kaynak:** [LeetCode 1 - Two Sum](https://leetcode.com/problems/two-sum/)
**Konu:** Sözlük (hash map)
**Zorluk:** Kolay

## Soru

Bir sayı listesi ve bir hedef sayı veriliyor. Toplamı hedefe eşit olan iki sayının indekslerini döndür. Aynı eleman iki kez kullanılamaz.

## Çözüm fikri

Her sayıda "bu sayıyı hedefe tamamlamak için hangi sayı lazım?" diye sorulur: `needed = target - num`.

1. Daha önce görülen sayılar `{sayı: indeks}` şeklinde bir sözlükte tutulur.
2. `needed` sözlükte varsa cevap bulunmuştur: `[seen[needed], i]`.
3. Yoksa şu anki sayı sözlüğe eklenir ve devam edilir.

**Örnek:** `[2, 7, 11, 15]`, hedef 9.

| Adım | i | sayı | lazım | Sözlükte var mı? | Sözlük (sonra) |
|---|---|---|---|---|---|
| 1 | 0 | 2 | 7 | ❌ | `{2: 0}` |
| 2 | 1 | 7 | 2 | ✅ (indeks 0) | `[0, 1]` döndürülür |

## Karmaşıklık

- **Kaba kuvvet:** Her ikiliyi denemek O(n²) zaman alır.
- **Sözlükle zaman:** O(n). Liste bir kez geziliyor, sözlükte arama tek adım.
- **Bellek:** O(n). En kötü durumda bütün sayılar sözlüğe yazılır.

## Öğrendiğim şey

- Sözlükte `in` ile arama listeye göre çok hızlıdır.
- Kontrol, sayı sözlüğe **eklenmeden önce** yapılmalı. Yoksa `[3, 2, 4]`, hedef 6'da 3 kendisiyle eşleşir.
- `enumerate` hem indeksi hem değeri aynı anda verir.
