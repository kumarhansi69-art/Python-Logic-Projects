# IF-else condition in python simple program using he condition .


# Login program and indentation .=>

email = input(" Enter the email : ")
password = input('Enter the password : ')

# apply the condition
if email == 'Shivamkumar@gmail.com' and password == '8534':
  print(" Welcome  to you . ")
  # apply the second condition of elif when condition are more than one

elif email =='Shivamkumar@gmail.com'  and password != '8534':
  print(" Password are incorrect  ")
# now lets take the new password from the user.

  new_password = input(" Enter the new password    : ")
  if new_password == '8534':
    print(" Welcome, finally! ")

  else:

    print(" Beta tumsa na ho payga! ")

# apply the one more condition
# if the email are also  incorrect and password are correct .
elif password =='8534' and email != 'Shivamkumar@gmail.com':
  print(" email are incorrect ! ")
  new_email = input(" Enter the new_email : ")
  # apply the condition
  if new_email == 'Shivamkumar@gmail.com':
    print(" Correct email ")

  else:
    print(" Incorrect email ")
    print("Please, think carefully and after that write the correct email .")

else:
  print(" Not correct , try again ")
