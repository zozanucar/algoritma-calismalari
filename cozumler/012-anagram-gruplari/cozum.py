def group_anagrams(words):
    """Groups words that are anagrams of each other."""
    groups = {}  # sorted letters -> list of words

    for word in words:
        key = "".join(sorted(word))   # anagrams share the same sorted letters
        if key not in groups:
            groups[key] = []
        groups[key].append(word)

    return list(groups.values())


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in result) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert group_anagrams([""]) == [[""]]
    assert group_anagrams(["a"]) == [["a"]]
    assert group_anagrams([]) == []
    print("Tüm testler geçti")
