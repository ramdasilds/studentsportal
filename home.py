from tkinter import *
from PIL import Image,ImageTk
from tkinter import ttk
from tkcalendar import Calendar, DateEntry
import random
import datetime
from tkinter import messagebox

top=Tk()
top.title('Home')
top.geometry('1400x700')

def showcourse():
    h=[]
    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='@Ramdas5799',db='project3pm')
    cur=db.cursor()
    v="select * from coursefee"
    cur.execute(v)
    s2=cur.fetchall()
    for i in s2:
        n=i[0]
        h.append(n)
    return h


def AddTeachers():
    top5=Toplevel(top)
    top5.geometry('900x600')
    img = ImageTk.PhotoImage(file=r"C:\Users\ramda\OneDrive\Desktop\ramp.jpg")
    L1=Label(top5, image = img)
    L1.pack()

    # def insertCourse():
    #     k=E1.get()
    #     k2=E2.get()
    #     import pymysql as sql
    #     db = sql.connect(host='localhost', user='root', password='@Ramdas5799', db='project3pm')
    #     cur = db.cursor()
    #     s="insert into coursefee values('%s', '%s')"%(k,k2)
    #     result=cur.execute(s)
    #
    #     if(result>0):
    #         messagebox.showinfo("result","Course add successfully")
    #     else:
    #         messagebox.showinfo("result" , "course not add successfully")
    #     db.commit()

    L1=Label(top5,text='ADDTeacher', font=('Arial 20 bold'))
    L1.place(x=500 , y=50)
    L1=Label(top5,text='Name', font=('Arial 20 bold'))
    L1.place(x=300 , y=150)
    E1=Entry(top5,font=('Arial 20 bold'))
    E1.place(x=450, y=150)
    L2=Label(top5,text='Course', font=('Arial 20 bold'))
    L2.place(x=300 , y=200)

    E2=Entry(top5,font=('Arial 20 bold'))
    E2.place(x=450, y=200)
    p = showcourse()
    cb = ttk.Combobox(top5, values=p, font=('Arial 20 bold'))
    cb.place(x=450, y=200)

    L2 = Label(top5, text='Exp', font=('Arial 20 bold'))
    L2.place(x=300, y=250)

    E2=Entry(top5,font=('Arial 20 bold'))
    E2.place(x=450, y=250)

    b6 = Button(top5, text='ADDTeacher', font=('Arial 20 bold'), )
    b6.place(x=300, y=350)
    top5.mainloop()




def AddCourse():
    top4=Toplevel(top)
    top4.geometry('900x600')
    img = ImageTk.PhotoImage(file=r"C:\Users\ramda\OneDrive\Desktop\ramp.jpg")
    L1=Label(top4, image = img)
    L1.pack()

    def insertCourse():
        k=E1.get()
        k2=E2.get()
        import pymysql as sql
        db = sql.connect(host='localhost', user='root', password='@Ramdas5799', db='project3pm')
        cur = db.cursor()
        s="insert into coursefee values('%s', '%s')"%(k,k2)
        result=cur.execute(s)

        if(result>0):
            messagebox.showinfo("result","Course add successfully")
        else:
            messagebox.showinfo("result" , "course not add successfully")
        db.commit()

    L1=Label(top4,text='Course', font=('Arial 20 bold'))
    L1.place(x=300 , y=50)
    E1=Entry(top4,font=('Arial 20 bold'))
    E1.place(x=500, y=50)

    L2=Label(top4,text='CourseFee', font=('Arial 20 bold'))
    L2.place(x=300 , y=150)
    E2=Entry(top4,font=('Arial 20 bold'))
    E2.place(x=500, y=150)

    b1 = Button(top4, text='ADDCOURSE', font=('Arial 10 bold'), command=insertCourse)
    b1.place(x=300, y=250)
    top4.mainloop()



def show():
    for i in tv.get_children():
        tv.delete(i)
    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='@Ramdas5799',db='project3pm')
    cur=db.cursor()
    s="select * from students "
    cur.execute(s)
    result = cur.fetchall()
    for col in result:
        id=col[0]
        name=col[1]
        lastname = col[2]
        password = col[3]
        course = col[4]
        dob = col[5]
        gender  = col[6]
        email = col[7]
        rgdate = col[8]
        address = col[9]

        Deposit_Fee = col[10]
        Panding_Fee = col[11]
        Deposit_Date = col[12]
        tv.insert("",'end',values=(id,name,lastname,password,course,dob,gender,email,rgdate,address,Deposit_Fee, Panding_Fee,Deposit_Date))

def Search():
    for i in tv.get_children():
        tv.delete(i)
    p=e9.get()

    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='@Ramdas5799',db='project3pm')
    cur=db.cursor()
    q="select * from students where name=%s or course=%s"
    t=(p,p)
    cur.execute(q,t)
    result = cur.fetchall()
    for col in result:
        id = col[0]
        name = col[1]
        lastname = col[2]
        password = col[3]
        course = col[4]
        dob = col[5]
        gender = col[6]
        email = col[7]
        rgdate = col[8]
        address = col[9]
        tv.insert("", 'end', values=(id, name, lastname, password, course, dob, gender, email, rgdate, address))


def Delete():
    p=e9.get()

    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='@Ramdas5799',db='project3pm')
    cur=db.cursor()
    d="delete from students where name=%s"
    result=cur.execute(d,p)

    if(result>0):
        messagebox.showinfo("Result","Record deleted successfully")
    else:
        messagebox.showinfo("Result", "Record not found")

    db.commit()

def update():
    p=e9.get()
    g=e10.get()

    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='@Ramdas5799',db='project3pm')
    cur=db.cursor()
    v=(g,p)
    s="update students set course=%s where id=%s"
    result=cur.execute(s,v)

    if(result>0):
        messagebox.showinfo("Result","Record update successfully")
    else:
        messagebox.showinfo("Result", "Record not updated")

    db.commit()

def UpdateFees():
    top2=Toplevel(top)
    top2.geometry('900x600')
    img = ImageTk.PhotoImage(file=r"C:\Project2025\image\college_home.jpg")

    L1= Label(top2,image=img)
    L1.pack()



    def InsertFees():
        c1 = E1.get()
        course = cb.get()
        f= E2.get()
        format = '%m/%d/%y'
        s = cal.get()
        date = datetime.datetime.strptime(s, format)
        n = date.strftime('%Y-%m-%d')

        import pymysql as sql
        db = sql.connect(host='localhost', user='root', password='@Ramdas5799', db='project3pm')
        cur = db.cursor()

        h="select Fees from coursefee where CourseName=%s"
        cur.execute(h,(course,))
        result = cur.fetchone()
        t=result[0]
        cur2 = db.cursor()

        h3= "select Pending_Fee from students where name=%s"
        cur2.execute(h3,(c1,))
        result2 = cur2.fetchone()
        t2 = result2[0] if result2 else None
        print("Previous pending fee:", t2)

        if t2 is not None:
            df2 = t2 -int(f)
            b=(df2,n,c1)
            n2 = "update students set Pending_Fee=%s, Deposit_Date=%s where name =%s"
            result3 = cur.execute(n2, b)
            if(result3 > 0):
                messagebox.showinfo("Result", "your Record update successfully")
            else:
                messagebox.showinfo("Result", "your record  not update")

        else:
            df = t - int(f)
            n2 = "update students set  Deposit_Fee =%s , Pending_Fee=%s, Deposit_Date=%s where name=%s"
            b = (f, df, n, c1)
            result3 = cur.execute(n2, b)
            if(result3 > 0):
                messagebox.showinfo("Result", "your Record update successfully")
            else:
                messagebox.showinfo("Result", "your record  not update")

        db.commit()


    k = ['Select', 'Python', 'Java', 'PHP', 'ML', 'Python AI', 'SQL', 'DA', 'DSA']
    L=Label(top2,text='FeeForm', font=('Arial 20 bold'))
    L.place(x=400 , y=50)
    L1 = Label(top2, text='Name', bg='purple', font=('Arial 20 bold'))
    L1.place(x=300, y=150)
    E1=Entry(top2,font=('Arial 20 bold'))
    E1.place(x=450, y=150)
    L2 = Label(top2, text='Course', bg='purple', font=('Arial 20 bold'))
    L2.place(x=300, y=200)
    cb = ttk.Combobox(top2, values=k, font='Arial 20 bold')
    cb.place(x=450, y=200)
    L3 = Label(top2, text='FeesAmt', bg='purple', font=('Arial 20 bold'))
    L3.place(x=300, y=250)
    E2=Entry(top2,font=('Arial 20 bold'))
    E2.place(x=450, y=250)
    L4 = Label(top2, text='FeesDate', bg='purple', fg='black', font=('Forte 20 bold'))
    L4.place(x=300, y=300)
    cal = DateEntry(top2, width=20, bg='darkblue', fg='black', year=2025, font=('Arial 20 bold'))
    cal.place(x=450, y=300)
    B1 = Button(top2, text='SubmitFees', font=('Arial 10 bold'),command=InsertFees)
    B1.place(x=300, y=400)
    cb.current(0)

    top2.config(bg='lightyellow')
    top2.mainloop()


img = ImageTk.PhotoImage(file=r"C:\DUCAT230PM\DUCAT JUNE\IMAGE\natural.png")

L1=Label(top,image=img)
L1.pack()

L=Label(top,text='Welcome To Homepage', bg='purple', fg='white', font=('Forte 25 bold'))
L.place(x=500 , y=30)

tv = ttk.Treeview(top,height=15)
tv['columns']=('id','name','lastname','password','course','dob','gender','Email','RgDate','Address','Deposit_Fee','Pending_Fee','Deposit_Date')
tv.column('#0', width=0, stretch=NO)
tv.column('id', anchor=CENTER, width=100)
tv.column('name', anchor=CENTER, width=100)
tv.column('lastname', anchor=CENTER, width=100)
tv.column('password', anchor=CENTER, width=100)
tv.column('course', anchor=CENTER, width=100)
tv.column('dob', anchor=CENTER, width=100)
tv.column('gender', anchor=CENTER, width=100)
tv.column('Email', anchor=CENTER, width=100)
tv.column('RgDate', anchor=CENTER, width=100)
tv.column('Address', anchor=CENTER, width=100)

tv.column('Deposit_Fee', anchor=CENTER, width=100)
tv.column('Pending_Fee', anchor=CENTER, width=100)
tv.column('Deposit_Date', anchor=CENTER, width=100)



tv.heading('id', text='id', anchor=CENTER)
tv.heading('name', text='name', anchor=CENTER)
tv.heading('lastname', text='lastname', anchor=CENTER)
tv.heading('password', text='password', anchor=CENTER)
tv.heading('course', text='course', anchor=CENTER)
tv.heading('dob', text='dob', anchor=CENTER)
tv.heading('gender', text='gender',anchor=CENTER)
tv.heading('Email', text='Email', anchor=CENTER)
tv.heading('RgDate', text='RgDate', anchor=CENTER)
tv.heading('Address', text='Address', anchor=CENTER)

tv.heading('Deposit_Fee', text='Deposit_Fee', anchor=CENTER)
tv.heading('Pending_Fee', text='Pending_Fee', anchor=CENTER)
tv.heading('Deposit_Date', text='Deposit_Date', anchor=CENTER)


tv.place(x=70,y=200)


B2=Button(top,text='ShowData' , font=('Arial 20 bold'),command=show)
B2.place(x=100 , y=550)

e9=Entry(top,font=('Arial 20 bold'))
e9.place(x=100 ,y=100)

e10=Entry(top,font=('Arial 20 bold'))
e10.place(x=100 ,y=50)

b9=Button(top,text='search', font=('Arial 14 bold'),command=Search)
b9.place(x=410, y=100)

b9=Button(top,text='Delete', font=('Arial 14 bold'),command=Delete)
b9.place(x=500, y=100)

b9=Button(top,text='Update', font=('Arial 14 bold'),command=update)
b9.place(x=600, y=100)

b9=Button(top,text='UpdateFees', font=('Arial 14 bold'),command=UpdateFees)
b9.place(x=700, y=100)

b9=Button(top,text='AddCourse', font=('Arial 14 bold'),command=AddCourse)
b9.place(x=850, y=100)

b10=Button(top,text='ADDTeacher', fg='black', font=('Arial 14 bold'),command=AddTeachers)
b10.place(x=1050, y=100)

top.mainloop()



