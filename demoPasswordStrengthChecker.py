class User:
    
    user_name = set()
    
    def __init__(self,un,mail,number,password):
        self.u_userName = un
        self.u_email = mail
        self.u_mNumber = number
        self.u_password = password
        
    def add_user(self):
        if self.u_userName in User.user_name:
            pass 
        else:
            User.user_name.add(self.u_userName)
            
   
        