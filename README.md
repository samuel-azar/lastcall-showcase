# Last Call · Forecasting tomorrow’s surplus

[Last Call](https://downloadlc.com) connects food businesses with customers who pick up surplus food. As founder, I wanted to explore a practical planning question. Can a store get a useful estimate of tomorrow’s leftover bags using only historical counts?

This standalone experiment uses **126 simulated days** with a weekly pattern, mild growth and noise. It has no connection to merchant data or the live app.

## What won?

| Model | Mean absolute error in bags ↓ |
| --- | ---: |
| Same weekday last week | **1.893** |
| Random forest | 2.116 |

Keep the weekly rule for this simulation. Over the final 28 days it missed by about 0.22 fewer bags per day. The forest adds training cost without improving this result.

Run `python forecast.py`. For each test day the model trains again using only earlier days. Features are weekday, yesterday’s count, the previous week's count and a trailing seven-day mean. The estimate is a planning aid. A merchant still confirms actual availability.

A real evaluation would distinguish unsold inventory from capped listings, test across stores and holidays, and compare the cost of overestimating against underestimating. Simulated results do not predict production performance.

## Reproduce

Use Python 3.12 in a fresh virtual environment.
Install dependencies with `python -m pip install -r requirements.txt`.
Run `python -m unittest -v` from the repository root. The demo and its tests run locally.
