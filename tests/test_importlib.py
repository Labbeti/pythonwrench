#!/usr/bin/env python

import unittest
import warnings
from unittest import TestCase
from unittest.mock import patch

import pythonwrench as pw
from pythonwrench.importlib import (
    ModulePlaceholder,
    Placeholder,
    import_if_available,
    is_available_package,
    is_editable_package,
    reload_submodules,
    requires_packages,
    search_submodules,
)


class TestImportlib(TestCase):
    def test_example_1(self) -> None:
        reload_submodules(pw)

        assert is_available_package("pythonwrench")
        assert len(search_submodules(pw)) > 0
        assert is_available_package("pytest")

        assert not is_editable_package("typing_extensions")
        assert not is_editable_package("typing-extensions")

        assert is_available_package("typing_extensions")

        # ignore the UserWarning
        warnings.filterwarnings("ignore", category=UserWarning)
        assert is_available_package("typing-extensions")
        warnings.filterwarnings("default", category=UserWarning)


class TestPackaging(TestCase):
    def test_requires_packages(self) -> None:
        @requires_packages("typing_extensions")
        def f(x: int) -> int:
            return x

        @requires_packages("not_exist")
        def g(x: int) -> int:
            return x

        _ = f(1)
        with self.assertRaises(ImportError):
            _ = g(1)

    def test_import_if_available_placeholders_and_package_lists(self) -> None:
        real_module = import_if_available("json")
        self.assertEqual(real_module.dumps({"a": 1}), '{"a": 1}')

        fallback = Placeholder()
        self.assertIs(fallback.some.deep.attribute, fallback)
        self.assertIs(fallback(1, x=2), fallback)
        self.assertIs(fallback["key"], fallback)
        module_fallback = ModulePlaceholder("optional_missing")
        self.assertEqual(module_fallback.__name__, "optional_missing")
        with patch("pythonwrench.importlib.is_available_package", return_value=False):
            missing_module = import_if_available("optional_missing")
            self.assertEqual(type(missing_module).__name__, "ModulePlaceholder")
            custom = ModulePlaceholder("custom")
            self.assertIs(
                import_if_available("optional_missing", module_fallback=custom), custom
            )

        @requires_packages(["typing_extensions", "json"])
        def all_present() -> bool:
            return True

        self.assertTrue(all_present())
        with self.assertRaises(TypeError):
            requires_packages(123)  # type: ignore[arg-type]

    def test_package_discovery_branches(self) -> None:
        self.assertGreater(
            len(search_submodules(pw, only_editable=False, only_loaded=True)), 0
        )
        with patch("pythonwrench.importlib.find_spec", side_effect=AttributeError):
            self.assertFalse(is_available_package("legacy"))
        with patch("pythonwrench.importlib.find_spec", side_effect=ImportError):
            self.assertFalse(is_available_package("broken"))


if __name__ == "__main__":
    unittest.main()
