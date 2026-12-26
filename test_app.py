from app import greet


def test_greet_name():
    assert greet("Asha") == "Hello, Asha!"


def test_greet_blank():
    assert greet("   ") == "Hello, World!"
