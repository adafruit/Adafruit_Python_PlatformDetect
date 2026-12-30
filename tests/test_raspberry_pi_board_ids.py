# SPDX-FileCopyrightText: 2026 PlatformDetect contributors
#
# SPDX-License-Identifier: MIT

"""Check Raspberry Pi board family enumeration without hardware."""

import unittest
from types import SimpleNamespace
from unittest.mock import PropertyMock, patch

from adafruit_platformdetect.board import Board
from adafruit_platformdetect.constants import boards


class RaspberryPiBoardIdsTests(unittest.TestCase):
    def test_matches_detection_predicates(self):
        selectors = (
            "any_raspberry_pi_40_pin",
            "any_raspberry_pi_cm",
            "any_raspberry_pi_4_board",
            "any_raspberry_pi_5_board",
            "any_raspberry_pi_pico_id",
        )
        known_ids = {
            value
            for name, value in vars(boards).items()
            if name.isupper() and not name.startswith("_") and isinstance(value, str)
        }
        detector_board = Board(SimpleNamespace())
        with patch.object(Board, "id", new_callable=PropertyMock) as board_id:
            for selector in selectors:
                ids = boards.get_raspberry_pi_board_ids(selector)
                self.assertIsInstance(ids, tuple)
                self.assertTrue(ids)
                self.assertTrue(set(ids) <= known_ids)
                self.assertEqual(len(ids), len(set(ids)))
                for candidate in known_ids:
                    with self.subTest(selector=selector, board=candidate):
                        board_id.return_value = candidate
                        self.assertEqual(
                            candidate in ids, getattr(detector_board, selector)
                        )

    def test_overlap(self):
        self.assertIn(
            boards.RASPBERRY_PI_CM5,
            boards.get_raspberry_pi_board_ids("any_raspberry_pi_cm"),
        )
        self.assertIn(
            boards.RASPBERRY_PI_CM5,
            boards.get_raspberry_pi_board_ids("any_raspberry_pi_5_board"),
        )

    def test_unknown_selector(self):
        for selector in ("any_raspberry_pi", "any_beaglebone", "unknown"):
            with self.subTest(selector=selector), self.assertRaises(ValueError):
                boards.get_raspberry_pi_board_ids(selector)
