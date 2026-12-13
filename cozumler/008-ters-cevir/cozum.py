def reverse_string(s):
    """Reverses a list of characters in place."""
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]   # swap the two ends
        left += 1
        right -= 1


if __name__ == "__main__":
    tests = [list("hello"), list("Hannah"), list("a"), []]
    for s in tests:
        reverse_string(s)      # changes the list itself, returns nothing
        print(s)
    # ['o', 'l', 'l', 'e', 'h']
    # ['h', 'a', 'n', 'n', 'a', 'H']
    # ['a']
    # []
