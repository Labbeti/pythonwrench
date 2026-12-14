#!/usr/bin/env python

import os
import tempfile
import unittest
from pathlib import Path
from unittest import TestCase

from pythonwrench.csv import (
    dump_csv,
    dumps_csv,
    load_csv,
    loads_csv,
    read_csv,
    save_csv,
)
from pythonwrench.json import read_json, save_json
from pythonwrench.jsonl import dumps_jsonl, loads_jsonl
from pythonwrench.pickle import (
    dump_pickle,
    dumps_pickle,
    loads_pickle,
    read_pickle,
    save_pickle,
)
from pythonwrench.serialization.yaml import (
    IgnoreTagLoader,
    SplitTagLoader,
    _yaml_fallback,
    dumps_yaml,
    loads_yaml,
    yaml_is_available,
)
from pythonwrench.serialization.yaml.definitions import ParserError, ScannerError


class TestCSV(TestCase):
    def test_examples_1(self) -> None:
        examples = [{"a": 1, "b": 2}, {"a": 3, "b": 4}]
        expected_with_header = "a,b\r\n1,2\r\n3,4\r\n"
        assert dumps_csv(examples) == expected_with_header

        expected_without_header = "1,2\r\n3,4\r\n"
        assert dumps_csv(examples, header=False) == expected_without_header

        expected_from_dumped = [{"a": "1", "b": "2"}, {"a": "3", "b": "4"}]
        assert loads_csv(expected_with_header) == expected_from_dumped

    def test_examples_2(self) -> None:
        examples = [{"a": "1", "b": "2"}, {"a": "3", "b": "4"}]
        tmp_dpath = Path(tempfile.gettempdir())

        tmp_fpath = tmp_dpath.joinpath("subdir", "test.csv")
        save_csv(examples, tmp_fpath, on_exists="overwrite", make_parents=True)
        result = read_csv(tmp_fpath, orient="list")

        assert examples == result
        os.remove(tmp_fpath)

    def test_examples_3(self) -> None:
        tmp_dpath = Path(tempfile.gettempdir())
        tmp_fpath = tmp_dpath / "subdir" / "test_csv_3.csv"

        data = {"a": [1, 2]}
        lineterminator = "\n"
        expected = f"a{lineterminator}1{lineterminator}2{lineterminator}"

        content = dump_csv(data, tmp_fpath, lineterminator=lineterminator)
        assert content == expected

    def test_examples_4(self) -> None:
        lineterminator = "\r\n"
        dumped = f"a{lineterminator}1{lineterminator}2{lineterminator}"
        expected = {"a": ["1", "2"]}

        data = loads_csv(dumped, lineterminator=lineterminator, orient="dict")
        assert data == expected

    def test_csv_comments_stripping_and_validation(self) -> None:
        content = "name , value \n# ignored, row \n alice , 1 \n"
        self.assertEqual(
            loads_csv(content, comment_start="#", strip_content=True),
            [{"name": "alice", "value": "1"}],
        )
        with tempfile.TemporaryDirectory() as tmp:
            tsv_path = Path(tmp) / "data.tsv"
            tsv_path.write_text("a\tb\n1\t2\n")
            self.assertEqual(
                load_csv(tsv_path, delimiter=None, orient="dict"),
                {"a": ["1"], "b": ["2"]},
            )
        with self.assertRaises(ValueError):
            loads_csv("a,b\n1,2\n", orient="other")  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            loads_csv("a,b\n1,2\n", delimiter=None)

    def test_csv_dump_alignment_and_input_errors(self) -> None:
        content = dumps_csv([{"a": "x\ny", "b": 2}], align_content=True)
        self.assertIn("x\\ny", content)
        self.assertIn("a", content)
        with self.assertRaises(TypeError):
            dumps_csv("not rows")  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            dumps_csv({"a": [1], "b": [1, 2]})


class TestJSON(TestCase):
    def test_example_1(self) -> None:
        tmp_fpath = Path(tempfile.gettempdir()).joinpath("test.json")
        data = {"x": [1, 2], "y": "abc", "z": None}
        save_json(data, tmp_fpath)
        result = read_json(tmp_fpath)
        assert data == result
        os.remove(tmp_fpath)


class TestJSONL(TestCase):
    def test_example_1(self) -> None:
        data = [{"a": 1, "b": 2}, {"c": 3, "d": 4}]
        content = dumps_jsonl(data)
        assert loads_jsonl(content) == data


class TestPickle(TestCase):
    def test_example_1(self) -> None:
        data = [{"a": 1, "b": 2}, {"c": 3, "d": 4}]
        dumped = dumps_pickle(data)
        result = loads_pickle(dumped)
        assert data == result

        tmpdir = Path(tempfile.gettempdir())
        tmpdir.mkdir(parents=True, exist_ok=True)
        fpath = tmpdir / "test.pickle"

        save_pickle(data, fpath)
        result = read_pickle(fpath)
        fpath.unlink()

        assert data == result

    def test_example_2(self) -> None:
        tmpdir = Path(tempfile.gettempdir())
        tmpdir.mkdir(parents=True, exist_ok=True)
        fpath = tmpdir / "test.pickle"

        data = [{"a": 10, "b": 20}, {"c": 30, "d": 40}]
        dumped = dump_pickle(data, fpath)
        assert dumped == fpath.read_bytes()
        fpath.unlink()


class TestYAML(TestCase):
    def test_load(self) -> None:
        data = {"a": [1, 2], "b": "b_value"}

        if yaml_is_available():
            dumped = dumps_yaml(data)
            result = loads_yaml(dumped)
            assert data == result
        else:
            with self.assertRaises(ImportError):
                _ = dumps_yaml(data)
            with self.assertRaises(ImportError):
                _ = loads_yaml("a: 1")

    @unittest.skipUnless(yaml_is_available(), "PyYAML is optional")
    def test_yaml_error_modes_and_custom_tag_loaders(self) -> None:
        malformed = "a: ["
        with self.assertRaises((ParserError, ScannerError)):
            loads_yaml(malformed)
        self.assertIsNone(loads_yaml(malformed, on_error="return_default"))
        self.assertEqual(
            loads_yaml(malformed, on_error="return_default", default={"ok": 1}),
            {"ok": 1},
        )
        with self.assertRaises(ValueError):
            loads_yaml(malformed, on_error="bad")  # type: ignore[arg-type]

        tagged = "value: !!python/tuple [1, 2]"
        self.assertEqual(loads_yaml(tagged, Loader=IgnoreTagLoader), {"value": [1, 2]})
        self.assertEqual(
            loads_yaml(tagged, Loader=SplitTagLoader),
            {"value": {"_target_": "yaml.org,2002:python/tuple", "_args_": [1, 2]}},
        )

    def test_optional_yaml_fallback_reports_missing_dependency(self) -> None:
        with self.assertRaises(NotImplementedError):
            _yaml_fallback.load("a: 1")
        with self.assertRaises(NotImplementedError):
            _yaml_fallback.dump({"a": 1})


if __name__ == "__main__":
    unittest.main()
