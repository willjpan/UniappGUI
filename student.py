from generator import generate_studentid
from validator import Validator

class Student:

    def __init__(self):
        self.id = None
        self.email = None
        self.password = None
        self.name = None
        self.subjects = None

    def gen_id(self):
        self.id = generate_studentid() #没有selfj就是一次性
        print (f'StudentID is generated: {self.id}')
        return self.id
    
    def cre_email(self):
        email = input ('Email:')
        if Validator.validateEmail(email):
            self.email = email
            return email
        else:
            print('Incorrect email format')
    
    def cre_password(self):
        password = input ('Password:')
        if Validator.validatePassword(password):
            self.password = password
            return password
        else:
            print('Incorrect password format')
    
    def cre_name(self):
        first_name = input ('First name:')
        last_name = input ('Last name:')
        self.name = f"{first_name} {last_name}".strip()
        return self.name


#if __name__ == "__main__":
    #stu = Student()
    #stu.use()