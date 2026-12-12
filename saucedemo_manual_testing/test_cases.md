# Manual Test Cases – SauceDemo Website
## TC_01: Test Login with Valid Credentials (Positive)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1-enter the valid name (standard_user) 
2-enter the valid password (secret_sauce)
3-press login
**expected result**  the user should be successfully log in and redirct into the products page
**actual result**  same as excpeceted !
**status** PASS

## TC_02: Test Login with Invalid Username (Negative)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1- Enter the Invalid username (Belal).
2- Enter an valid password (secret_sauce).
3- Click Login.
**expected result**  The user should not be able to log in, and an appropriate error message should be displayed.
**actual result**  same as excpeceted !
**status** PASS

## TC_03: Test Login with Invalid password (Negative)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1- Enter the valid username (standard_user).
2- Enter an invalid password (123).
3- Click Login.
**expected result**  The user should not be able to log in, and an appropriate error message should be displayed.
**actual result**  same as excpeceted !
**status** PASS

## TC_04: Test Login with Both Invalid Username and password(Negative)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1- Enter the Invalid username (Belal).
2- Enter an invalid password (123).
3- Click Login.
**expected result**  The user should not be able to log in, and an appropriate error message should be displayed.
**actual result**  same as excpeceted !
**status** PASS

## TC_05: Test Login with special charcaters in password (Negative)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1- Enter the valid username (standard_user).
2- Enter a invalid password ('' ~ !).
3- Click Login.
**expected result**  The user should not be able to log in, and an appropriate error message should be displayed.
**actual result**  same as excpeceted !
**status** PASS

## TC_06: Test Login with special characters in username (Negative)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1- Enter the Invalid username (''~!).
2- Enter a valid password (secret_sauce).
3- Click Login.
**expected result**  The user should not be able to log in, and an appropriate error message should be displayed.
**actual result**  same as excpeceted !
**status** PASS

## TC_07: Test Login with a space instead of writing anything in username (Negative)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1- Enter the Invalid username (   ).
2- Enter a valid password (secret_sauce).
3- Click Login.
**expected result**  The user should not be able to log in, and an appropriate error message should be displayed.
**actual result**  same as excpeceted !
**status** PASS

## TC_08: Test Login with a space instead of writing anything in password (Negative)
**precondition** The SauceDemo website is open in the browser, and the user is on the login page
**steps of the test** 
1- Enter the valid username (standard_user).
2- Enter an Invalid password (   ).
3- Click Login.
**expected result**  The user should not be able to log in, and an appropriate error message should be displayed.
**actual result**  same as excpeceted !
**status** PASS


## Test Summary

Metric                           Result
----------------------------------------------------
Total test cases                8
                     
                     
PASSED                          8
                     
                     
FAILED                          0
                     
                     
NOT TESTED                      0
                     
                     
PASS RATE                       100% 


 OVERALL RESULT                  PASS 
-------------------------------------------------------- 
                   