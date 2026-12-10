from age_checker import age_checker 
def test_below_age ():
    assert age_checker(17)=="Unvalid"

def test_mini_valid ():
    assert age_checker(18)=='Valid'

def test_older_valid ():
    assert age_checker(60)=='Valid'

def test_over_valid():
    assert age_checker(61)=="Unvalid"           
        