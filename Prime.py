def is_prime(number):
	"""Return True if number is prime, otherwise False."""
	if number < 2:
		return False
	if number == 2:
		return True
	if number % 2 == 0:
		return False

	divisor = 3
	while divisor * divisor <= number:
		if number % divisor == 0:
			return False
		divisor += 2
	return True


if __name__ == "__main__":
	value = int(input("Enter an integer: "))
	print("Prime" if is_prime(value) else "Not prime")
