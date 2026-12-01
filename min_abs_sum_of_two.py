# MinAbsSumOfTwo - find the smallest |A[P] + A[Q]| (P and Q can be the same)


def solution(A):
    A = sorted(A)
    left = 0
    right = len(A) - 1
    best = abs(A[0] + A[0])  # just a starting answer

    while left <= right:
        total = A[left] + A[right]
        best = min(best, abs(total))

        if total == 0:
            return 0          # can't get smaller than 0
        elif total > 0:
            right -= 1        # sum is too big so go smaller
        else:
            left += 1         # sum is too small so go bigger

    return best
