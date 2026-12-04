def binary_search(nums, target):
    """Searches for target in a sorted list. Returns its index, or -1 if not found."""
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid             # found it
        elif nums[mid] < target:
            left = mid + 1         # target is on the right, drop the left half
        else:
            right = mid - 1        # target is on the left, drop the right half

    return -1                      # search space is empty, target not found


if __name__ == "__main__":
    numbers = [3, 8, 12, 17, 23, 31, 40, 52, 66, 79]

    print(binary_search(numbers, 31))   # 5
    print(binary_search(numbers, 3))    # 0  (first element)
    print(binary_search(numbers, 79))   # 9  (last element)
    print(binary_search(numbers, 25))   # -1 (not in list)
    print(binary_search([], 5))         # -1 (empty list)
