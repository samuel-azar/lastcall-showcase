import unittest
from forecast import features, predict, evaluate, synthetic


class ForecastTest(unittest.TestCase):
    def test_features(self):
        self.assertEqual(features(range(7)), [0, 6, 0, 3])

    def test_constant(self):
        self.assertEqual(evaluate([5]*30, 2), dict(weekly_naive_mae=0, forest_mae=0))

    def test_target_not_used(self):
        data = synthetic(35)
        prediction = predict(data[:-1])
        data[-1] = 10000
        self.assertAlmostEqual(evaluate(data, 1)['forest_mae'], 10000-prediction, places=3)

    def test_short_history(self):
        with self.assertRaises(ValueError):
            predict([0]*27)
