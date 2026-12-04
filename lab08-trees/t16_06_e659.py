#!/usr/bin/env python3

# https://eolymp.com/problems/659

class Node:
    def __init__(self, i, val = None):
        self.i = i
        self.val = val
        self.sub = []

    def find(self, i):
        if self.i == i:
            return self
        for x in self.sub:
            y = x.find(i)
            if y:
                return y
        return False


def minimax(node, depth = 0):
    if node.val is not None:
        return node.val
    res = [minimax(x, depth + 1) for x in node.sub]
    if depth % 2 == 0:
        return max(res)
    return min(res)


if __name__ == '__main__':
    n = int(input())
    assert 1 <= n <= 1000
    buf = { i: input() for i in range(2, n + 1) }
    root = Node(1)

    while len(buf):
        added = False
        for i in list(buf):
            line = buf[i]
            if line[0] == 'N':
                parent_id = int(line[2:])
                assert 1 <= parent_id <= n
                parent_node = root.find(parent_id)
                if parent_node is not False:
                    parent_node.sub.append(Node(i))
                    del buf[i]
                    added = True
            elif line[0] == 'L':
                parent_id, result = line[2:].split()
                parent_id = int(parent_id)
                assert 1 <= parent_id <= n
                assert result in ['0', '+1', '-1']
                result = int(result)
                parent_node = root.find(parent_id)
                if parent_node is not False:
                    parent_node.sub.append(Node(i, result))
                    del buf[i]
                    added = True
        assert added

    result = minimax(root)
    if result > 0:
        print('+1')
    else:
        print(result)
