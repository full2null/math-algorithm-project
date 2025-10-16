import math
import random

from sieve_of_eratosthenes import sieve_of_eratosthenes


def generate_keys(upper_limit: int):
    # 에라토스테네스의 체를 이용해 소수를 구함
    primes = sieve_of_eratosthenes(upper_limit)

    # 서로 다른 두 소수 p, q 선택
    p = random.choice(primes)
    primes.remove(p)  # p != q
    q = random.choice(primes)

    n = p * q

    phi_n = (p - 1) * (q - 1)

    # 1 < e < phi_n이고 phi_n과 서로소인 정수 e 선택
    e = random.choice([x for x in range(2, phi_n) if math.gcd(x, phi_n) == 1])

    # e의 모듈러 역수인 d 계산
    d = pow(e, -1, phi_n)

    # 공개키: n, e
    # 개인키: d
    return (n, e), d


def encrypt(plaintext: str, public_keys: tuple[int, int]):
    n, e = public_keys

    ciphertext: list[int] = []

    for char in plaintext:
        # 문자를 수로 변환한 뒤, 이를 e제곱하고 n으로 나눈 나머지를 암호화된 문자로 사용
        encrypted_char = pow(ord(char), e, n)

        ciphertext.append(encrypted_char)

    return ciphertext


def decrypt(ciphertext: list[int], public_keys: tuple[int, int], private_key: int):
    n = public_keys[0]
    d = private_key

    decrypted_ciphertext: list[str] = []

    for encrypted_char in ciphertext:
        # 암호화된 문자를 d제곱하고 n으로 나눈 나머지를 복호화
        char = chr(pow(encrypted_char, d, n))

        decrypted_ciphertext.append(char)

    plaintext = "".join(decrypted_ciphertext)

    return plaintext


if __name__ == "__main__":
    # 암호화 과정에서 ord(char) < n이어야 하므로 upper_limit을 충분히 크게 설정
    public_keys, private_key = generate_keys(10000)

    plaintext = input("평문을 입력하세요: ")

    ciphertext = encrypt(plaintext, public_keys)
    decrypted_ciphertext = decrypt(ciphertext, public_keys, private_key)

    print()
    print(f"공개키: n = {public_keys[0]}, e = {public_keys[1]}")
    print(f"개인키: d = {private_key}")

    print()
    print(f"평문: {plaintext}")
    print(f"암호문: {ciphertext}")
    print(f"복호문: {decrypted_ciphertext}")
