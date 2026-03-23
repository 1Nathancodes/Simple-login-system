print("Good day, what would you like to do today")
Users = {}
while True:
    print("\n1: Sign up for an account. ")
    print("2: Sign in into account. ")
    print("3: Just checking in. ")
    options = str(input("Choose an option: "))
    if options == "1":
       Username = str(input("What is your preferred username? "))
       Password = str(input("Enter your password: "))
       Confirmation = str(input("Confirm your password: "))
       if Password == Confirmation:
            Users[Username] = Password
            print("\n\n\nUser registered. ")
       else:
            print("\n\n\nPassword and confirmation differ, try again")
    elif options == "2":
        Username = str(input("Enter your username: "))
        Password = str(input("What is your password? "))
        if Username in Users:
            if Users[Username] == Password:
                print("Login successful...")
            else:
                print("Password is wrong! Try again. ")
        else:
            print("This user does not exist in the system, Try again")
    elif options == "3":
        Name = str(input("What is your name? "))
        print("Hello " + Name + " ,Good day")
        print("All seems okay here")
        print("Have a good day...")
        break
    else:
        print("\n\n\nChoose from the options available, Thank you")
                
            
    
        
