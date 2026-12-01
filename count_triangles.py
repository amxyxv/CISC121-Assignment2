# CountTriangles - count groups of 3 numbers that can make a triangle


def solution(A):
    A = sorted(A)  # once sorted I only need to check: smallest two > biggest
    n = len(A)
    count = 0

    for x in range(n):
        z = x + 2
        for y in range(x + 1, n):
            # move z forward as long as A[x] + A[y] is still bigger than A[z]
            while z < n and A[x] + A[y] > A[z]:
                z += 1
            # everything between y and z works as the third side
            count += z - y - 1

    return count
