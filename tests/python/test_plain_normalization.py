import pytest

from sea_g2p import G2P, Normalizer, SEAPipeline


CASES = [
    ("AT&T là công ty Mỹ.", "a t and t là công ty mỹ."),
    ("a.nguyen@example.com", "a dot nguyen at example dot com"),
    ("File PDF này 5MB, tải bằng USB 3.0.", "file phê đê ép này năm megabyte, tải bằng u s b ba chấm không."),
    ("<en>hello</en><en>world</en>", "hello world"),
    ("xin<en>Hello 123</en>chào", "xin Hello 123 chào"),
    ("<en>market</en> và <en>shopping</en>!", "market và shopping!"),
    ("điều kiện <math>b² - 4ac</math>", "điều kiện bê bình phương trừ bốn a xê"),
]


@pytest.mark.parametrize("text,expected", CASES)
def test_display_text_removes_routing_only(text, expected):
    assert Normalizer().normalize(text, strip_english_tags=True) == expected


@pytest.mark.parametrize("punc_norm", [False, True])
def test_list_dispatch_and_parallel_batch_match_scalar(punc_norm):
    n = Normalizer()
    texts = [case[0] for case in CASES] + ["", "xin chào", "(<en>Hello</en>), chào"]
    scalars = [n.normalize(t, punc_norm, strip_english_tags=True) for t in texts]
    assert n.normalize(texts, punc_norm, strip_english_tags=True) == scalars
    assert n.normalize_batch(texts, punc_norm, strip_english_tags=True) == scalars
    assert n.normalize([], punc_norm, strip_english_tags=True) == []
    assert n.normalize_batch([], punc_norm, strip_english_tags=True) == []


def test_keep_casing_unicode_punctuation_and_boundary():
    n = Normalizer()
    assert n.normalize("<en>hello</en>, <en>world</en>!", strip_english_tags=True) == "hello, world!"
    assert n.normalize("<en>Cafe\u0301</en>mới", strip_english_tags=True) == "Café mới"
    assert n.normalize("<en>hello</en>!", punc_norm=True, strip_english_tags=True) == "hello."


def test_default_markers_and_pronunciation_are_unchanged():
    raw = "AT&T là công ty Mỹ."
    n = Normalizer()
    tagged = "<en>a t</en> and <en>t</en> là công ty mỹ."
    assert n.normalize(raw) == n.normalize(raw, strip_english_tags=False) == tagged
    assert n.normalize_batch([raw]) == n.normalize_batch([raw], strip_english_tags=False) == [tagged]
    assert G2P("vi").convert(tagged) == SEAPipeline("vi").run(raw)
    # These markers are required to route individual letter names to English.
    assert G2P("vi").convert(n.normalize(raw, strip_english_tags=True)) != SEAPipeline("vi").run(raw)


@pytest.mark.parametrize("lang,text", [
    ("th", "<en>hello world</en> สวัสดี"),
    ("id", "<en>hello world</en> saya"),
])
def test_other_languages_keep_existing_results(lang, text):
    n = Normalizer(lang=lang)
    default = n.normalize(text)
    assert n.normalize(text, strip_english_tags=True) == default
    assert n.normalize([text], strip_english_tags=True) == [default]
    assert n.normalize_batch([text], strip_english_tags=True) == [default]


def test_existing_subclass_batch_signature_still_works():
    class ExistingNormalizer(Normalizer):
        def normalize_batch(self, texts, punc_norm=False):
            return ["<en>hello</en>"] * len(texts)

    n = ExistingNormalizer()
    assert n.normalize(["hello"]) == ["<en>hello</en>"]
    assert n.normalize(["hello"], strip_english_tags=True) == ["hello"]
