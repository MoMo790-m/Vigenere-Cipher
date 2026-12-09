# Vigenere Cipher

Python implementation of the Vigenere cipher.

- Course: CS436 Selected Topics I - Cryptography and Network Security
- University: Zagazig University, Faculty of Computers and Informatics
- Material: Lecture 03, Classical Encryption Techniques (polyalphabetic ciphers, slides 38 to 41)

## How the algorithm works

The Vigenere cipher is a polyalphabetic substitution cipher. Each letter of the key is used as a Caesar cipher key for one plaintext letter. The steps in the lecture are:

1. Write the plaintext out.
2. Write the keyword repeated above it.
3. Use each key letter as a Caesar cipher key.
4. Encrypt the corresponding plaintext letter.

Each letter is given a number: a = 0, b = 1, ..., z = 25.

| Operation  | Formula              |
|------------|----------------------|
| Encryption | c = (p + k) mod 26   |
| Decryption | p = (c - k) mod 26   |

Here p is the plaintext letter, k is the key letter and c is the ciphertext letter.

## Example from the lecture

```
key        : deceptivedeceptivedeceptive
plaintext  : wearediscoveredsaveyourself
ciphertext : ZICVTWQNGRZGVTWAVZHCQYGLMGJ
```

The first letters step by step:

| Plaintext p | Key k  | p + k | (p + k) mod 26 | Ciphertext c |
|-------------|--------|-------|----------------|--------------|
| w = 22      | d = 3  | 25    | 25             | Z            |
| e = 4       | e = 4  | 8     | 8              | I            |
| a = 0       | c = 2  | 2     | 2              | C            |
| r = 17      | e = 4  | 21    | 21             | V            |
| e = 4       | p = 15 | 19    | 19             | T            |
| d = 3       | t = 19 | 22    | 22             | W            |
| i = 8       | i = 8  | 16    | 16             | Q            |
| s = 18      | v = 21 | 39    | 13             | N            |

Notice the last row: 18 + 21 = 39, which is larger than 25, so mod 26 wraps it around to 13 (N).

The same result can be read from the Vigenere table in the lecture (slide 39): take the row of the key letter and the column of the plaintext letter.

## Requirements

- Python 3.6 or newer
- No external libraries

## How to run

```
python vigenere.py
```

On some systems the command is `python3 vigenere.py`.

The program shows a menu:

```
1. Encrypt
2. Decrypt
3. Run the example from the lecture
4. Exit
```

## How to run the tests

```
python test_vigenere.py
```

The tests check the lecture example, a second known example, every cell of the Vigenere table, encryption followed by decryption, and invalid keys.

## Code structure

| Function                  | Purpose                                                        |
|---------------------------|----------------------------------------------------------------|
| `clean_text(text)`        | Keeps only English letters and converts them to lowercase      |
| `check_key(key)`          | Checks that the key is not empty and has only English letters  |
| `repeat_key(key, length)` | Repeats the key to the same length as the text                 |
| `encrypt(plaintext, key)` | Applies c = (p + k) mod 26 to each letter                      |
| `decrypt(ciphertext, key)`| Applies p = (c - k) mod 26 to each letter                      |
| `main()`                  | Menu for the user                                              |

## How the code works

`encrypt` follows the four steps of the lecture:

1. `check_key` makes sure the key is valid and converts it to lowercase.
2. `clean_text` removes everything except letters from the plaintext (step 1: write the plaintext out).
3. `repeat_key` repeats the key until it is as long as the plaintext (step 2: write the keyword repeated).
4. A loop takes one plaintext letter and one key letter at a time, converts both to numbers, and applies `c = (p + k) mod 26` (steps 3 and 4: use the key letter as a Caesar key and encrypt the letter).

`decrypt` does the same, but it subtracts the key number: `p = (c - k) mod 26`. Python's `%` operator always gives a result from 0 to 25 here, even when `c - k` is negative, so no extra step is needed.

## Security of the Vigenere cipher (from the lecture)

- Each plaintext letter can become different ciphertext letters, depending on which key letter is above it. So letter frequencies are hidden, but not completely lost.
- To break the cipher, first guess the key length. If the key length is N, the cipher is N Caesar ciphers. The plaintext letters at positions k, N+k, 2N+k, ... are encrypted by the same Caesar cipher, so each one can be attacked separately with letter frequencies.
- Repeated patterns in the ciphertext help to guess the key length. In the example above, "VTW" appears twice, 9 letters apart, which suggests a key length of 3 or 9. The real key, "deceptive", has 9 letters. A repetition can also be a random coincidence.

## Notes

- Spaces, digits, punctuation and other symbols in the message are removed before encryption. This matches the lecture example, where the plaintext is written without spaces.
- Upper and lower case are treated the same.
- The ciphertext is printed in uppercase and the plaintext in lowercase, as in the lecture.
- The key must contain only English letters. Spaces at the start or the end of the key are ignored.
