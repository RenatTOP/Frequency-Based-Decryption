import sys
from frequency_decryption import FrequencyDecryptor


def main() -> None:
    cipher = input()
    decryptor = FrequencyDecryptor()
    print(decryptor.decrypt(cipher))


if __name__ == "__main__":
    main()
