from age_checker import age_checker 
def test_below_age ():
    assert age_checker(17)=="Unvalid"
def test_mini_valid ():
    assert age_checker(18)=='Valid'
def test_older_valid ():
    assert age_checker(60)=='Valid'
def test_over_valid():
    assert age_checker(61)=="Unvalid"  
def test_unreal_ag_like_zero():
    assert age_checker(0)=="Unvalid"
def test_unreal_ag_like_negative_five():
    assert age_checker(-5)=="Unvalid"
def test_middle_valid_age_like_thirty():
    assert age_checker(30)=='Valid'
def test_letters_like_abc_instead_of_numbers():
    assert age_checker('abc')=="Unvalid , please enter a number"    
        