from database import Database
from validator import Validator
from subject import Subject

class SubjectController:

    def __init__(self, student_id=None, student_pw=None):
        self.student_id = student_id  # 左边接收右边传进来的数据
        self.student_pw = student_pw

    # ✅ 修改：封装数据库读取
    def _read_db(self):
        return Database().read_from_file()

    # ✅ 修改：取出学生记录
    def _get_record(self, db):
        return db.get(self.student_id, {})

    # ✅ 修改：取出学生的subjects
    def _get_subjects(self, db):
        return self._get_record(db).get("subjects", {})

    def confirm_password(self):
        new_pw = input('New Password:')
        con_pw = input('Confirm Password:')

        if new_pw == con_pw:
            if Validator.validatePassword(con_pw):
                return con_pw
            else:
                print('Incorrect password format')
        else:
            print('Password does not match - try again')

    def change_password(self):
        password = self.confirm_password()
        if not password:
            print('Password not changed.')
            return              # ← 必须加，阻止继续写库
        
        d = Database()
        db = d.read_from_file()
        #取出传入进来的学生记录
        record = db[self.student_id]
        # 写入/覆盖该科目
        record['password'] = password
        d.write_to_file(db)
        print('Password changed')

    def enrol(self):
        # ✅ 修改：全程用数据库操作
        db = self._read_db()
        record = self._get_record(db)
        subjects = record.get("subjects", {})

        count = len(subjects)
        if count >= 4:
            print('Students are allowed to enrol in 4 subjects only')
            return None
        
        s = Subject()
        while True:
            subid = s.gen_id()
            if subid not in subjects:
                break

        mark = s.gen_mark()
        grade = s.gen_grade(mark)

        # 写入数据库
        record.setdefault("subjects", {})  # 防御式初始化
        record["subjects"][subid] = {"mark": mark, "grade": grade}
        db[self.student_id] = record
        Database().write_to_file(db)       # ✅ 修改：立即保存

        print(f"Enrolling in Subject-{subid}")
        print(f"You are now enrolled in {len(record['subjects'])} out of 4 subjects")
        print(f"ID: {subid}\nMark: {mark}\nGrade: {grade}")
        return {"subid": subid, "mark": mark, "grade": grade}

    def read_id(self):
        print('Enter Subject ID:', end='')
        return input().strip()
    
    def find_id(self):
        id = self.read_id().strip()
        db = self._read_db()
        subjects = self._get_subjects(db)

        if id in subjects:
            print(f'Found the subject id {id}')
            return id

        print('Invalid subject id')
        return None

    def remove_id(self):
        remove_id = self.find_id()
        if remove_id is None:
            return

        # ✅ 修改：只删除文件中的记录
        db = self._read_db()
        record = self._get_record(db)
        if 'subjects' in record and remove_id in record['subjects']:
            del record['subjects'][remove_id]
            Database().write_to_file(db)
            print(f'Already delete {remove_id}')

    def show_all(self):
        # ✅ 修改：展示基于数据库最新数据
        db = self._read_db()
        subjects = self._get_subjects(db)

        count = len(subjects)
        print(f"Showing {count} subjects")
        for subid, value in subjects.items():
            print(f"{subid} -> Mark: {value['mark']}, Grade: {value['grade']}")

    def read_choice(self):
        print('Student Course Menu(c/e/r/s/x):', end='')
        return input().strip().lower()    

    def help(self):
        print("Menu Options")
        print("c = Change Password")
        print("e = Enrol A Subject")
        print("r = Remove A Subject")
        print("s = Show All subject")
        print("x = Exit")

    def use(self):
        print('\nStudent Course System')
        choice = self.read_choice()
        while choice != 'x':
            match choice:
                case 'c':
                    self.change_password()
                case 'e':
                    self.enrol()
                case 'r':
                    self.remove_id()
                case 's':
                    self.show_all()
                case _:
                    self.help()
            choice = self.read_choice()
        print('\nBack to Student System')
