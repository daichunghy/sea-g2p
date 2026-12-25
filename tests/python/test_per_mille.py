import pytest

from sea_g2p import Normalizer

# "‰" and "‱" used to be deleted, so "35‰" was read as a plain 35.
CASES = [
    ("vi", "5‰", "năm phần nghìn"),
    ("vi", "độ mặn 35 ‰.", "độ mặn ba mươi lăm phần nghìn."),
    ("vi", "0,5‰", "không phẩy năm phần nghìn"),
    ("vi", "-5‰", "âm năm phần nghìn"),
    ("vi", "5‱", "năm phần vạn"),
    ("th", "5‰", "ห้า ต่อพัน"),
    ("th", "5‱", "ห้า ต่อหมื่น"),
    ("id", "5‰", "lima per mil"),
    ("id", "5‱", "lima per sepuluh ribu"),
]


@pytest.mark.parametrize("lang,text,expected", CASES)
def test_per_mille_is_read(lang, text, expected):
    normalizer = Normalizer(lang=lang)
    assert normalizer.normalize(text) == expected
    assert normalizer.audit(text) == []
