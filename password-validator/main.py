Again = True
while Again == True:
    password = input("Enter your password: ")
    if len(password) > 8:
        print("Your password can't be more than 8 characters!")
        Again = True
    elif not password.find(" ") == -1:
        print("Your password can't contain spaces!")
        Again = True
    else:
        print(f"{password} is your password now!")
        Again = False