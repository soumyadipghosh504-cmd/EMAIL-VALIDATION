def check_email(email):

    if email.count("@") != 1:
        print("Invalid Email")

    elif " " in email:
        print("Invalid Email")

    elif email.find("@") == 0:
        print("Invalid Email")

    elif "." not in email[email.find("@"):]:
        print("Invalid Email")

    elif not (email.endswith(".com") or email.endswith(".org") or email.endswith(".edu")):
        print("Invalid Email")

    elif len(email) < 6:
        print("Invalid Email")
    for ch in email:
        if ch.isupper():
            print("Invalid Email")
            break 
    else:
        print("Valid Email")


email = input("Enter your email: ")
check_email(email)