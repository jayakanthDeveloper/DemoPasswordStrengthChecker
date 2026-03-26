from demoPasswordStrengthCheckerUser import User
from DemoPasswordCheckerException import DuplicateUserError,WeakPasswordError

def user():
    userName = input("Enter UserName: ")
    email = input("Enter Email: ")
    mobileNumber = input("Enter mobile number: ") 
    password = input("Enter your password: ")
    
    u1 = User(userName,email,mobileNumber,password)
def main():
    try:
        user()
        user()

    except DuplicateUserError as e:
        print(e)
    except WeakPasswordError as e:
        print(e)
    except:
        print("somthing wrong")
    else:
        print("Sccount created succesfully....")
    
main()