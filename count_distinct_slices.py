# CountDistinctSlices - count slices that have no repeated numbers


def solution(M, A):
    seen = [False] * (M + 1)  # keeps track of which numbers are in the window
    back = 0
    count = 0

    for front in range(len(A)):
        # if the number is already in the window, shrink it from the back
        while seen[A[front]]:
            seen[A[back]] = False
            back += 1

        seen[A[front]] = True

        # every slice ending at front and starting from back to front works
        count += front - back + 1

        if count >= 1000000000:
            return 1000000000  # the question says to cap it here

    return count
