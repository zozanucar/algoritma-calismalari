def is_valid(s):
    """Returns True if every bracket in s is closed by the right type in the right order."""
    pairs = {")": "(", "]": "[", "}": "{"}  # closing -> opening
    stack = []

    for ch in s:
        if ch in pairs:
            # closing bracket: the last opened one must match it
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)  # opening bracket

    return not stack  # leftover openers mean it is invalid


if __name__ == "__main__":
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("{[]}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("(") is False      # never closed
    assert is_valid("]") is False      # closing with an empty stack
    assert is_valid("") is True
    print("Tüm testler geçti")
