def is_anagram(s, t):
    """Returns True if t uses exactly the same letters as s, the same number of times."""
    if len(s) != len(t):
        return False           # different lengths can never be anagrams

    counts = {}  # letter: how many times it appears
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        counts[ch] = counts.get(ch, 0) - 1
        if counts[ch] < 0:
            return False       # t has more of this letter than s
    return True


def is_anagram_sorted(s, t):
    """Short version: anagrams become identical after sorting their letters."""
    return sorted(s) == sorted(t)


if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))         # True
    print(is_anagram("rat", "car"))                 # False
    print(is_anagram("aab", "abb"))                 # False
    print(is_anagram("a", "ab"))                    # False
    print(is_anagram_sorted("anagram", "nagaram"))  # True
    print(is_anagram_sorted("aab", "abb"))          # False
