ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A_ORD = ord("A")

# Reference letter frequencies for English (percentages), index = alphabet position
ENGLISH_FREQ = [
    8.08,  # A
    1.67,  # B
    3.18,  # C
    3.99,  # D
    12.56, # E
    2.17,  # F
    1.80,  # G
    5.27,  # H
    7.24,  # I
    0.14,  # J
    0.63,  # K
    4.04,  # L
    2.60,  # M
    7.38,  # N
    7.47,  # O
    1.91,  # P
    0.09,  # Q
    6.42,  # R
    6.59,  # S
    9.15,  # T
    2.79,  # U
    1.00,  # V
    1.89,  # W
    0.21,  # X
    1.65,  # Y
    0.07,  # Z
]


def count_letter_frequencies(text: str) -> list[float]:
    """
    Count relative frequencies of each letter (A–Z) in the text.
    Case is ignored; non-letter characters are skipped.

    Returns a list of 26 values (in percentages).
    """
    counts = [0] * 26
    total = 0

    for ch in text.upper():
        if ch.isalpha():
            counts[ord(ch) - A_ORD] += 1
            total += 1

    # Якщо текст взагалі не містить літер — повертаємо нулі
    if total == 0:
        return counts

    return [c / total * 100 for c in counts]


def find_best_shift(cipher_freq: list[float]) -> int:
    """
    Find the most likely shift of a Caesar cipher.

    Idea: try all 26 possible shifts. For each candidate shift s compute
    the dot product between the cipher text frequencies and the
    reference English frequencies.

    If the shift is correct, the frequency distribution aligns with the
    reference and the dot product will be maximal.

    Mathematically:
        score(s) = Σ english_freq[j] * cipher_freq[(j + s) % 26]

    where s is the candidate shift (0..25) and j is the letter index.
    """
    best_shift = 0
    best_score = -1.0

    for s in range(26):
        # Compute correlation between the reference and the shifted cipher distribution
        score = sum(
            ENGLISH_FREQ[j] * cipher_freq[(j + s) % 26]
            for j in range(26)
        )

        if score > best_score:
            best_score = score
            best_shift = s

    return best_shift


def apply_shift(text: str, shift: int) -> str:
    """
    Apply the inverse Caesar shift to the text.
    The shift is applied only to letters; case is preserved.
    Non-letter characters remain unchanged.
    """
    result = []

    for ch in text:
        if ch.isalpha():
            # Convert to uppercase to compute the shift
            upper = ch.upper()
            idx = ord(upper) - A_ORD
            # Зворотний зсув: (idx - shift) mod 26
            new_idx = (idx - shift) % 26
            decoded_upper = chr(new_idx + A_ORD)

            # Відновлюємо оригінальний регістр
            result.append(decoded_upper if ch.isupper() else decoded_upper.lower())
        else:
            # Digits, spaces, punctuation — unchanged
            result.append(ch)

    return "".join(result)


class FrequencyDecryptor:
    """
    Decrypts a Caesar cipher without knowing the key.

    Principles:
        1. Count letter frequencies in the cipher text.
        2. Find the shift by correlating with reference English frequencies.
        3. Apply the inverse shift to the text, preserving case.
    """

    def decrypt(self, cipher: str) -> str:
        """Full pipeline: cipher → plaintext."""
        # Step 1: count frequencies in the cipher text
        freq = count_letter_frequencies(cipher)

        # Step 2: find the most likely shift
        shift = find_best_shift(freq)

        # Step 3: decrypt the text
        return apply_shift(cipher, shift)
