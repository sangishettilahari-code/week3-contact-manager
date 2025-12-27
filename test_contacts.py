
"""
Test file for Contact Management System
Tests validation helper functions
"""

from contacts_manager import valid_phone, valid_email, clean_name

def test_valid_phone():
    # Valid phone numbers
    assert valid_phone("9874561236") == True
    assert valid_phone("9998887776") == True

    # Invalid phone numbers
    assert valid_phone("12345") == False
    assert valid_phone("98745abcde") == False
    assert valid_phone("12345678901") == False

def test_valid_email():
    # Valid emails
    assert valid_email("lahari@gmail.com") == True
    assert valid_email("test.user@yahoo.com") == True

    # Invalid emails
    assert valid_email("laharigmail.com") == False
    assert valid_email("lahari@com") == False
    assert valid_email("lahari") == False

def test_clean_name():
    assert clean_name("varshitha") == "Varshitha"
    assert clean_name("  lahari  ") == "Lahari"
    assert clean_name("LAHARI S") == "Lahari S"

if __name__ == "__main__":
    test_valid_phone()
    test_valid_email()
    test_clean_name()
    print(" All tests passed successfully!")
    

    