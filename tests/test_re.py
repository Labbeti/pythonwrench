#!/usr/bin/env python

import re
import unittest
from unittest import TestCase

from pythonwrench.re import (
    compile_patterns,
    filter_dict_with_patterns,
    filter_iter_with_patterns,
    find_patterns,
    get_key_fn,
    match_patterns,
    sort_with_patterns,
)


class TestPatternHelpers(TestCase):
    def test_filter_and_match_with_patterns(self) -> None:
        values = ["alpha", "beta", "alphabet", "theta", "gamma"]
        self.assertEqual(
            filter_iter_with_patterns(
                values, include=["^a", re.compile("ta$")], exclude="bet"
            ),
            ["alpha", "theta"],
        )
        self.assertTrue(match_patterns("alphabet", include=None, exclude=None))
        self.assertFalse(match_patterns("alphabet", include="^z"))
        self.assertEqual(
            filter_dict_with_patterns({"alpha": 1, "beta": 2}, "a$", by="key"),
            {"alpha": 1, "beta": 2},
        )
        self.assertEqual(
            filter_dict_with_patterns({1: "one", 2: "two"}, "^t", by="value"),
            {2: "two"},
        )
        with self.assertRaises(ValueError):
            filter_dict_with_patterns({"x": 1}, by="item")  # type: ignore[arg-type]

    def test_compile_find_sort_and_match_modes(self) -> None:
        self.assertEqual(len(compile_patterns(("^a", "b$"))), 2)
        self.assertEqual(find_patterns("abc", ["z", "^a"]), 1)
        self.assertEqual(find_patterns("xyz", "^a", default=None), None)
        self.assertEqual(
            sort_with_patterns(["b", "abc", "a"], ["^ab", "^a"]), ["abc", "a", "b"]
        )
        self.assertEqual(
            sorted(["ab", "cab"], key=get_key_fn("^a", match_fn="match")), ["ab", "cab"]
        )
        with self.assertRaises(ValueError):
            match_patterns("abc", "a", match_fn="fullmatch")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
