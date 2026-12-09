"""
Vigenere Cipher
CS436: Cryptography and Network Security - Zagazig University

This program follows Lecture 03 (Classical Encryption Techniques):
    1. Write the plaintext out.
    2. Write the keyword repeated above it.
    3. Use each key letter as a Caesar cipher key.
    4. Encrypt the corresponding plaintext letter.

Each letter is given a number: a = 0, b = 1, ..., z = 25.
    Encryption: c = (p + k) mod 26
    Decryption: p = (c - k) mod 26
"""

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
LETTERS = ALPHABET + ALPHABET.upper()


def clean_text(text):
    """Keep only the English letters and return them in lowercase."""
    result = ""
    for ch in text:
        if ch in LETTERS:
            result += ch.lower()
    return result


def check_key(key):
    """Return the key in lowercase, or raise ValueError if it is not valid."""
    key = key.strip()
    if key == "":
        raise ValueError("The key cannot be empty.")
    for ch in key:
        if ch not in LETTERS:
            raise ValueError(
                "The key must contain only English letters "
                "(no spaces, digits or symbols)."
            )
    return key.lower()


def repeat_key(key, length):
    """Repeat the key until it is exactly `length` letters long."""
    repeated = ""
    for i in range(length):
        repeated += key[i % len(key)]
    return repeated


def encrypt(plaintext, key):
    """Encrypt the plaintext. The result is in uppercase."""
    key = check_key(key)
    plaintext = clean_text(plaintext)
    full_key = repeat_key(key, len(plaintext))

    ciphertext = ""
    for p_letter, k_letter in zip(plaintext, full_key):
        p = ALPHABET.index(p_letter)       # plaintext letter as a number
        k = ALPHABET.index(k_letter)       # key letter as a number
        c = (p + k) % 26                   # c = (p + k) mod 26
        ciphertext += ALPHABET[c]
    return ciphertext.upper()


def decrypt(ciphertext, key):
    """Decrypt the ciphertext. The result is in lowercase."""
    key = check_key(key)
    ciphertext = clean_text(ciphertext)
    full_key = repeat_key(key, len(ciphertext))

    plaintext = ""
    for c_letter, k_letter in zip(ciphertext, full_key):
        c = ALPHABET.index(c_letter)       # ciphertext letter as a number
        k = ALPHABET.index(k_letter)       # key letter as a number
        p = (c - k) % 26                   # p = (c - k) mod 26
        plaintext += ALPHABET[p]
    return plaintext


def read_key():
    """Ask the user for a key until a valid one is entered."""
    while True:
        key = input("Enter the key (letters only): ")
        try:
            return check_key(key)
        except ValueError as error:
            print("Error:", error)


def show_encryption(plaintext, key):
    """Print the key, plaintext and ciphertext in the same layout as the lecture."""
    key = check_key(key)
    plaintext = clean_text(plaintext)
    print()
    print("Key        :", repeat_key(key, len(plaintext)))
    print("Plaintext  :", plaintext)
    print("Ciphertext :", encrypt(plaintext, key))


def show_decryption(ciphertext, key):
    """Print the key, ciphertext and plaintext."""
    key = check_key(key)
    ciphertext = clean_text(ciphertext)
    print()
    print("Key        :", repeat_key(key, len(ciphertext)))
    print("Ciphertext :", ciphertext.upper())
    print("Plaintext  :", decrypt(ciphertext, key))


def run_lecture_example():
    """Run the example given in the lecture and compare it with the slide."""
    key = "deceptive"
    plaintext = "wearediscoveredsaveyourself"
    expected = "ZICVTWQNGRZGVTWAVZHCQYGLMGJ"

    show_encryption(plaintext, key)
    result = encrypt(plaintext, key)
    print("Lecture    :", expected)
    print("Match      :", result == expected)


def main():
    print("Vigenere Cipher")

    while True:
        print()
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Run the example from the lecture")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            message = input("Enter the plaintext: ")
            if clean_text(message) == "":
                print("Error: the text must contain at least one letter.")
                continue
            key = read_key()
            show_encryption(message, key)

        elif choice == "2":
            message = input("Enter the ciphertext: ")
            if clean_text(message) == "":
                print("Error: the text must contain at least one letter.")
                continue
            key = read_key()
            show_decryption(message, key)

        elif choice == "3":
            run_lecture_example()

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Error: please enter a number from 1 to 4.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")
