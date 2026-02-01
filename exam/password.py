def hide_password(password):
    """
    Return a string of asterisks "*" based on the length of the password.
    """
    return '*' * len(password)

def valid_password(password):
    """
    Is the password longer than 3 characters? Function uses len to check lenght of return.
    """
    return len(password) > 3

def same_password(password, confirm_password):
    """
    Check to see if the password and confirmation password match, return True if match.
    """
    return password == confirm_password

def main():
    '''
    Input user details such as username and password.
    '''
    user_name = input("Please, Enter your name: ")
    password = input("Please, Enter your password: ")
    confirm_password = input("Please, Confirm password: ")


    '''Error handling for password requirements.'''
    if not valid_password(password):
        print("Password must be more than 3 characters.")
        return

    if not same_password(password, confirm_password):
        print("Passwords do not match.")
        return

    '''
    Print successful password storeage as hidden passwords.
    '''
    hidden_password = hide_password(password)
    print(f"Welcome {user_name}, your password was changed and is securely stored as {hidden_password} ({len(password)}) characters.")

main()