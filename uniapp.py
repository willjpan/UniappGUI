from admin_contoller import Admin
from student_controller import StudentController

class Uniapp:

    def read_choice(self):
        print('University System(A/S/X):',end='')
        return input().strip().upper() #upper()的

    def help(self):
        print("Menu options")
        print("A = Admin")
        print("S = Student")
        print("X = Exit")

    def use(self):
        print('\nUniversity System')
        choice = self.read_choice()
        while choice != 'X':
            match choice:
                case 'A':
                    admin = Admin() #因为use()里面有self,所以需要先实例化
                    admin.use()
                case 'S':
                    s = StudentController()
                    s.use()
                case _:
                    self.help()
            choice = self.read_choice()
        print('\nExit University System')

if __name__ == "__main__":
    app = Uniapp()
    app.use()