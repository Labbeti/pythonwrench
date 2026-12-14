#!/usr/bin/env python

import random
import tempfile
import unittest
from pathlib import Path
from typing import Dict, List
from unittest import TestCase

import pythonwrench as pw
from pythonwrench.disk_cache import remove_fn_cache


class TestDiskCache(TestCase):
    def test_disk_cache_example_1(self) -> None:
        def heavy_processing(x: float):
            return random.random() * x

        x = random.random()
        with tempfile.TemporaryDirectory() as tmpdir:
            data1 = pw.disk_cache_call(heavy_processing, x, cache_dpath=tmpdir)
            data2 = pw.disk_cache_call(heavy_processing, x, cache_dpath=tmpdir)
            data3 = pw.disk_cache_call(heavy_processing, x * 2, cache_dpath=tmpdir)

        assert data1 == data2
        assert data1 != data3

    def test_disk_cache_example_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            self._test_json_cache(Path(tmpdir))

    def _test_json_cache(self, cache_dpath: Path) -> None:
        @pw.disk_cache_decorator(
            cache_dpath=cache_dpath,
            cache_fname_fmt="{fn_name}_{checksum}_x={x}.json",
            cache_load_fn=pw.load_json,
            cache_dump_fn=pw.dump_json,
        )
        def heavy_processing(x: float) -> float:
            return random.random() * x

        x = random.random()
        data1 = heavy_processing(x)
        data2 = heavy_processing(x)
        data3 = heavy_processing(x * 2)

        assert data1 == data2
        assert data1 != data3

    def test_disk_cache_example_3(self) -> None:
        cache_fname = "disk_cache_example_3.csv"
        with tempfile.TemporaryDirectory() as tmpdir:

            @pw.disk_cache_decorator(
                cache_dpath=tmpdir,
                cache_saving_backend="csv",
                cache_fname_fmt=cache_fname,
            )
            def disk_cache_example_3(num: int) -> List[Dict[str, str]]:
                return pw.dict_list_to_list_dict(
                    {"a": ["a"] * num, "b": ["b"] * num},
                    "same",
                )

            outputs = disk_cache_example_3(10)

            assert disk_cache_example_3(10) == outputs
            assert (disk_cache_example_3.cache_fn_dpath / cache_fname).is_file()  # type: ignore

    def test_cache_force_and_disabled_cache(self) -> None:
        calls = []

        def compute(value: int) -> int:
            calls.append(value)
            return len(calls)

        with tempfile.TemporaryDirectory() as tmpdir:
            cached = pw.disk_cache_decorator(compute, cache_dpath=tmpdir)
            assert cached(1) == 1
            assert cached(1) == 1
            forced = pw.disk_cache_decorator(
                compute, cache_dpath=tmpdir, cache_force=True
            )
            assert forced(1) == 2
            uncached = pw.disk_cache_decorator(
                compute, cache_dpath=tmpdir, cache_enable=False
            )
            assert uncached(1) == 3

    def test_remove_fn_cache(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:

            def compute(value: int) -> int:
                return value * 2

            cached = pw.disk_cache_decorator(compute, cache_dpath=tmpdir)
            assert cached(4) == 8
            cache_dir = cached.cache_fn_dpath  # type: ignore[attr-defined]
            assert cache_dir.is_dir()
            remove_fn_cache(compute, cache_dpath=tmpdir)
            assert not cache_dir.exists()


if __name__ == "__main__":
    unittest.main()
