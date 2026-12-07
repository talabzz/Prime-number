#include <iostream>

int main() {
	long long number;
	if (!(std::cin >> number)) {
		return 1;
	}

	bool isPrime = number >= 2;
	for (long long divisor = 2; isPrime && divisor <= number / divisor; ++divisor) {
		if (number % divisor == 0) {
			isPrime = false;
		}
	}

	std::cout << (isPrime ? "Prime" : "Not prime") << '\n';
	return 0;
}
