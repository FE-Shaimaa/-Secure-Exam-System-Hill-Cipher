# Secure Exam System Using Hill Cipher

## Installation and Running

Install the required dependency and run the application:

```bash
pip install numpy
python app.py
```

Python 3.8 or later is required.

## Sample Key

Use the following 3×3 key matrix (entered row by row):

`6 24 1 / 13 16 10 / 20 17 15`

## Demonstration Steps

1. In the **Doctor** tab, enter the key and the exam questions, then click **Encrypt** followed by **Save result**.
2. In the second tab, click **Open file**, enter the same key, and click **Decrypt**.
3. Try an incorrect key to see the error message.

## How It Works

- **Encryption:** `C = K · P mod 26`
- **Decryption:** `P = K⁻¹ · C mod 26`
- **Matrix inverse:** `K⁻¹ = det⁻¹ · adj(K) mod 26`
- **Key requirement:** `gcd(det(K), 26) = 1`
- **Encoding:** Before encryption, each byte is converted into two letters from A to P. This preserves Arabic text, numbers, and symbols. This encoding step is not encryption.
- **Padding:** The letter Z is used for padding. Since Z is not used by the encoding scheme, padding can be removed safely.
- **Header:** The word `EXAM` is encrypted together with the message to help detect an incorrect key.

## Common Questions

- **Why must the key matrix be invertible?** Because decryption requires the inverse of the key matrix.
- **What is a weakness of the Hill cipher?** It is a linear cipher and is vulnerable to known-plaintext attacks. The known `EXAM` header also reveals a portion of the plaintext structure.
- **How is the key shared?** It should be shared through a separate communication channel from the encrypted file.
- **How could the system be improved?** Use AES for encryption, RSA for key exchange, and password hashing for login authentication.
