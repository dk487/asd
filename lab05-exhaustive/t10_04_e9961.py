#!/usr/bin/env python3

# https://eolymp.com/problems/9961

def perm(arr, k):
    if k == 1:
        for i in arr:
            yield [i]
    else:
        for i in arr:
            subarr = [x for x in arr if x != i]
            for j in perm(subarr, k-1):
                yield [i] + j


if __name__ == '__main__':
    n, k = input().split()
    n = int(n)
    k = int(k)
    assert 1 <= k <= n <= 8
    for p in perm(list(range(1, n+1)), k):
        print(*p)
