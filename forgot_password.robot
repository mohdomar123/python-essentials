*** Settings ***

*** Variables ***



*** Keywords ***

*** Test Cases ***
User Forgot Password
    
    the user first tries to login through username/email and password
    
    He gets a pop saying password is invalid
    
    he clicks forgot password link
    
    then a page comes stating username/email to enter
    
    if he enters a wrong email :pop up comes stating you have entered invalid email id
    
   if user enters right email id
   
   he is redirected to a page to reset a new password
   
   so he gets to 2 boxes
   
   if enter your new password (p1!=p2)
   
       confirm the password
   
       Please make sure the new password and confirm password are matching

       the password entered should not match with previous 5 passwords

       password should not match your email
   
   The password you have entered does match the criteria
   
   
   
   if you enter wrong:
   

