"""Tests for the calendar randomization test and the dates it rests on."""

import datetime
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))

from randomization import MEAN, lunar_table, random_starts, share, statistics, step_down
from sensitivity import _holiday_adjacent_dates


def test_share_counts_the_real_calendar():
    assert share(3.0, np.array([1.0, 2.0, 4.0])) == 0.5
    assert share(9.0, np.zeros(99)) == 0.01


def test_step_down_orders_and_never_decreases():
    z = np.array([3.0, 1.0, 2.0])
    p = step_down(z, np.array([[2.5, 0.0, 0.0], [0.0, 1.5, 0.0], [0.0, 0.0, 0.5]]))
    assert p[0] <= p[2] <= p[1]
    assert p[0] == 0.25


def test_statistics_match_the_textbook_for_independent_estimates():
    z, wald, contrast = statistics(np.full(5, 0.2), np.eye(5) * 0.01)
    assert np.allclose(z, 2.0)
    assert np.isclose(wald, 20.0)
    assert np.isclose(contrast, 0.2 / np.sqrt(MEAN @ MEAN * 0.01))


def test_lunar_months_start_on_lunar_day_one():
    days = [datetime.date(2017, 2, 1) + datetime.timedelta(days=i) for i in range(60)]
    lunar = lunar_table(days)
    assert lunar["day"].loc[datetime.date(2017, 2, 26)] == 1
    assert (lunar["month"].diff().dropna() == (lunar["day"] == 1)[1:]).all()
    starts = random_starts(lunar, 10)
    assert starts.shape == (10, lunar["month"].max() + 1)
    assert set(np.unique(starts)) <= set(range(6))


def test_day_before_a_holiday_outside_the_data_is_left_out():
    df = pd.DataFrame({"date": [datetime.date(2024, 12, 30), datetime.date(2024, 12, 31)]})
    assert _holiday_adjacent_dates(df) == {datetime.date(2024, 12, 31)}
