import pytest

from sea_g2p import Normalizer


@pytest.fixture(scope="module")
def normalizer():
    return Normalizer(lang="id")


# The currency follows the magnitude: "Rp5 juta" used to read as
# "lima rupiah juta".
@pytest.mark.parametrize(
    "text,expected",
    [
        ("Rp5 juta", "lima juta rupiah"),
        ("Rp 2,5 miliar", "dua koma lima miliar rupiah"),
        ("Rp500 ribu", "lima ratus ribu rupiah"),
        ("Rp 1,2 triliun", "satu koma dua triliun rupiah"),
        ("Rp5jt", "lima juta rupiah"),
        ("Rp500rb", "lima ratus ribu rupiah"),
        ("Rp5 jutaan", "lima jutaan rupiah"),
        ("Rp5.000", "lima ribu rupiah"),
        ("Rp5 untuk semua", "lima rupiah untuk semua"),
    ],
)
def test_magnitude_comes_before_rupiah(normalizer, text, expected):
    assert normalizer.normalize(text) == expected
