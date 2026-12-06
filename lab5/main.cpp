#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>

using namespace std;

vector<int> calcCRC(vector<int> data, const vector<int>& g) {
    int m = g.size();
    int n = data.size();

    // Дописываем m - 1 нулей в конец пакета
    for (int i = 0; i < m - 1; ++i) {
        data.push_back(0);
    }

    // Деление по модулю 2
    for (int i = 0; i < n; ++i) {
        if (data[i] == 1) {
            for (int j = 0; j < m; ++j) {
                data[i + j] ^= g[j];
            }
        }
    }

    vector<int> crc(m - 1);
    for (int i = 0; i < m - 1; ++i) {
        crc[i] = data[n + i];
    }
    return crc;
}

vector<int> checkPacket(vector<int> packet, const vector<int>& g) {
    int m = g.size();
    int steps = packet.size() - (m - 1);

    for (int i = 0; i < steps; ++i) {
        if (packet[i] == 1) {
            for (int j = 0; j < m; ++j) {
                packet[i + j] ^= g[j];
            }
        }
    }

    vector<int> rem(m - 1);
    for (int i = 0; i < m - 1; ++i) {
        rem[i] = packet[steps + i];
    }
    return rem;
}

bool hasError(const vector<int>& rem) {
    for (int bit : rem) {
        if (bit != 0) return true;
    }
    return false;
}

void printBits(const vector<int>& bits) {
    for (int bit : bits) cout << bit;
    cout << "\n";
}

int main() {
    setlocale(LC_ALL, "Russian");
    srand(time(0));

    // G = x^7 + x^6 + x^5 + x^4 + x^3 + x^2 + x + 1
    vector<int> g = {1, 1, 1, 1, 1, 1, 1, 1};

    // пакет длиной N = 20 + 18 = 38 бит
    int n1 = 38;
    vector<int> data1(n1);
    for (int i = 0; i < n1; ++i) {
        data1[i] = rand() % 2;
    }

    vector<int> crc1 = calcCRC(data1, g);
    vector<int> packet1 = data1;
    packet1.insert(packet1.end(), crc1.begin(), crc1.end());
    vector<int> rem1 = checkPacket(packet1, g);

    cout << "1) Проверка пакета (N = " << n1 << " бит):\n";
    cout << "   Порождающий полином G: ";
    printBits(g);
    cout << "   Исходные данные:       ";
    printBits(data1);
    cout << "   Вычисленный CRC:       ";
    printBits(crc1);
    cout << "   Остаток на приёмнике:  ";
    printBits(rem1);
    cout << "   Результат: " << (hasError(rem1) ? "ошибка обнаружена" : "ошибок нет") << "\n\n";

    // пакет длиной N = 250 бит
    int n2 = 250;
    vector<int> data2(n2);
    for (int i = 0; i < n2; ++i) {
        data2[i] = rand() % 2;
    }

    vector<int> crc2 = calcCRC(data2, g);
    vector<int> packet2 = data2;
    packet2.insert(packet2.end(), crc2.begin(), crc2.end());
    vector<int> rem2 = checkPacket(packet2, g);

    cout << "2) Проверка пакета (N = " << n2 << " бит):\n";
    cout << "   Вычисленный CRC:       ";
    printBits(crc2);
    cout << "   Остаток на приёмнике:  ";
    printBits(rem2);
    cout << "   Результат: " << (hasError(rem2) ? "ошибка обнаружена" : "ошибок нет") << "\n\n";

    // поочерёдное искажение каждого бита
    int detected = 0;
    int undetected = 0;
    int totalBits = packet2.size();

    for (int i = 0; i < totalBits; ++i) {
        vector<int> badPacket = packet2;
        badPacket[i] ^= 1;

        if (hasError(checkPacket(badPacket, g))) {
            detected++;
        } else {
            undetected++;
        }
    }

    cout << "3) Внесение одиночных ошибок (всего бит: " << totalBits << "):\n";
    cout << "   Обнаружено ошибок:    " << detected << "\n";
    cout << "   Не обнаружено ошибок: " << undetected << "\n";

    return 0;
}