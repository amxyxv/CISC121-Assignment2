# Distinct - count how many different values are in A


def solution(A):
    if len(A) == 0:
        return 0

    A = sorted(A)  # sort so the same numbers end up next to each other
    count = 1      # first number always counts

    for i in range(1, len(A)):
        # if it's different from the one before, it's a new number
        if A[i] != A[i - 1]:
            count += 1

    return count
