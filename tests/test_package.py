from importlib.metadata import version

import growth_ops


def test_installed_package_is_importable() -> None:
    assert growth_ops.__name__ == "growth_ops"
    assert version("growth-ops") == "0.1.0"
