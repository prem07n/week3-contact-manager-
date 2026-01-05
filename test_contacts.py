from contacts_manager import validate_phone

def test_phone_valid():
    assert validate_phone("9876543210") == "9876543210"

def test_phone_invalid():
    assert validate_phone("1234") is None
