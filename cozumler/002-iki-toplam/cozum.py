def two_sum(nums, target):
    """Returns the indices of the two numbers that add up to target."""
    seen = {}  # number: index
    for i, num in enumerate(nums):
        needed = target - num
        if needed in seen:
            return [seen[needed], i]
        seen[num] = i
    return []


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
    print(two_sum([3, 2, 4], 6))       # [1, 2]
    print(two_sum([3, 3], 6))          # [0, 1]
    print(two_sum([1, 5, 9, 14], 23))  # [2, 3]
