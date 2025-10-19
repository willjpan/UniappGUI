import tkinter as tk

class confirmationView2(tk.Toplevel): 
    def __init__(self,parent,msg):
        super().__init__(master = parent)
        self.title("Enrolled Subjects Window")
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
    