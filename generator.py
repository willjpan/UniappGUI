import random
from database import Database

def generate_studentid():
    db = Database()
    students = db.read_from_file()  # 读取现有学生数据

    while True:
        num = random.randint(1, 999999)
        sid = str(num).zfill(6)  # 补足6位，如 '000123'

        if sid not in students:  # 没重复就返回
            return sid

def generate_subjectid():
    num = random.randint(1,999)
    return str(num).zfill(3)

def generate_mark():
    return random.randint(25,100)