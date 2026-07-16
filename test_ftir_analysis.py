"""Simple tests for the FTIR analysis modules."""

import unittest
from pathlib import Path

import numpy as np

from ftir_analysis import detect_peaks, load_spectrum, smooth_spectrum
from ir_bands import assign_label

PROJECT = Path(__file__).resolve().parent
SAMPLE = PROJECT / "sample_data" / "sample_ftir.csv"
TEST_SAMPLE = PROJECT / "sample_data" / "test_sample_ftir.csv"


class TestIrBands(unittest.TestCase):
    def test_carbonyl(self):
        self.assertIn("C=O", assign_label(1710))

    def test_oh(self):
        self.assertIn("O-H", assign_label(3300))

    def test_unassigned(self):
        # Far outside typical mid-IR demo table with tight tol
        label = assign_label(50, tol=0)
        self.assertEqual(label, "unassigned")


class TestLoadSpectrum(unittest.TestCase):
    def test_sample_exists_and_loads(self):
        self.assertTrue(SAMPLE.exists(), f"Missing sample file: {SAMPLE}")
        wn, ab = load_spectrum(SAMPLE)
        self.assertEqual(len(wn), len(ab))
        self.assertGreater(len(wn), 100)
        # Sorted high → low
        self.assertGreater(wn[0], wn[-1])

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_spectrum(PROJECT / "sample_data" / "does_not_exist.csv")


class TestSmoothAndPeaks(unittest.TestCase):
    def test_smooth_keeps_length(self):
        wn, ab = load_spectrum(SAMPLE)
        smooth = smooth_spectrum(ab, window=15)
        self.assertEqual(len(smooth), len(ab))

    def test_detects_multiple_peaks(self):
        wn, ab = load_spectrum(SAMPLE)
        smooth = smooth_spectrum(ab)
        peaks = detect_peaks(wn, smooth, height=0.15, prominence=0.08, distance=20)
        self.assertGreaterEqual(len(peaks), 5)
        self.assertIn("label", peaks.columns)
        self.assertIn("wavenumber_cm-1", peaks.columns)

    def test_second_sample_also_works(self):
        if not TEST_SAMPLE.exists():
            self.skipTest("test_sample_ftir.csv not present")
        wn, ab = load_spectrum(TEST_SAMPLE)
        smooth = smooth_spectrum(ab)
        peaks = detect_peaks(wn, smooth, height=0.15, prominence=0.08, distance=20)
        self.assertGreaterEqual(len(peaks), 3)


if __name__ == "__main__":
    unittest.main()
