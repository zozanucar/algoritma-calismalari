def max_area(height):
    """Largest amount of water two lines can hold between them."""
    left = 0
    right = len(height) - 1
    best = 0

    while left < right:
        width = right - left
        water = width * min(height[left], height[right])  # the shorter line decides
        best = max(best, water)

        # move the shorter line: moving the taller one can never help
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return best


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    assert max_area([4, 3, 2, 1, 4]) == 16
    assert max_area([1, 2, 1]) == 2
    print("Tüm testler geçti")
