def is_palindrome(s):
    """Returns True if s reads the same both ways, ignoring case and non-alphanumeric characters."""
    left = 0
    right = len(s) - 1

    while left < right:
        if not s[left].isalnum():
            left += 1              # skip spaces, commas, etc. on the left
            continue
        if not s[right].isalnum():
            right -= 1             # skip spaces, commas, etc. on the right
            continue
        if s[left].lower() != s[right].lower():
            return False           # found a mismatch
        left += 1
        right -= 1

    return True                    # pointers met, no mismatch found


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # True
    print(is_palindrome("race a car"))                      # False
    print(is_palindrome(" "))                               # True
    print(is_palindrome("0P"))                              # False
