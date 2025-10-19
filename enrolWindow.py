import tkinter as tk #Tkinter 图形界面程序
from database import Database
from subject_controller import SubjectController
from subjectWIndow import confirmationView2

class enrolFrame(tk.LabelFrame):
    def __init__(self, parent, database, user):
        super().__init__(parent,text="Enrol subjects",bg="#607b8d",fg="white",
        padx=20,pady=20,font="Helvetica 10 bold") 
        self.parent = parent 
        self.database = database

        self.user = user  # ✅ 登录后传进来的用户信息
        self.place(relx=0.5, rely=0.5, anchor="center")

        # 创建 SubjectController（用已登录用户）
        self.sc = SubjectController(student_id=user["id"], student_pw=user["password"]) #✅ 传入学生ID和密码

        self.enrolBtn = tk.Button(self, text="Enrol", command=self.enrol)  # ✅ 不要写 sc.enrol(), 因为这样会立即执行 enrol 方法
        self.enrolBtn.grid(column=0,row=0,padx=5,pady=5) 

        self.subListBtn = tk.Button(self, text="Show Enrolled List", command=self.show_subjects)
        self.subListBtn.grid(column=1,row=0,padx=5,pady=5)

        self.removeBtn = tk.Button(self, text="Remove", command=self.remove)
        self.removeBtn.grid(column=0,row=1,padx=5,pady=5) 

        self.removeText = tk.StringVar()
        self.removeField = tk.Entry(self,textvariable=self.removeText)
        self.removeField.grid(column=1,row=1,padx=5,pady=5)
        self.removeField.focus()

    def enrol(self):
        db = self.database.read_from_file()
        subjects = db.get(self.user["id"],{}).get("subjects",{})
        count = len(subjects)
        if count >= 4:
            info = "Students are allowed to enrol in 4 subjects only"
            confirmationView(self.parent,info)
            return
        
        enrolASubject = self.sc.enrol()  # 调用 SubjectController 的 enrol 方法
        if enrolASubject is None:
            return  # 如果 enrol 返回 None，表示未成功选课，直接返回
        
        subid = enrolASubject.get("subid") 

        # ✅ 重新读取数据库，这一步非常关键
        db = self.database.read_from_file()
        new_subjects = db.get(self.user["id"], {}).get("subjects", {})
        new_count = len(new_subjects)

        info = f"Enrolled in subject {subid} successfully \n You are now enrolled in {new_count} out of 4 subjects "
        confirmationView(self.parent,info)

    def remove(self):
        subid = self.removeText.get()
        db = self.database.read_from_file()
        id = db.get(self.user["id"],{})
        subjects = id.get("subjects",{})
        if subid in subjects:
            del subjects[subid]  # 从字典中删除该科目
            db[self.user["id"]]["subjects"] = subjects  # 更新数据库中的记录
            self.database.write_to_file(db)  # ✅  写回文件
            info = f"Subject {subid} removed successfully"
            confirmationView(self.parent,info)
            self.clear() #清空输入框
        else:
            info = "Invalid subject id"
            confirmationView(self.parent,info) #弹出确认窗口
            self.clear() #清空输入框

    def clear(self):
        # syntax: delete(start,end)
        self.removeField.delete(0,tk.END) #delete(0,END) → 清空输入框, 0是起始位置，END是结束位置，表示删除从起始位置到结束位置的所有内容

    def show_subjects(self):
        db = self.database.read_from_file()
        sublist = db[self.user["id"]].get("subjects",{})
        if not sublist:
            info = "No subjects enrolled yet."
            confirmationView2(self.parent, info)
            return
        
        info_lines = []
        for subid, details in sublist.items():
            mark = details.get("mark")
            grade = details.get("grade")
            info_lines.append(f"Subject ID: {subid}, Mark: {mark}, Grade: {grade}")
        confirmationView2(self.parent, "\n".join(info_lines))  #✅ 不能放在循环里，不然会弹出多个窗口，也就是每次显示一门科目or+1科目


class confirmationView(tk.Toplevel): #Toplevel()是创建一个新的顶级窗口的类构造函数
    def __init__(self,parent,msg):
        super().__init__(master = parent)
        self.title("Confirmation Window")
        x = parent.winfo_x() 
        y = parent.winfo_y()
        self.geometry("300x200+%d+%d" %(x+300,y)) 
        self.configure(bg="#607b8d")
        self.resizable(False,False)
        label = tk.Label(self,text=msg,fg="#ffc107",
                         font="Helvetica 12 bold",anchor="center")
        label.place(relx=0.5,rely=0.5,anchor="center")
        closeBtn = tk.Button(self,text="Ok",command=lambda:self.destroy()) 
        closeBtn.pack(padx=5,pady=5,side="bottom") 