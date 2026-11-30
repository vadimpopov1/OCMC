#include <iostream>
#include <vector>
#include <iomanip>
#include <algorithm>
#include <cmath>
#include <map>

using namespace std;

vector<int> generateGold(vector<int> x, vector<int> y, int length) {
    vector<int> seq;
    for (int i = 0; i < length; ++i) {

        int out = x[4] ^ y[4];
        seq.push_back(out);

        int fb_x = x[3] ^ x[4];
        int fb_y = y[1] ^ y[4];

        for (int j = 4; j > 0; --j) {
            x[j] = x[j - 1];
            y[j] = y[j - 1];
        }
        x[0] = fb_x;
        y[0] = fb_y;
    }
    return seq;
}

vector<int> cyclicShift(const vector<int>& seq, int shift) {
    int n = seq.size();
    vector<int> shifted(n);
    for (int i = 0; i < n; ++i) {
        shifted[(i + shift) % n] = seq[i];
    }
    return shifted;
}

double calcCorrelation(const vector<int>& seq1, const vector<int>& seq2) {
    int p = seq1.size();
    int matches = 0;
    int mismatches = 0;
    for (int i = 0; i < p; ++i) {
        if (seq1[i] == seq2[i]) {
            matches++;
        } else {
            mismatches++;
        }
    }
    return static_cast<double>(matches - mismatches) / p;
}

void checkProps(vector<int> bits) {
    // Сбалансированность
    int ones = count(bits.begin(), bits.end(), 1);
    int zeros = bits.size() - ones;
    int diff = abs(ones - zeros);
    cout << "1) Сбалансированность: 1 -> " << ones << ", 0 -> " << zeros
         << " (разница = " << diff << (diff <= 1 ? ", выполняется)" : ", не выполняется)") << "\n";

    // Цикличность
    while (bits.front() == bits.back()) {
        rotate(bits.rbegin(), bits.rbegin() + 1, bits.rend());
    }

    map<int, int> runs;
    int len = 1;
    for (size_t i = 1; i < bits.size(); i++) {
        if (bits.at(i) == bits.at(i - 1)) {
            len++;
        } else {
            runs[len]++;
            len = 1;
        }
    }
    runs[len]++;

    int total = 0;
    for (auto [l, cnt] : runs) total += cnt;
    cout << "2) Цикличность (всего серий: " << total << "):\n";
    for (auto [l, cnt] : runs) {
        cout << "   длина " << l << ": " << cnt << " шт.\n";
    }

    // Корреляция
    double r0 = calcCorrelation(bits, bits);
    double maxSide = 0.0;
    for (int s = 1; s < (int)bits.size(); s++) {
        auto sh = bits;
        rotate(sh.rbegin(), sh.rbegin() + s, sh.rend());
        maxSide = max(maxSide, abs(calcCorrelation(bits, sh)));
    }
    cout << fixed << setprecision(4);
    cout << "3) Корреляция: R(0) = " << r0 << ", макс. боковой |R(tau)| = " << maxSide << "\n";
}

int main() {
    const int P = 31;

    // Вариант 18: x = 18 (10010), y = 25 (11001)
    vector<int> x1 = {1, 0, 0, 1, 0};
    vector<int> y1 = {1, 1, 0, 0, 1};

    vector<int> gold1 = generateGold(x1, y1, P);
    cout << "1) Исходная последовательность Голда (31 бит):" << endl;
    for (int bit : gold1) cout << bit;
    cout << "\n\n";

    cout << "2) Таблица циклических сдвигов и автокорреляции:" << endl;
    cout << "Сдвиг | ";
    for (int i = 1; i <= P; ++i) cout << setw(2) << i << " ";
    cout << "| Автокорреляция" << endl;

    for (int shift = 0; shift <= P; ++shift) {
        vector<int> shifted = cyclicShift(gold1, shift);
        double r = calcCorrelation(gold1, shifted);

        cout << setw(5) << shift << " | ";
        for (int bit : shifted) {
            cout << setw(2) << bit << " ";
        }
        cout << "| " << fixed << setprecision(4) << r << endl;
    }
    cout << endl;

    // Новая последовательность: x = 19 (10011), y = 20 (10100)
    vector<int> x2 = {1, 0, 0, 1, 1};
    vector<int> y2 = {1, 0, 1, 0, 0};
    vector<int> gold2 = generateGold(x2, y2, P);

    cout << "3) Новая последовательность Голда (x = 19, y = 20):" << endl;
    for (int bit : gold2) cout << bit;
    cout << "\n\n";

    double cross_corr = calcCorrelation(gold1, gold2);
    cout << "4) Взаимная корреляция исходной и новой последовательностей (при сдвиге 0): " << fixed << setprecision(4) << cross_corr << endl;

    checkProps(gold1);
    checkProps(gold2);

    return 0;
}
