from string_utils import StringUtils


# --- Тесты для capitalize ---

def test_capitalize_positive():
    utils = StringUtils()
    assert utils.capitalize("skypro") == "Skypro"


def test_capitalize_negative_empty():
    utils = StringUtils()
    assert utils.capitalize("") == ""


# --- Тесты для trim ---

def test_trim_positive():
    utils = StringUtils()
    assert utils.trim("   skypro") == "skypro"


def test_trim_negative_no_spaces():
    utils = StringUtils()
    assert utils.trim("skypro") == "skypro"


# --- Тесты для contains ---

def test_contains_positive():
    utils = StringUtils()
    assert utils.contains("SkyPro", "S") is True


def test_contains_negative():
    utils = StringUtils()
    assert utils.contains("SkyPro", "U") is False


# --- Тесты для delete_symbol ---

def test_delete_symbol_positive():
    utils = StringUtils()
    assert utils.delete_symbol("SkyPro", "k") == "SyPro"


def test_delete_symbol_negative_no_symbol():
    utils = StringUtils()
    assert utils.delete_symbol("SkyPro", "Z") == "SkyPro"


# --- Тесты для поиска дефектов ---

def test_capitalize_none():
    utils = StringUtils()
    assert utils.capitalize(None) == ""


def test_trim_none():
    utils = StringUtils()
    assert utils.trim(None) == ""


def test_contains_empty_symbol():
    utils = StringUtils()
    assert utils.contains("SkyPro", "") is False
