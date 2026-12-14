#!/usr/bin/env python

import tempfile
import unittest
from pathlib import Path
from unittest import TestCase

from pythonwrench.os import (
    get_num_cpus_available,
    remove_children,
    safe_rmdir,
    tree_iter,
)


class TestOS(TestCase):
    def test_example_1(self) -> None:
        assert len(list(tree_iter(".."))) > 0

    def test_example_2(self) -> None:
        Path("a/b/c").mkdir(parents=True, exist_ok=True)
        Path("a/b/d").mkdir(parents=False, exist_ok=True)
        safe_rmdir("a")

    def test_example_3(self) -> None:
        assert get_num_cpus_available() >= 0

    def test_safe_rmdir_options_and_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "root"
            (root / "empty" / "nested").mkdir(parents=True)
            (root / "has_file").mkdir()
            (root / "has_file" / "data.txt").write_text("data")

            deleted, reviewed = safe_rmdir(
                root, rm_root=False, error_on_non_empty_dir=False, dry_run=True
            )
            self.assertIn(str(root / "empty" / "nested"), deleted)
            self.assertTrue(root.exists())
            self.assertGreaterEqual(len(reviewed), 3)

            with self.assertRaises(RuntimeError):
                safe_rmdir(root)
            deleted, _ = safe_rmdir(
                root, error_on_non_empty_dir=False, rm_root=False, verbose=2
            )
            self.assertIn(str(root / "empty"), deleted)
            self.assertTrue((root / "has_file" / "data.txt").exists())

            with self.assertRaises(FileNotFoundError):
                safe_rmdir(Path(tmp) / "missing")

    def test_tree_filters_depth_sort_and_bad_root(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "root"
            (root / "z_dir" / "child").mkdir(parents=True)
            (root / "a_dir").mkdir()
            (root / "b.txt").write_text("b")
            (root / "a_dir" / "hidden.txt").write_text("x")

            lines = list(tree_iter(root, sort=True, max_depth=1))
            self.assertEqual(lines[0], "root/")
            self.assertEqual(lines[1:], ["├── a_dir/", "├── b.txt", "└── z_dir/"])
            self.assertEqual(
                list(tree_iter(root, skipfiles=True, sort=True, max_depth=1))[1:],
                ["├── a_dir/", "└── z_dir/"],
            )
            self.assertEqual(list(tree_iter(root, include="nomatch")), [])
            with self.assertRaises(ValueError):
                list(tree_iter(Path(tmp) / "absent"))

    def test_remove_children(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "root"
            root.mkdir()
            (root / "sub").mkdir()
            (root / "sub" / "file.txt").write_text("data")
            (root / "file.txt").write_text("data")
            removed = remove_children(root)
            self.assertEqual(len(removed), 2)
            self.assertTrue(root.is_dir())
            with self.assertRaises(RuntimeError):
                remove_children(Path(tmp) / "missing")


if __name__ == "__main__":
    unittest.main()
