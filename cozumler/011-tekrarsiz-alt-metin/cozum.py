def length_of_longest_substring(s):
    """Length of the longest substring of s with no repeated characters."""
    last_seen = {}  # char -> index where it was last seen
    start = 0       # left edge of the current window
    best = 0

    for end, ch in enumerate(s):
        # repeat inside the current window: move the left edge past it
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1
        last_seen[ch] = end
        best = max(best, end - start + 1)

    return best


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring(" ") == 1
    assert length_of_longest_substring("abba") == 2   # needs the `>= start` check
    assert length_of_longest_substring("dvdf") == 3
    print("Tüm testler geçti")
