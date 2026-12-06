def is_prime(n):
    """Return True if n is a prime number, False otherwise."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def main():
    primes = [n for n in range(25, 150) if is_prime(n)]
    print(f"Prime numbers between {min(primes)} and {max(primes)}:")
    print(primes)


if __name__ == "__main__":
    main()
