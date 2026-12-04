#!/usr/bin/env python3

# https://eolymp.com/problems/2242

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

    def add(self, val):
        if val < self.val:
            if self.left is not None:
                self.left.add(val)
            else:
                self.left = Node(val)
        else:
            if self.right is not None:
                self.right.add(val)
            else:
                self.right = Node(val)

    def walk_print(self):
        print(self.val, end='')
        if self.left is not None:
            self.left.walk_print()
        if self.right is not None:
            self.right.walk_print()


if __name__ == '__main__':
    buf = []
    while True:
        line = input().strip()
        if line == '*':
            break
        buf.append(line)
    buf = buf[::-1]
    assert len(buf[0]) == 1
    root = Node(buf[0])
    for row in buf[1:]:
        for c in row:
            root.add(c)
    root.walk_print()
