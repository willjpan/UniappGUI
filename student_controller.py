from database import Database
from student import Student
from subject_controller import SubjectController

class StudentController:

    def __init__(self):
        self.students = []
        db = Database()
        db.initialize()
    
    def register(self):
        print("\n--- Student Registration ---")
        s = Student()
        id = s.gen_id()
        name = s.cre_name()
        email = s.cre_email()
        password = s.cre_password()
        print("\n Registration completed!")
        print(f"ID: {id}\nName: {name}\nEmail: {email}")

        db = Database()
        students = db.read_from_file()

        for record in students.values():
            if record.get('email') == self.email:
                print(f"Student '{email}' already exists")
                return
            
        if all([id, name, email, password]):
            students[id] = {   # 正常录入
                "id": id,
                "name": name,
                "email": email,
                "password": password,
                "subjects": {}
            }
            db.write_to_file(students)
            print("Student record saved successfully.")
            return students[id]
        else:
            print("Missing required registration information. Record not saved.")
         
    def login(self):
        email = input("Email: ").strip()
        pwd = input("Password: ").strip()

        record = Database.match(email, pwd)  # ← 关键连接点
        if record is not None:
            print("Login success.")
            id = record['id'] 
            password = record['password']
            subjects = SubjectController(student_id=id, student_pw=password) # ← 关键连接点# 为该学生创建专属的 Subject 管理器（保存多门课）
            subjects.use()
        else:
            print("Invalid email or password.")
    
    def read_choice(self):
        print('Student menu(l/r/x):',end='')
        return input().strip().lower()    

    def help(self):
        print("Menu options")
        print("l = login")
        print("r = register")
        print("x = exit")

    def use(self):
        print('\nStudent System')
        choice = self.read_choice()
        while choice != 'x':
            match choice:
                case 'l':
                    self.login()
                case 'r':
                    self.register()                   
                case _:
                    self.help()
            choice = self.read_choice()
        print('\nBack to University System')