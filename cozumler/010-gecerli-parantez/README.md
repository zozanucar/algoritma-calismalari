# 010 - Geçerli Parantez (Valid Parentheses)

**Kaynak:** [LeetCode 20 - Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)
**Konu:** Yığın (stack)
**Zorluk:** Kolay

## Soru

Sadece `(`, `)`, `{`, `}`, `[`, `]` karakterlerinden oluşan bir metin veriliyor. Her açılan parantez, **doğru türde** ve **doğru sırada** kapanıyorsa metin geçerlidir.

```
"()[]{}" → True
"{[]}"   → True
"(]"     → False
"([)]"   → False
```

## Çözüm fikri

En son açılan parantez en önce kapanmalı. Bu "son giren ilk çıkar" (LIFO) davranışı yığın (stack) ile birebir uyuşuyor.

- Açan parantez (`(`, `[`, `{`) görürsem yığına atarım.
- Kapatan parantez görürsem yığının en üstüne bakarım. Eşi değilse ya da yığın boşsa `False`. Eşiyse yığından çıkarırım.
- Metin bitince yığın boş olmalı. Boş değilse bir parantez hiç kapanmamış demektir.

Eşleştirme için kapatandan açana giden küçük bir sözlük kullanıyorum: `{")": "(", "]": "[", "}": "{"}`.

**Örnek:** `"{[]}"`

| Adım | Karakter | İşlem | Yığın (sonra) |
|---|---|---|---|
| 1 | `{` | Aç, yığına at | `{` |
| 2 | `[` | Aç, yığına at | `{ [` |
| 3 | `]` | Üst `[` ile eşleşti, çıkar | `{` |
| 4 | `}` | Üst `{` ile eşleşti, çıkar | boş |
| - | bitti | Yığın boş | `True` |

## Karmaşıklık

- **Zaman:** O(n). Her karakter bir kez işleniyor.
- **Bellek:** O(n). En kötü durumda (`"((((("`) hepsi yığında bekler.

## Öğrendiğim şey

- "En son açılan ilk kapanır" gibi iç içe yapı görürsem aklıma yığın gelmeli.
- İki kenar durum var: kapatan gelince yığın boşsa (`"]"`) ve metin bitince yığın dolu kalıyorsa (`"("`). İkisi de `False`.
- Ben tür eşleşmesini sözlükle yaptım. Böylece üç ayrı `if` yazmak gerekmedi.
