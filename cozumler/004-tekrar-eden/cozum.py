def contains_duplicate(nums):
    """Returns True if any number appears at least twice in nums."""
    seen = set()
    for num in nums:
        if num in seen:
            return True        # saw this number before
        seen.add(num)
    return False               # every number was unique


def contains_duplicate_short(nums):
    """One-line version: a set drops duplicates, so its length gets smaller."""
    return len(set(nums)) != len(nums)


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))                    # True
    print(contains_duplicate([1, 2, 3, 4]))                    # False
    print(contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))  # True
    print(contains_duplicate([]))                              # False
    print(contains_duplicate_short([1, 2, 3, 1]))              # True
    print(contains_duplicate_short([1, 2, 3, 4]))              # False
