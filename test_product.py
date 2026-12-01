from product import eligible

def test_within():
    assert eligible(5) == "Eligible"

def test_last_day():
    assert eligible(7) == "Eligible"

def test_late():
    assert eligible(8) == "Not Eligible"

def test_negative():
    assert eligible(-1) == "Not Eligible"