# AbsDistinct - count how many different absolute values are in a sorted array


def solution(A):
    left = 0
    right = len(A) - 1
    count = 0

    while left <= right:
        # the biggest absolute value is always at one of the ends
        current = max(abs(A[left]), abs(A[right]))
        count += 1

        # skip all numbers with that same absolute value on both sides
        while left <= right and abs(A[left]) == current:
            left += 1
        while left <= right and abs(A[right]) == current:
            right -= 1

    return count
