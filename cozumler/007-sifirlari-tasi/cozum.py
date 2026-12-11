def move_zeroes(nums):
    """Moves all zeros to the end in place, keeping the order of the other numbers."""
    write = 0  # where the next non-zero number goes

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[write], nums[i] = nums[i], nums[write]   # swap
            write += 1


if __name__ == "__main__":
    tests = [[0, 1, 0, 3, 12], [0], [1, 2, 3], [0, 0, 1]]
    for nums in tests:
        move_zeroes(nums)      # changes the list itself, returns nothing
        print(nums)
    # [1, 3, 12, 0, 0]
    # [0]
    # [1, 2, 3]
    # [1, 0, 0]
