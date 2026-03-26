from DemoPasswordCheckerException import DuplicateUserError,WeakPasswordError
class User:
    
    user_name = set()
    
    def __init__(self,un,mail,number,password):
        self.u_userName = un
        self.u_email = mail
        self.u_mNumber = number
        self.u_password = password
        self.add_user()
        self.validate()
        print("Account created successfully...")
        print("Welcome..")
        
    def add_user(self):
        if self.u_userName in User.user_name:
            raise DuplicateUserError("UserName already exist") 
        else:
            User.user_name.add(self.u_userName)
            
   
    def validate(self):
        uc=lc=num=sc=0
        for i in self.u_password:
            if i.isupper():
                uc += 1
            elif i.islower():
                lc += 1
            elif i.isdigit():
                num += 1
            else:
                sc += 1
                
        
        if len(self.u_password)<7 or uc == 0 or lc == 0 or num == 0 or sc == 0:
            raise WeakPasswordError("Password is not strong enough")