#!/usr/bin/env python

import unittest
from unittest import TestCase

from pythonwrench.time import Ticker


class TestTicker(TestCase):
    def test_tick_and_elapsed_time(self) -> None:
        times = iter([10.0, 12.5, 15.0, 17.5])
        ticker = Ticker(get_time_fn=lambda: next(times))
        self.assertEqual(ticker.tick(), 2.5)
        self.assertEqual(ticker.get_elapsed_duration(), 2.5)
        self.assertEqual(ticker.tick(), 5.0)

    def test_set_previous_tick_and_context_manager(self) -> None:
        times = iter([23.0, 25.0, 28.0])
        ticker = Ticker(get_time_fn=lambda: next(times), prev_tick=18.0)
        ticker.set_prev_tick(20.0)
        self.assertEqual(ticker.get_elapsed_duration(), 3.0)
        with ticker as entered:
            self.assertIs(entered, ticker)
        self.assertEqual(ticker.get_elapsed_duration(), 3.0)


if __name__ == "__main__":
    unittest.main()
