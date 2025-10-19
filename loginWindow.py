import tkinter as tk #Tkinter 图形界面程序
from database import Database
from enrolWindow import enrolFrame

def main():
    root = tk.Tk()  # Tk() 是创建这个主窗口的类构造函数
    root.geometry("300x200")  # 设置窗口大小
    root.title("Student System")  # 设置窗口标题
    root.configure(bg="#607b8d")  # 设置窗口背景颜色
    root.resizable(False, False)  # 禁止调整窗口大小

    database = Database()  # 创建数据库对象
    box = loginFrame(root, database)  

    root.mainloop()  #意思是 进入消息循环，等待处理事件，✅这个root会贯穿整个程序生命周期


class loginFrame(tk.LabelFrame):
    def __init__(self,parent,database): #构造函数，传入父容器引用，database引用
        super().__init__(parent,text="Sign In",bg="#607b8d",fg="white", #supper(),调用父类的构造函数，也就是tk.LabelFrame的构造函数
                         padx=20,pady=20,font="Helvetica 10 bold") #padding=20 → 是 LabelFrame（容器）和里面所有内容（Label、Entry）之间的距离。 font=字体+大小+粗体
        self.parent = parent #这里用self的原因是后面要用到
        self.database = database
        self.columnconfigure(0,weight=1) #0, weight=1 → 分两列，第一列，占总宽度的1/4
        self.columnconfigure(1,weight=3)
        self.place(relx=0.5,rely=0.5,anchor="center") #relx相对父容器左边的水平位置,rely相对父容器上边的垂直位置,anchor锚点

        self.email = tk.Label(self,text="Email",justify="left",fg="#ffc107",
                        font="Helvetica 12 bold",bg="#607b8d") #tk.Label(容器,文本,对齐方式,前景色,字体,背景色)
        self.email.grid(column=0,row=0,padx=5,pady=5,sticky="W") #grid(列,行,paddingx,paddingy,sticky对齐方式)

        self.password = tk.Label(self,text="Password",fg="#ffc107",
                            font="Helvetica 12 bold",bg="#607b8d")
        self.password.grid(column=0,row=1,padx=5,pady=5,sticky="W") #padding=5 →是 控件与控件之间的距离

        self.emailText = tk.StringVar() #StringVar()是Tkinter的一个变量类，用于存储字符串类型的数据
        self.emailField = tk.Entry(self,textvariable=self.emailText)
        self.emailField.grid(column=1,row=0,padx=5,pady=5)
        self.emailField.focus() #focus() → 自动聚焦到 Email 输入框，测试的时候可以发现有蓝色框，不需要在password再写一次

        self.passwordText = tk.StringVar()
        self.passwordField = tk.Entry(self,textvariable=self.passwordText,show="*")
        self.passwordField.grid(column=1,row=1,padx=5,pady=5)

        self.cancelBtn = tk.Button(self,text="Cancel",command=parent.quit)
        self.cancelBtn.grid(column=1,row=3,sticky="W",padx=5,pady=5)
        self.loginBtn = tk.Button(self,text="Login",command=self.login)
        self.loginBtn.grid(column=1,row=3,sticky="E",padx=5,pady=5)

    def login(self):
        user = self.database.match(self.emailText.get(),self.passwordText.get()) #user ← match()返回的记录，match() 是登录验证函数，通常检查 user 和 password。
        if user != None:
                def go_next(): 
                    self.destroy()
                    enrolFrame(self.parent,self.database,user) #进入选课窗口
                info = f"Welcome {user['name']}"
                confirmationView(self.parent,info,on_close=go_next) #弹出确认窗口，✅这里的on_close参数传入go_next函数
                self.clear() #清空输入框
        else:
            info = "Invalid email or password."
            confirmationView(self.parent,info) #弹出确认窗口
            self.clear() #清空输入框

    def clear(self):
        # syntax: delete(start,end)
        self.emailField.delete(0,tk.END) #delete(0,END) → 清空输入框, 0是起始位置，END是结束位置，表示删除从起始位置到结束位置的所有内容
        self.passwordField.delete(0,tk.END)


class confirmationView(tk.Toplevel): #Toplevel()是创建一个新的顶级窗口的类构造函数
    def __init__(self,parent,msg,on_close=None):
        super().__init__(master = parent) #master=parent → 父容器引用
        self._on_close = on_close
        self.title("Confirmation Window")
        x = parent.winfo_x() #winfo_x()和winfo_y() → 获取父窗口的位置
        y = parent.winfo_y()
        self.geometry("300x200+%d+%d" %(x+300,y)) #%d的d是digit数字的意思，+%d+%d表示窗口位置，第一个%d是x坐标，第二个%d是y坐标
        self.configure(bg="#607b8d")
        self.resizable(False,False)
        label = tk.Label(self,text=msg,fg="#ffc107",
                         font="Helvetica 12 bold",anchor="center")
        label.place(relx=0.5,rely=0.5,anchor="center")
        closeBtn = tk.Button(self,text="Close",command=self._close) #
        closeBtn.pack(padx=5,pady=5,side="bottom") #pack() → 按钮放在窗口的底部，功能与grid（）和place（）类似。 padx=5,pady=5 → 按钮与窗口边缘的距离

    def _close(self):
        self.destroy()
        if callable(self._on_close): #callable() → 检查 self._on_close 是否是一个可调用的对象（函数或方法）
            self._on_close() #如果是可调用的对象，就调用它，也就是 go_next 函数


if __name__ == "__main__":
    main()