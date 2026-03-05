import unittest
from transposition import encrypt, decrypt, prepare_plaintext


class TestCipher(unittest.TestCase):
    def test_encrypt_produces_5letter_groups(self):
        groups = encrypt("HELLO WORLD").split(' ')
        for g in groups[:-1]:
            self.assertEqual(len(g), 5)

    def test_decrypt_roundtrip(self):
        self.assertEqual(decrypt(encrypt("ATTACK AT DAWN")), "ATTACKATDAWN")

    def test_main_message(self):
        message = "Be at the third pillar from the left outside the lyceum theatre tonight at seven. If you are distrustful bring two friends."
        self.assertEqual(decrypt(encrypt(message)), prepare_plaintext(message))

    def test_case_insensitive(self):
        self.assertEqual(encrypt("HELLO"), encrypt("hello"))

    def test_padding_stripped_on_decrypt(self):
        self.assertEqual(decrypt(encrypt("HI")), "HI")


if __name__ == "__main__":
    unittest.main(verbosity=2)