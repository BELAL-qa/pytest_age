def age_checker(age):
    try:
     if age >= 18 and age <=60:
        return 'Valid'
     else :
        return "Unvalid"
    except TypeError:
       return "Unvalid , please enter a number"
