#!/usr/bin/env python3

# https://eolymp.com/problems/4119

class MyDir:
    def __init__(self, name):
        self.name = name
        self.sub = []

    def mkdir(self, path):
        if '\\' in path:
            name, subtree = path.split('\\', maxsplit=1)
        else:
            name, subtree = path, False
        for x in self.sub:
            if x.name == name:
                if subtree:
                    x.mkdir(subtree)
                return
        new_dir = MyDir(name)
        if subtree:
            new_dir.mkdir(subtree)
        self.sub.append(new_dir)

    def print_recursive(self, indent = 0):
        self.sub.sort(key=lambda x: x.name)
        for sub in self.sub:
            print(' '*indent + sub.name)
            sub.print_recursive(indent + 1)

if __name__ == '__main__':
    n = int(input())
    assert 1 <= n <= 500
    root = MyDir('');
    for i in range(n):
        root.mkdir(input())
    root.print_recursive()
