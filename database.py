import os, pickle

script_path = os.path.dirname(os.path.abspath(__file__))
STUDENTS_FILE = os.path.join(script_path, "students.data")

class Database:

    @staticmethod
    def initialize():
        try:  # 尝试运行某段代码，如果出错，就去执行备用的处理
            students = {}  # 空字典
            if not os.path.exists(STUDENTS_FILE):
                with open(STUDENTS_FILE, "wb") as f:
                    pickle.dump(students, f)
        except Exception as ex:
            print(f"Error occured {ex}")

    @staticmethod
    def read_from_file():
        students = {}
        try:
            with open(STUDENTS_FILE, "rb") as file_in:  # file in: 数据进入程序（input）
                students = pickle.load(file_in)
        except FileNotFoundError as ex:
            print(f"File not found {ex}")
        except EOFError as ex:
            print(f"End of file: {ex}")
        except IOError as ex:
            print(f"File reading error {ex}")
        return students  # ✅ 始终返回列表

    @staticmethod
    def write_to_file(students):
        try:
            with open(STUDENTS_FILE, "wb") as file_out:  # write binary # 数据从程序写出到文件（output）
                pickle.dump(students, file_out)  # 它“覆盖的是文件”，但文件内容已经被我们读进内存，所以不会丢数据。
        except Exception as ex:
            print(f"File writing error {ex}")

        # ✅ 新增：用于登录验证的函数
    @staticmethod
    def match(email, password):
        students = Database.read_from_file()
        for stuid, info in students.items():
            if info.get("email") == email and info.get("password") == password:
                return info  # 找到用户就返回该字典
        return None  # 没找到