"""One-day-ahead surplus forecast with expanding-window evaluation."""
from math import sin, tau
from random import Random
from statistics import mean

from sklearn.ensemble import RandomForestRegressor


def synthetic(days=126):
    rng = Random(42)
    return [max(0, round(9 + 0.07 * day + 5 * sin(tau * day / 7)
                         + rng.gauss(0, 1.7))) for day in range(days)]


def features(history):
    day = len(history)
    if day < 7:
        raise ValueError("Need one week of history")
    return [day % 7, history[-1], history[-7], mean(history[-7:])]


def predict(history):
    if len(history) < 28:
        raise ValueError("Need four weeks to train")
    model = RandomForestRegressor(n_estimators=64, min_samples_leaf=2, random_state=42)
    model.fit([features(history[:t]) for t in range(7, len(history))], history[7:])
    return float(model.predict([features(history)])[0])


def evaluate(series, horizon=28):
    if not 1 <= horizon <= len(series) - 28:
        raise ValueError("Insufficient history for this horizon")
    rows = []
    for t in range(len(series) - horizon, len(series)):
        rows.append((series[t], series[t-7], predict(series[:t])))
    return {key: round(mean(abs(r[0] - r[i]) for r in rows), 3)
            for i, key in [(1, 'weekly_naive_mae'), (2, 'forest_mae')]}


if __name__ == '__main__':
    history = synthetic()
    print(evaluate(history))
    print("Tomorrow's estimate in bags:", round(predict(history), 1))
