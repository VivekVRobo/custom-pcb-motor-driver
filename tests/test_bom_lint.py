import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
from bom_lint import lint


def test_bom_is_structurally_valid():
    assert lint(Path(__file__).parents[1] / "hardware/BOM.csv") == []



def test_bom_rejects_short_and_overlong_rows(tmp_path):
    path = tmp_path / "BOM.csv"
    path.write_text(
        "Reference,Category,Description,Qty,Selection_Status,MPN,Manufacturer,Critical,Notes\n"
        "R1,Resistor,10k,1,Selected\n"
        "R2,Resistor,10k,1,Selected,MPN,Maker,no,,extra\n"
        "R3,Resistor,10k,1,Selected,MPN,Maker,no,\n",
        encoding="utf-8",
    )
    assert lint(path) == ["line 2: wrong number of columns", "line 3: wrong number of columns"]


def test_bom_rejects_duplicate_columns(tmp_path):
    path = tmp_path / "BOM.csv"
    path.write_text(
        "Reference,Category,Description,Qty,Selection_Status,MPN,Manufacturer,Critical,Notes,Reference\n"
        "R1,Resistor,10k,1,Selected,MPN,Maker,no,,R2\n",
        encoding="utf-8",
    )
    assert lint(path) == ["duplicate BOM column names"]
