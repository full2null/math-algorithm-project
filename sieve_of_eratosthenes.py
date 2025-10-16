def sieve_of_eratosthenes(n: int):
    # {x | 2 <= x <= n, x는 자연수}
    primes = set(range(2, n + 1))

    # 2부터 √n까지의 수 중 합성수를 제거
    # 왜 √n까지만 반복하는가?
    # 예를 들어, n = 18이라고 하자.
    # √n = 4.24...이므로 2부터 4까지의 수만 확인하면 된다.
    # 18 = 2 * 9 = 3 * 6 = √18 * √18
    # 6의 경우, 이미 3 * 6에서 확인했다.
    # 마찬가지로 9도 이미 2 * 9에서 확인했다.
    # 따라서 √n까지만 반복해도 된다.
    # {p | 2 <= p <= √n, p는 자연수}
    for p in range(2, int(n**0.5) + 1):
        # 왜 p가 primes의 원소인지 확인하는가?
        # 합성수는 이전 루프에서 제거되었기 때문이다.
        if p in primes:
            # p를 제외한 p의 배수 제거
            # {x | p * 2 <= x <= n, x는 p의 배수}
            for composite in range(p * 2, n + 1, p):
                primes.discard(composite)

    return list(primes)


if __name__ == "__main__":
    print(f"{sieve_of_eratosthenes(1000)=}")
