#include <iostream>
#include <vector>
#include <iomanip>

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

    return 0;
}
