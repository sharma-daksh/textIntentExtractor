from src.parser import OSCommandParser


parser = OSCommandParser()


def test_create_folder_with_file():
    result = parser.parse(
        "create a ughhh folder named final in which there wilol be "
        "a file named main all inside downloads"
    )

    assert result.intent == "create_folder"
    assert result.target == "final"
    assert result.location == "Downloads"
    assert "main" in result.items
    assert result.ambiguous is False


def test_open_chrome_with_typo():
    result = parser.parse("umm open chorme")
    assert result.intent == "open_application"
    assert result.target == "chrome"


def test_move_dot_py():
    result = parser.parse("move the uhhh main dot py file into downloads")
    assert result.intent == "move"
    assert "main.py" in result.target
    assert result.destination == "Downloads"


def test_delete_requires_confirmation():
    result = parser.parse("delete the test file from downloads")
    assert result.intent == "delete"
    assert result.requires_confirmation is True


def test_negated_delete_is_not_executed():
    result = parser.parse("don't delete the final folder")
    assert result.intent == "unknown"
    assert result.ambiguous is True
    assert result.requires_confirmation is False


def test_unknown():
    result = parser.parse("hello how are you")
    assert result.intent == "unknown"
