# SPDX-FileCopyrightText: 2026 Rustam751
#
# SPDX-License-Identifier: MIT

"""Intel x86 chip and board detection without hardware access."""

import os
import unittest
from unittest.mock import patch

from adafruit_platformdetect import Detector
from adafruit_platformdetect.constants import boards, chips


class IntelChipTests(unittest.TestCase):
    """Detect the chip from the /proc/cpuinfo model name."""

    def setUp(self):
        environment = patch.dict(os.environ, {}, clear=True)
        environment.start()
        self.addCleanup(environment.stop)
        for module in ("board", "chip"):
            platform = patch(f"adafruit_platformdetect.{module}.sys.platform", "linux")
            platform.start()
            self.addCleanup(platform.stop)

    @staticmethod
    def make_detector(model_name, board_name=None):
        cpuinfo = {"vendor_id": "GenuineIntel", "model name": model_name}
        detector = Detector()
        detector.get_cpuinfo_field = cpuinfo.get
        detector.get_device_compatible = lambda: None
        detector.get_device_model = lambda: None
        detector.get_armbian_release_field = lambda field: None
        detector.check_dt_compatible_value = lambda value: False
        detector.check_board_asset_tag_value = lambda: None
        detector.check_board_name_value = lambda: board_name
        return detector

    def test_pentium_n3710(self):
        detector = self.make_detector(
            "Intel(R) Pentium(R) CPU  N3710  @ 1.60GHz", board_name="UDOO x86"
        )
        self.assertEqual(detector.chip.id, chips.PENTIUM_N3710)
        self.assertEqual(detector.board.id, boards.UDOO_X86)

    def test_celeron_n5105(self):
        detector = self.make_detector("Intel(R) Celeron(R) N5105 @ 2.00GHz")
        self.assertEqual(detector.chip.id, chips.CELERON_N5105)

    def test_other_intel(self):
        detector = self.make_detector("Intel(R) Core(TM) i5-8250U CPU @ 1.60GHz")
        self.assertEqual(detector.chip.id, chips.GENERIC_X86)
        self.assertEqual(detector.board.id, boards.GENERIC_LINUX_PC)


if __name__ == "__main__":
    unittest.main()
