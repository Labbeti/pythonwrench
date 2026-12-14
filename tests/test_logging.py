#!/usr/bin/env python

import io
import logging
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

import pythonwrench.logging as pw_logging
from pythonwrench.logging import (
    VERBOSE_WARNING,
    MkdirFileHandler,
    _verbose_to_logging_level,
    get_current_file_logger,
    get_ipython_name,
    get_null_logger,
    log_once,
    running_on_interpreter,
    running_on_notebook,
    running_on_terminal,
    setup_logging_level,
    setup_logging_verbose,
)


class TestOS(TestCase):
    def test_example_1(self) -> None:
        assert get_ipython_name() is None
        assert get_current_file_logger() == logging.getLogger(__name__)

        logger = get_null_logger()
        setup_logging_verbose(logger, verbose=VERBOSE_WARNING)
        assert logger.level == _verbose_to_logging_level(VERBOSE_WARNING)

    def test_setup_streams_and_logger_resolution(self) -> None:
        logger = logging.getLogger("pythonwrench.test.setup")
        stream = io.StringIO()
        setup_logging_level(
            logger, logging.DEBUG, fmt="%(message)s", stream=stream, autoreload=False
        )
        logger.info("first")
        self.assertIn("first", stream.getvalue())
        handler_count = len(logger.handlers)

        setup_logging_level(
            logger,
            logging.INFO,
            fmt="UPDATED %(message)s",
            stream=stream,
            autoreload=False,
        )
        self.assertEqual(len(logger.handlers), handler_count)
        self.assertEqual(logger.level, logging.INFO)
        formatter = logger.handlers[0].formatter
        assert formatter is not None
        self.assertEqual(formatter._fmt, "UPDATED %(message)s")

        other_stream = io.StringIO()
        setup_logging_level(
            [logger],
            fmt="PAIR %(message)s",
            stream=[stream, other_stream],
            autoreload=False,
        )
        self.assertEqual(len(logger.handlers), 2)
        logger.warning("both")
        self.assertIn("both", stream.getvalue())
        self.assertIn("both", other_stream.getvalue())

        setup_logging_level(
            logger, fmt="NO STREAMS %(message)s", stream=None, autoreload=False
        )
        formatter = logger.handlers[0].formatter
        assert formatter is not None
        self.assertEqual(formatter._fmt, "NO STREAMS %(message)s")
        setup_logging_level(
            logger, set_fmt=False, stream=io.StringIO(), autoreload=False
        )
        with self.assertRaises(TypeError):
            setup_logging_level(logger, stream=object(), autoreload=False)  # type: ignore[arg-type]

        self.assertIs(pw_logging._get_loggers(sys)[0], logging.getLogger("sys"))
        self.assertIs(pw_logging._get_loggers([logger])[0], logger)

    def test_ipython_modes_and_log_once(self) -> None:
        class TerminalInteractiveShell:
            pass

        class ZMQInteractiveShell:
            pass

        with patch(
            "builtins.get_ipython", return_value=TerminalInteractiveShell(), create=True
        ):
            self.assertTrue(running_on_terminal())
            self.assertFalse(running_on_notebook())
            self.assertFalse(running_on_interpreter())
        with patch(
            "builtins.get_ipython", return_value=ZMQInteractiveShell(), create=True
        ):
            self.assertTrue(running_on_notebook())

        logger = logging.getLogger("pythonwrench.test.once")
        stream = io.StringIO()
        logger.addHandler(logging.StreamHandler(stream))
        logger.setLevel(logging.INFO)
        log_once.cache_clear()
        log_once("only once", logger)
        log_once("only once", logger)
        self.assertEqual(stream.getvalue().count("only once"), 1)
        log_once.cache_clear()

    def test_mkdir_file_handler(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "app.log"
            handler = MkdirFileHandler(path, delay=False)
            try:
                handler.emit(
                    logging.LogRecord("test", logging.INFO, "", 1, "hello", (), None)
                )
                handler.flush()
                self.assertIn("hello", path.read_text())
            finally:
                handler.close()


if __name__ == "__main__":
    unittest.main()
