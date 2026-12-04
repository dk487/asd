#!/usr/bin/env python3

# https://eolymp.com/problems/2996

class Node:
    def __init__(self, i, d, k):
        self.i = i
        self.val = d
        self.sub = { x: None for x in k }

    def add(self, i, d, k):
        for j in self.sub:
            if i==j:
                self.sub[i] = Node(i, d, k)
                return True
            elif self.sub[j] is not None:
                if self.sub[j].add(i, d, k):
                    return True
        return False

    def minval(self):
        if self.sub == {}:
            return self.val
        for i in self.sub:
            assert self.sub[i] is not None
        #sub = [x for x in self.sub.values() if x is not None]
        sub = self.sub.values()
        return self.val + min([x.minval() for x in sub])


if __name__ == '__main__':
    n = int(input())
    assert 1 <= n <= 100
    add_later = {}
    for i in range(1, n+1):
        k, nd, *d = [int(x) for x in input().split()]
        assert len(d) == nd
        if i == 1:
            root = Node(1, k, d)
        else:
            if not root.add(i, k, d):
                add_later[i] = [k, d]
    while add_later != {}:
        added = False
        for i in list(add_later):
            if root.add(i, add_later[i][0], add_later[i][1]):
                added = True
                del add_later[i]
        assert added
    print(root.minval())
