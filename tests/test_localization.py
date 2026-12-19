from pathlib import Path

import pytest

from src.conversions import to_data, to_text
from src.disk import load_text
from src.utils import order_dict

LOCALIZATION_DIR = Path(__file__).resolve().parents[1] / "localization"
LOCALIZATION_FILES = sorted(LOCALIZATION_DIR.glob("*.lua"))


@pytest.mark.parametrize("fname", LOCALIZATION_FILES, ids=lambda path: path.stem)
def test_localization_file_is_sorted(fname: Path) -> None:
    data = to_data(load_text(str(fname)))
    assert to_text(order_dict(data)) == to_text(data)


@pytest.mark.parametrize("fname", LOCALIZATION_FILES, ids=lambda path: path.stem)
def test_localization_file_round_trips(fname: Path) -> None:
    data = to_data(load_text(str(fname)))
    assert to_data(to_text(data)) == data
