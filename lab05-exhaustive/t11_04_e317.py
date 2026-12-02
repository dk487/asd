#!/usr/bin/env python3

# https://eolymp.com/problems/317

# Я не сподіваюсь одразу на Python реалізувати остаточне рішення;
# скоріше, хочу перевірити, що нічого ніде не наплутав з математикою.


class StringDecimal:
    def __init__(self, value):
        self.value = str(value).lstrip('0') or '0'
        assert self.value.isdecimal()

    def __str__(self):
        return self.value

    def __eq__(self, other):
        return self.value == other.value

    def __lt__(self, other):
        if len(self.value) < len(other.value):
            return True
        if len(self.value) > len(other.value):
            return False
        return self.value < other.value

    def __le__(self, other):
        return self < other or self == other
            
    def __add__(self, other):
        x, y = self.value, other.value
        if len(x) < len(y):
            x, y = y, x
        if len(y) < len(x):
            y = '0'*(len(x) - len(y)) + y
        rem = 0
        result = []
        for i in range(len(x)-1, -1, -1):
            z = rem + int(x[i]) + int(y[i])
            rem = z // 10
            result.append(str(z % 10))
        if rem:
            result.append(str(rem))
        result.reverse()
        return StringDecimal(''.join(result))

    def __sub__(self, other):
        assert self >= other
        x, y = self.value, other.value
        if len(y) < len(x):
            y = '0'*(len(x) - len(y)) + y
        rem = 0
        result = []
        for i in range(len(x)-1, -1, -1):
            z, rem = int(x[i]) - int(y[i]) - rem, 0
            if z < 0:
                z, rem = z + 10, 1
            result.append(str(z))
        assert rem == 0
        result.reverse()
        return StringDecimal(''.join(result))

    def __mul__(self, other):
        x, y = self.value, other.value
        if x == '0' or y == '0':
            return StringDecimal('0')
        if x == '1' + '0'*(len(x) - 1):
            return StringDecimal(y + ('0'*(len(x) - 1)))
        if y == '1' + '0'*(len(y) - 1):
            return StringDecimal(x + ('0'*(len(y) - 1)))
        if len(x) < 6 and len(y) < 6:
            return StringDecimal(int(x) * int(y))
        if len(x) < len(y):
            x, y = y, x
        if len(y) < len(x):
            y = '0'*(len(x) - len(y)) + y
        mid = len(x) // 2
        a, b = StringDecimal(x[:mid]), StringDecimal(x[mid:])
        c, d = StringDecimal(y[:mid]), StringDecimal(y[mid:])
        m10 = StringDecimal('1' + '0'*(len(x) - mid))
        z0 = b * d
        z2 = a * c
        z1 = (a + b) * (c + d) - (z0 + z2)
        return StringDecimal(z2 * m10 * m10 + z1 * m10 + z0)


a, b = input().split()
print(StringDecimal(a) * StringDecimal(b))
