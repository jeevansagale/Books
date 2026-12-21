// LAB 1: multiply large integers with Karatsuba (decimal digits, little-endian vectors).
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> Big;               // digit i = coefficient of 10^i
long long digitMults = 0;              // counts single-digit multiplications

Big trim(Big a) { while (a.size() > 1 && a.back() == 0) a.pop_back(); return a; }
Big fromString(const string& s) { Big r; for (int i = (int)s.size() - 1; i >= 0; i--) r.push_back(s[i] - '0'); return trim(r); }
string toString(const Big& a) { string s; for (int i = (int)a.size() - 1; i >= 0; i--) s += char('0' + a[i]); return s; }

Big add(const Big& a, const Big& b) {
    Big r; int c = 0;
    for (size_t i = 0; i < max(a.size(), b.size()) || c; i++) {
        int s = c + (i < a.size() ? a[i] : 0) + (i < b.size() ? b[i] : 0);
        r.push_back(s % 10); c = s / 10;
    }
    return trim(r);
}
Big sub(const Big& a, const Big& b) {  // requires a >= b
    Big r = a; int br = 0;
    for (size_t i = 0; i < r.size(); i++) {
        int d = r[i] - br - (i < b.size() ? b[i] : 0);
        if (d < 0) { d += 10; br = 1; } else br = 0;
        r[i] = d;
    }
    return trim(r);
}
Big shiftBy(const Big& a, int k) {     // multiply by 10^k
    if (a.size() == 1 && a[0] == 0) return a;
    Big r(k, 0); r.insert(r.end(), a.begin(), a.end()); return r;
}

Big karatsuba(Big a, Big b) {
    size_t n = max(a.size(), b.size());
    if (n == 1) {                      // base case: one digit times one digit
        digitMults++;
        int p = a[0] * b[0];
        return trim(Big{p % 10, p / 10});
    }
    a.resize(n, 0); b.resize(n, 0);
    size_t m = n / 2;                  // low part has m digits
    Big a0 = trim(Big(a.begin(), a.begin() + m)), a1 = trim(Big(a.begin() + m, a.end()));
    Big b0 = trim(Big(b.begin(), b.begin() + m)), b1 = trim(Big(b.begin() + m, b.end()));
    Big z0 = karatsuba(a0, b0);                          // low  x low
    Big z2 = karatsuba(a1, b1);                          // high x high
    Big z1 = karatsuba(add(a0, a1), add(b0, b1));        // (a0+a1)(b0+b1)
    Big mid = sub(sub(z1, z2), z0);                      // a0*b1 + a1*b0
    return add(add(z0, shiftBy(mid, (int)m)), shiftBy(z2, 2 * (int)m));
}

int main() {
    vector<pair<string, string>> tests = {
        {"1234", "5678"},
        {"123456789012345", "987654321098765"},
        {"123456789012345678", "987654321098765432"},
        {"99999999999999999999", "99999999999999999999"},
        {"1000000000000000", "1000000000000000"}};
    for (auto& t : tests) {
        digitMults = 0;
        Big r = karatsuba(fromString(t.first), fromString(t.second));
        long long school = (long long)t.first.size() * t.second.size();
        printf("%s x %s = %s | digit_mults=%lld schoolbook=%lld\n", t.first.c_str(), t.second.c_str(),
               toString(r).c_str(), digitMults, school);
    }
}
