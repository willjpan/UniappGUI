import re

emailRe = r'^[a-zA-Z]+(?:\.[a-zA-Z]+)*@university\.com$'
passwordRe = r'^[A-Z][a-zA-Z]{4,}\d{3,}[a-zA-Z\d]*$'

class Validator:

    def validateEmail(email): 
        return re.match(emailRe, email) is not None #is not None的作用是，转化为bool
    
    def validatePassword(password):
        return re.match(passwordRe, password) is not None