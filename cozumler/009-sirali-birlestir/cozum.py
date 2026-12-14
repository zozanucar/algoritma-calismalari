def merge(nums1, m, nums2, n):
    """Merges sorted nums2 into sorted nums1 in place.

    nums1 has length m + n: the first m items are real, the last n are 0 placeholders.
    """
    i = m - 1          # last real item in nums1
    j = n - 1          # last item in nums2
    write = m + n - 1  # last slot in nums1

    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[write] = nums1[i]   # bigger one goes to the back
            i -= 1
        else:
            nums1[write] = nums2[j]
            j -= 1
        write -= 1


if __name__ == "__main__":
    a = [1, 2, 3, 0, 0, 0]
    merge(a, 3, [2, 5, 6], 3)
    print(a)  # [1, 2, 2, 3, 5, 6]

    b = [1]
    merge(b, 1, [], 0)
    print(b)  # [1]

    c = [0]
    merge(c, 0, [1], 1)
    print(c)  # [1]

    d = [4, 5, 6, 0, 0, 0]
    merge(d, 3, [1, 2, 3], 3)
    print(d)  # [1, 2, 3, 4, 5, 6]
