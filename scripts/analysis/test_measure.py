import unittest

import numpy as np

from candidates import candidates
from measure import mono, summary


class ReadOnlyTests(unittest.TestCase):
    def test_blank(self):
        self.assertEqual(list(candidates(np.zeros((2400, 2)), -50, 160)), [])

    def test_channel_balance(self):
        x = np.arange(1, 481, dtype=float)
        self.assertAlmostEqual(mono(np.column_stack((x, x))), 0)
        self.assertAlmostEqual(mono(np.column_stack((x, x*0))), -3.0102999566)
        self.assertAlmostEqual(summary(np.column_stack((x, -x)))['lr'], -1)

    def test_opposite_polarity_and_gap(self):
        a = np.zeros((30000, 2))
        a[[150, 200, 20000]] = [0.2, -0.2]
        self.assertEqual(list(candidates(a, -50, 160)), [(6, 2595), (19856, 2545)])


if __name__ == '__main__':
    unittest.main()
