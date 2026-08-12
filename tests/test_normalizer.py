from src.normalizer import normalize


def test_removes_fillers():
    assert normalize("umm create a folder") == "create a folder"


def test_corrects_common_stt_error():
    assert "chrome" in normalize("open chorme")


def test_dot_conversion():
    assert "main.py" in normalize("main dot py")
