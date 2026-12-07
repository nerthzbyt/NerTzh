"""Offline configuration regression tests; no exchange or database calls."""
import importlib.util
import os
from pathlib import Path
import unittest
from unittest.mock import patch

SETTINGS = Path(__file__).resolve().parents[1] / "src" / "settings.py"

def load_settings():
    spec = importlib.util.spec_from_file_location("nertz_config_under_test", SETTINGS)
    module = importlib.util.module_from_spec(spec)
    with patch("dotenv.load_dotenv") as dotenv:
        spec.loader.exec_module(module)
        dotenv.assert_called_once()
        assert dotenv.call_args.kwargs["override"] is False
        assert Path(dotenv.call_args.kwargs["dotenv_path"]).resolve() == SETTINGS.parents[1] / ".env"
    return module

class ConfigSafetyTests(unittest.TestCase):
    def test_missing_flag_disables_execution(self):
        with patch.dict(os.environ, {}, clear=True):
            config = load_settings().ConfigSettings()
            self.assertFalse(config.LIVE_TRADING_ENABLED)
            self.assertTrue(config.IS_DEMO)

    def test_explicit_opt_in_is_required(self):
        for flag, expected in (("true", True), ("false", False), ("invalid", False)):
            with self.subTest(flag=flag), patch.dict(os.environ, {"ENV": "demo", "LIVE_TRADING_ENABLED": flag}, clear=True):
                self.assertIs(load_settings().ConfigSettings().LIVE_TRADING_ENABLED, expected)

if __name__ == "__main__":
    unittest.main()
