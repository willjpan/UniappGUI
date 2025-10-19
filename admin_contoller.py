from database import Database
from subject import Subject

class Admin:

    def clear(self):
        db = Database()
        confirm = input('Are you sure you want to clear the database (Y)ES/(N)O:')
        if confirm.upper() == 'Y':
            db.write_to_file({}) #把空白dic写进data
            print('All student data cleared.')
        elif confirm.upper() == 'N':
            print('Clear data cancelled.')
        else:
            print('Invalid input.')
            return
            
    def group_by_grade(self):
        db = Database()
        students = db.read_from_file() or {}
        if not students:
            print("No student data found.")
            return
        
        grade_groups = {}

        for stuid, value in students.items():
            name = value['name'] #确保所有学生都有name的情况下，可以不用get

            subjects = value.get('subjects',{}) #如果不能保证所有学生都有subjects，就用get，可以在没有的情况下返回一个空字典
            for subject in subjects.values():
                grade = subject.get('grade') #没有grade就返回None
                mark = subject.get('mark')
                show_info = f'Name:{name},ID:{stuid} --> grade:{grade},mark:{mark}'
                grade_groups.setdefault(grade,[]).append(show_info) #setdefault:如果grade不存在，就创建一个空list

        for grade, value in grade_groups.items():
            print(f"{grade} --> [{'; '.join(value)}]")
        return grade_groups 

    def group_by_catagories(self):
        db = Database()
        students = db.read_from_file() or {}
        if not students:
            print("No student data found.")
            return
        
        categories = {
            'FAIL':[],
            'PASS':[]
        }

        for stuid, value in students.items():
            name = value['name']

            subjects = value.get('subjects',{}) or {}

            marks = []
            for subject in subjects.values():
                mark = subject.get('mark')
                marks.append(mark)

            if not marks:
                print(f'No marks found for student {stuid}.')
                continue  # 跳过本次学生，不继续算平均分
            
            avg_mark = sum(marks)/len(marks)
            avg_grade = Subject.gen_grade(avg_mark)
            output = f'Name:{name}, ID:{stuid}, average mark: {avg_mark}, average grade: {avg_grade}'
            categories.setdefault('PASS' if avg_grade != 'Z' else 'FAIL',[]).append(output)

        for cat, value in categories.items():
            print(f"{cat} --> [{'; '.join(value)}]")
        return categories

    def remove_a_stu(self):
        stuid = input('Enter Student ID to remove:')
        db = Database()
        students = db.read_from_file()

        if stuid in students:
            confirm = input(f'Are you sure to remove student {stuid} (Y)ES/(N)O:')
            if confirm.upper() == 'Y':
                del students[stuid]
                db.write_to_file(students)
                print(f'Student {stuid} removed.')
            elif confirm.upper() == 'N':
                print('Remove student cancelled.')
            else:
                print('Invalid input.')
                return
        else:
            print(f'Student ID {stuid} not found.')

    def show_all(self):
        db = Database()
        students = db.read_from_file()
        if not students:
            print('No student data found.')
            return
        
        for stuid, value in students.items():
            print(f"{stuid} -> Name: {value['name']}, Email: {value['email']},")

    def read_choice(self):
        print('Admin Menu(c/g/p/r/s/x):',end='')
        return input().strip().lower()    

    def help(self):
        print("Menu Options")
        print("c = Clear All Data")
        print("g = Group By Grade")
        print("p = Group By Catagories")
        print("r = Remove A Student")
        print("s = Show All Students")
        print("x = Exit")

    def use(self):
        print('\nAdmin System')
        choice = self.read_choice()
        while choice != 'x':
            match choice:
                case 'c':
                    self.clear()
                case 'g':
                    self.group_by_grade()
                case 'p':
                    self.group_by_catagories()
                case 'r':
                    self.remove_a_stu()
                case 's':
                    self.show_all()
                case _:
                    self.help()
            choice = self.read_choice()
        print('\nBack to University System')