"""Tests for vigenere.py. Run with:  python test_vigenere.py"""

import unittest

from vigenere import ALPHABET, encrypt, decrypt, clean_text, check_key, repeat_key


class TestVigenere(unittest.TestCase):

    def test_lecture_example_encrypt(self):
        # Example from Lecture 03, slide 38
        self.assertEqual(
            encrypt("wearediscoveredsaveyourself", "deceptive"),
            "ZICVTWQNGRZGVTWAVZHCQYGLMGJ",
        )

    def test_lecture_example_decrypt(self):
        self.assertEqual(
            decrypt("ZICVTWQNGRZGVTWAVZHCQYGLMGJ", "deceptive"),
            "wearediscoveredsaveyourself",
        )

    def test_known_example(self):
        # Standard Vigenere example: ATTACKATDAWN with key LEMON
        self.assertEqual(encrypt("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")
        self.assertEqual(decrypt("LXFOPVEFRNHR", "LEMON"), "attackatdawn")

    def test_matches_vigenere_table(self):
        # Row k of the table in the lecture is the alphabet shifted left by k.
        for k in range(26):
            row = ALPHABET[k:] + ALPHABET[:k]
            for p in range(26):
                self.assertEqual(encrypt(ALPHABET[p], ALPHABET[k]), row[p].upper())

    def test_round_trip(self):
        for text, key in [("hello", "a"), ("meetmeafterthetogaparty", "key"),
                          ("short", "averylongkeyword"), ("zzzz", "z")]:
            self.assertEqual(decrypt(encrypt(text, key), key), text)

    def test_key_a_does_not_change_text(self):
        self.assertEqual(encrypt("hello", "a"), "HELLO")

    def test_key_longer_than_text(self):
        # h+l = 7+11 = 18 = S,  i+o = 8+14 = 22 = W
        self.assertEqual(encrypt("hi", "longkey"), "SW")

    def test_case_is_ignored(self):
        self.assertEqual(encrypt("HeLLo", "KeY"), encrypt("hello", "key"))

    def test_non_letters_are_removed(self):
        self.assertEqual(clean_text("Hello, World 123!"), "helloworld")
        self.assertEqual(encrypt("Hello, World!", "key"), encrypt("helloworld", "key"))

    def test_repeat_key(self):
        self.assertEqual(repeat_key("abc", 7), "abcabca")
        self.assertEqual(repeat_key("abc", 0), "")

    def test_invalid_keys(self):
        for bad_key in ["", "   ", "abc1", "a b", "key!"]:
            with self.assertRaises(ValueError):
                check_key(bad_key)
            with self.assertRaises(ValueError):
                encrypt("hello", bad_key)

    def test_key_must_use_english_letters_only(self):
        # "\u212a" is the Kelvin sign. It looks like K and becomes "k" when
        # lowercased, but it is not an English letter, so it must be rejected.
        # "\u00e9" is an accented e and the last key is an Arabic word.
        for bad_key in ["\u212a", "caf\u00e9", "\u0643\u0644\u0645\u0629"]:
            with self.assertRaises(ValueError):
                check_key(bad_key)

    def test_check_key_returns_lowercase(self):
        self.assertEqual(check_key("DeCePtIvE"), "deceptive")
        self.assertEqual(check_key("  key  "), "key")

    def test_decrypt_ignores_spaces_and_case(self):
        self.assertEqual(
            decrypt("zicvtw qngrzgvtwavzhcqyglmgj", "DECEPTIVE"),
            "wearediscoveredsaveyourself",
        )


if __name__ == "__main__":
    unittest.main()
