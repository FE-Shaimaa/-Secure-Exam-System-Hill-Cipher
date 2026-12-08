"""Hill Cipher (3x3, mod 26)."""
from math import gcd
import numpy as np

MOD = 26
N = 3
HEADER = "EXAM\n"  # used to detect a wrong key after decryption


def parse_key(values):
    """Turn 9 integers into a valid key matrix."""
    try:
        nums = [int(v) % MOD for v in values]
    except ValueError:
        raise ValueError("Key must contain 9 integers.")
    if len(nums) != N * N:
        raise ValueError("Key must contain 9 integers.")
    key = np.array(nums).reshape(N, N)
    if gcd(determinant(key), MOD) != 1:
        raise ValueError("Invalid key: determinant has no inverse mod 26.")
    return key


def determinant(m):
    a, b, c, d, e, f, g, h, i = (int(x) for x in m.flatten())
    return (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)) % MOD


def inverse_key(key):
    """K^-1 = det^-1 * adjugate(K)  (mod 26)."""
    a, b, c, d, e, f, g, h, i = (int(x) for x in key.flatten())
    adj = np.array([
        [e*i - f*h, c*h - b*i, b*f - c*e],
        [f*g - d*i, a*i - c*g, c*d - a*f],
        [d*h - e*g, b*g - a*h, a*e - b*d],
    ])
    return (pow(determinant(key), -1, MOD) * adj) % MOD


def apply_matrix(letters, matrix):
    """Multiply each block of 3 letters by the matrix."""
    out = []
    for i in range(0, len(letters), N):
        vector = np.array([ord(ch) - ord('A') for ch in letters[i:i+N]])
        out.extend(chr(int(v) + ord('A')) for v in matrix.dot(vector) % MOD)
    return ''.join(out)


# Encoding step (not encryption): each byte -> two letters from A..P,
# so Arabic, digits, symbols and new lines are all preserved.
def encode(text):
    return ''.join(chr(65 + (b >> 4)) + chr(65 + (b & 15))
                   for b in text.encode('utf-8'))


def decode(letters):
    if len(letters) % 2 or any(not 'A' <= ch <= 'P' for ch in letters):
        raise ValueError
    data = bytes((ord(x) - 65) * 16 + (ord(y) - 65)
                 for x, y in zip(letters[::2], letters[1::2]))
    return data.decode('utf-8')


def encrypt(text, key):
    letters = encode(HEADER + text)
    letters += 'Z' * (-len(letters) % N)  # Z never appears in encoded text
    return apply_matrix(letters, key)


def decrypt(cipher, key):
    cipher = ''.join(cipher.split()).upper()
    if not cipher or len(cipher) % N or any(not 'A' <= ch <= 'Z' for ch in cipher):
        raise ValueError("Invalid cipher text.")
    try:
        text = decode(apply_matrix(cipher, inverse_key(key)).rstrip('Z'))
    except ValueError:
        text = ''
    if not text.startswith(HEADER):
        raise ValueError("Wrong key or damaged file.")
    return text[len(HEADER):]
