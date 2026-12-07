"""07.12: a lifted corner of a flat part lay in the (old, wide) growth band and was never counted.
Synthetic frames, no camera: a patch on the job that appears and stays must end as a "lift" alarm,
and the same patch inside the thin growth band must stay excused."""
import unittest
from unittest import mock

import numpy as np

from kn import detect

W, H = 320, 180


def frame(patch=False, big=False):
    f = np.full((H, W, 3), 60, np.uint8)
    f[100:140, 60:260] = 150  # the part on the bed
    if patch:
        f[100:118, 60:100] = 240  # corner lifting: brighter, it now catches the light
    if big:
        f[100:118, 60:260] = 240  # new layer over the whole top: large, but all in the growth band
    return f


def run(grow, low, big=False):
    d = detect.Detector("t")
    roi = np.zeros((H, W), np.uint8)
    roi[90:150, 50:270] = 1
    t, out = [1000.0], []
    with mock.patch.object(detect.time, "time", lambda: t[0]):
        for i in range(400):
            t[0] += 3
            a = d.feed(frame(patch=i > 150 and not big, big=i > 150 and big), "srednja", roi, grow, None, None, low)
            if a:
                out.append(a["kind"])
    return out


class LiftTest(unittest.TestCase):
    def setUp(self):
        self.low = np.zeros((H, W), np.uint8)
        self.low[90:150, 50:270] = 1
        self.thin = np.zeros((H, W), np.uint8)
        self.thin[96:104, 50:270] = 1  # top edge only

    def test_lift_reported(self):
        self.assertEqual(run(self.thin, self.low)[:1], ["lift"])

    def test_growth_excused(self):
        g = np.zeros((H, W), np.uint8)
        g[90:150, 50:270] = 1  # whole part counts as growth (old behaviour)
        self.assertEqual(run(g, None), [])

    def test_big_growth_excused(self):
        g = np.zeros((H, W), np.uint8)
        g[95:122, 50:270] = 1  # band at the top of the part
        self.assertEqual(run(g, None, big=True), [])

    def test_partly_in_band_no_pause(self):
        g = np.zeros((H, W), np.uint8)
        g[100:118, 60:160] = 1  # half of the big change inside the band
        self.assertEqual(run(g, None, big=True)[:1], ["lift"])


if __name__ == "__main__":
    unittest.main()
