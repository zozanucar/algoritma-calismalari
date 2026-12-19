# 012 - Anagram Grupları (Group Anagrams)

**Kaynak:** [LeetCode 49 - Group Anagrams](https://leetcode.com/problems/group-anagrams/)
**Konu:** Sözlük ile gruplama
**Zorluk:** Orta

## Soru

Bir kelime listesi veriliyor. Birbirinin anagramı olan kelimeleri aynı grupta topla. Grupların sırası önemli değil.

```
["eat", "tea", "tan", "ate", "nat", "bat"]
→ [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
```

## Çözüm fikri

005'te öğrendiğim şey burada işe yarıyor: anagramların harfleri sıralanınca **aynı metin** çıkar. `"eat"`, `"tea"`, `"ate"` sıralanınca hepsi `"aet"` olur.

Bu sıralanmış metni sözlükte **anahtar** olarak kullanırım. Aynı anahtara düşen kelimeler aynı grubun üyesidir.

1. Her kelime için `key = "".join(sorted(word))` hesaplanır.
2. Anahtar sözlükte yoksa boş bir liste açılır.
3. Kelime o listeye eklenir.
4. Sonunda sözlüğün değerleri (listeler) döndürülür.

**Örnek:**

| Kelime | Anahtar | groups (sonra) |
|---|---|---|
| eat | aet | `aet: [eat]` |
| tea | aet | `aet: [eat, tea]` |
| tan | ant | `aet: [eat, tea]`, `ant: [tan]` |
| ate | aet | `aet: [eat, tea, ate]`, `ant: [tan]` |
| nat | ant | `aet: [...]`, `ant: [tan, nat]` |
| bat | abt | `aet: [...]`, `ant: [...]`, `abt: [bat]` |

## Karmaşıklık

- **Zaman:** O(n · k log k). n kelime sayısı, k en uzun kelimenin uzunluğu. Her kelime sıralanıyor.
- **Bellek:** O(n · k). Bütün kelimeler sözlükte tutuluyor.

## Öğrendiğim şey

- `sorted("tea")` bir liste verir: `['a', 'e', 't']`. Sözlük anahtarı olması için `"".join(...)` ile tekrar metne çevrilir. Liste sözlük anahtarı olamaz.
- Gruplama sorularında kalıp şu: "aynı gruptakilerin ortak özelliği ne?" O özellik sözlük anahtarı olur.
- Daha önce çözdüğüm bir soru (005) yeni sorunun parçası olabiliyor.
