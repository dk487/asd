#include <iostream>
#include <string>
#include <algorithm>
#include <stdexcept>
#include <limits>

// https://eolymp.com/problems/317

// має бути 9, але все ж
constexpr int ull_half = std::numeric_limits<unsigned long long>::digits10 >> 1;

std::string str_add(std::string a, std::string b) {
    std::string s;
    char _a, _b, _c, carry = 0;

    if (a.size() < b.size())
        std::swap(a, b);

    int di = a.size() - b.size();
    for (int i = a.size()-1; i >= 0; --i) {
        _a = a[i] - '0';
        _b = (i >= di) ? (b[i-di] - '0') : 0;
        _c = _a + _b + carry;
        carry = (_c >= 10) ? 1 : 0;
        s.push_back((_c % 10) + '0');
    }
    if (carry)
        s.push_back(carry + '0');

    std::reverse(s.begin(), s.end());
    return s;
}

template <typename... Args>
std::string str_add(std::string a, std::string b, Args... rest) {
    return str_add(str_add(a, b), rest...);
}

std::string str_sub(std::string a, std::string b) {
    std::string s;
    char _a, _b, _c, borrow = 0;

    if (a.size() < b.size())
        throw std::invalid_argument("str_sub(a, b): a < b");

    int di = a.size() - b.size();
    for (int i = a.size()-1; i >= 0; --i) {
        _a = a[i] - '0';
        _b = (i >= di) ? (b[i-di] - '0') : 0;
        if (_a < _b + borrow) {
            _c = 10 + _a - _b - borrow;
            borrow = 1;
        } else {
            _c = _a - _b - borrow;
            borrow = 0;
        }
        s.push_back(_c + '0');
    }
    if (borrow)
        throw std::invalid_argument("str_sub(a, b): a < b");

    while (s.size() > 1 && s.back() == '0')
        s.pop_back();
    
    std::reverse(s.begin(), s.end());
    return s;
}

template <typename... Args>
std::string str_sub(std::string a, std::string b, Args... rest) {
    return str_sub(str_sub(a, b), rest...);
}

std::string str_mul10x(std::string a, int zeroes) {
    a.append(zeroes, '0');
    return a;
}

std::string str_normalize(std::string a) {
    size_t pos = a.find_first_not_of('0');

    if (pos == std::string::npos)
        return "0";

    a.erase(0, pos);
    return a;
}

std::string str_mul(std::string a, unsigned long long b) {
    if (a == "0" || b == 0)
        return "0";

    int zeroes_a = 0;
    size_t pos = a.size();
    while (pos > 0 && a[pos - 1] == '0') {
        --pos;
        ++zeroes_a;
    }
    a.resize(pos);
    if (a.empty())
        return "0";

    if (a.size() <= ull_half)
        return str_mul10x(
            std::to_string(std::stoull(a) * b),
            zeroes_a);

    int mid = a.size() >> 1;
    int zeroes = a.size() - mid;
    std::string _a1, _a2;
    _a1 = a.substr(0, mid);
    _a2 = str_normalize(a.substr(mid));
    return str_mul10x(
        str_add(
            str_mul10x(str_mul(_a1, b), zeroes),
            str_mul(_a2, b)),
        zeroes_a);
}

std::string str_mul(std::string a, std::string b) {
    if (a == "0" || b == "0")
        return "0";

    int zeroes_ab = 0;
    size_t pos = a.size();
    while (pos > 0 && a[pos - 1] == '0') {
        --pos;
        ++zeroes_ab;
    }
    a.resize(pos);
    if (a.empty())
        return "0";

    pos = b.size();
    while (pos > 0 && b[pos - 1] == '0') {
        --pos;
        ++zeroes_ab;
    }
    b.resize(pos);
    if (b.empty())
        return "0";

    if (a.size() < b.size())
        std::swap(a, b);
    if (b.size() <= ull_half)
        return str_mul10x(str_mul(a, std::stoull(b)), zeroes_ab);

    int mid = a.size() >> 1;
    int zeroes = a.size() - mid;
    int di = a.size() - b.size();

    std::string _a, _b, _c, _d, z0, z1, z2;

    _a = a.substr(0, mid);
    _b = str_normalize(a.substr(mid));
    if (mid > di) {
        _c = b.substr(0, mid-di);
        _d = str_normalize(b.substr(mid-di));
    } else {
        _c = "0";
        _d = b;
    }

    z0 = str_mul(_b, _d);
    z2 = str_mul(_a, _c);
    z1 = str_sub(
        str_mul(
            str_add(_a, _b),
            str_add(_c, _d)),
        z0,
        z2);

    return str_mul10x(
        str_add(
            str_mul10x(z2, zeroes<<1),
            str_mul10x(z1, zeroes),
            z0),
        zeroes_ab);
}

int main() {
    std::string a, b;
    std::cin >> a >> b;
    std::cout << str_mul(a, b) << '\n';
    return 0;
}
