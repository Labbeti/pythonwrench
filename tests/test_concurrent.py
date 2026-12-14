#!/usr/bin/env python

import unittest
from unittest import TestCase

from pythonwrench.concurrent import ThreadPoolExecutorHelper


class TestThreadPoolExecutorHelper(TestCase):
    def test_submit_with_defaults_and_wait_reuses_executor(self) -> None:
        helper = ThreadPoolExecutorHelper(lambda x, scale=1: x * scale, scale=3)
        first = helper.submit(2)
        helper.submit(4, scale=2)
        executor = helper.executor

        self.assertEqual(helper.wait_all(shutdown=False, verbose=False), [6, 8])
        self.assertEqual(first.result(), 6)
        self.assertIs(helper.executor, executor)
        self.assertEqual(helper.futures, [])
        self.assertEqual(helper.wait_all(verbose=False), [])
        self.assertIsNone(helper.executor)

    def test_external_executor_and_propagated_worker_error(self) -> None:
        from concurrent.futures import ThreadPoolExecutor

        with ThreadPoolExecutor(max_workers=1) as executor:
            helper = ThreadPoolExecutorHelper(lambda: 5, executor=executor)
            self.assertEqual(helper.submit().result(), 5)
            self.assertEqual(helper.wait_all(shutdown=False, verbose=False), [5])
            self.assertIs(helper.executor, executor)

        failing = ThreadPoolExecutorHelper(lambda: 1 / 0)
        failing.submit()
        with self.assertRaises(ZeroDivisionError):
            failing.wait_all(verbose=False)


if __name__ == "__main__":
    unittest.main()
