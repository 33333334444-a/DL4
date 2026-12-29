#include <iostream>

// Сумма цифр трёхзначного натурального числа
int main() {
    int n;
    std::cin >> n;

    int a = n / 100;
    int b = n / 10 % 10;
    int c = n % 10;

    std::cout << a * b * c << std::endl;
    return 0;
}
