import os

filename = 'crypto.txt'

def file_exist():
    try:
        if os.path.isfile(filename):
            '''
            If crypto.txt file exists, open file in read mode and verify passowrd.
            '''
            with open(filename, 'r') as file:          
                stored_password = file.read()
            
            user_password = input("File exists! Enter password to verify: ")
            if user_password == stored_password:
                print("Password correct, welcome.")
            else:
                print("Password incorrect. try again.")


        else:
            '''
            If file crypto.txt does not exist, create the file and password
            '''
            new_password = input("File does not exist. Enter a new password: ")
            with open(filename, 'w') as file:
                file.write(new_password)
            print("Password stored.")
    except Exception as error:
        print("Error:", error)


file_exist()
