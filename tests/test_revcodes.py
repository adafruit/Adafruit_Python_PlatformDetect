# SPDX-FileCopyrightText: 2026 Rustam751
#
# SPDX-License-Identifier: MIT

"""Raspberry Pi revision code decoding without hardware access."""

import unittest

from adafruit_platformdetect.revcodes import PiDecoder


class PiDecoderMemoryTests(unittest.TestCase):
    """Decode the memory size field of new-style revision codes."""

    def test_8gb_pi_5(self):
        """A Pi 5 8GB code decodes as before."""
        decoder = PiDecoder("d04170")
        self.assertTrue(decoder.is_valid_code())
        self.assertEqual(decoder.memory_size, "8GB")

    def test_16gb_pi_5(self):
        """Memory field value 6 is 16GB."""
        decoder = PiDecoder("e04171")
        self.assertTrue(decoder.is_valid_code())
        self.assertEqual(decoder.memory_size, "16GB")
        self.assertEqual(decoder.type, "5")


if __name__ == "__main__":
    unittest.main()
