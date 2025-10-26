# Tkinter is a inbuilt module to develope window application in python.
# window base
# project name ---  ACADEMY



from tkinter import *
from PIL import Image,ImageTk
from tkinter import ttk
from tkcalendar import Calendar, DateEntry
import random
import datetime
from tkinter import messagebox

top=Tk()
top.title('Welcome')
top.geometry('1400x700')

def login():
    top.destroy()
    import login

def insert():

    s=random.randint(1000,10000)
    k=E2.get()
    k2=E3.get()
    k3=E4.get()
    k5=cb.get()
    format = '%m/%d/%y'
    k6 = cal.get()
    date = datetime.datetime.strptime(k6, format)
    n = date.strftime('%Y-%m-%d')
    k7 = var.get()
    k8 = E5.get()
    format = '%m/%d/%y'
    k9 = cal2.get()
    date = datetime.datetime.strptime(k9 , format)
    n2 = date.strftime('%Y-%m-%d')
    k10 = E6.get()

    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='@Ramdas5799',db='project3pm')
    cur=db.cursor()
    q="insert into students ( id,name,lastname,password,course,dob, gender, Email,RgDate,Address) values('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(s,k,k2,k3,k5,n,k7,k8,n2,k10)
    result=cur.execute(q)
    if(result>0):
        messagebox.showinfo("result","Record insert successfully")
    else:
        messagebox.showinfo("result", "Record not insert successfully")

    E1.delete(0,'end')
    E2.delete(0, 'end')
    E3.delete(0, 'end')
    E4.delete(0, 'end')
    E5.delete(0, 'end')
    E6.delete(0, 'end')
    cb.current(0)
    db.commit()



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




img = ImageTk.PhotoImage(file=r"C:\Project2025\image\college_image.jpg")

L1=Label(top,image=img)
L1.pack()
var=StringVar()  # string VAriable Declare

#c=['Select','Python','Java','PHP','ML','Python AI', 'SQL','DA', 'DSA']

L=Label(top,text='welcome Student Portal', bg='purple', fg='white', font=('Forte 25 bold'))
L.place(x=500 , y=50)

L2=Label(top,text='ID', bg='purple', fg='white', font=('Arial 20 bold'))
L2.place(x=200 , y=100)

E1=Entry(top,font=('Arial 20 bold'))
E1.place(x=350 , y=100)


L3=Label(top,text='Name', bg='purple', fg='white', font=('Arial 20 bold'))
L3.place(x=200 , y=150)

E2=Entry(top,font=('Arial 20 bold'))
E2.place(x=350 , y=150)


L4=Label(top,text='Lastname', bg='purple', fg='white', font=('Arial 20 bold'))
L4.place(x=200 , y=200)

E3=Entry(top,font=('Arial 20 bold'))
E3.place(x=350 , y=200)


L5=Label(top,text='Password', bg='purple', fg='white', font=('Arial 20 bold'))
L5.place(x=200 , y=250)

E4=Entry(top,font=('Arial 20 bold'),show="*")
E4.place(x=350 , y=250)

L6=Label(top,text='Course', bg='purple', fg='white', font=('Arial 20 bold'))
L6.place(x=200 , y=300)

p=showcourse()
cb=ttk.Combobox(top, values = p, font=('Arial 20 bold'))
cb.place(x=350, y=300)

cb.current(0)

L7=Label(top,text='DOB', bg='purple', fg='white', font=('Arial 20 bold'))
L7.place(x=200 , y=350)

cal = DateEntry(top, width=20,bg='darkblue',fg='white', year=1999 , font=('Arial 20 bold'))
cal.place(x=350,y=350)

L8=Label(top,text='Gender', bg='purple', fg='white', font=('Arial 20 bold'))
L8.place(x=200 , y=400)

r1 = Radiobutton(top, text='Male', value='Male',variable=var , font=('Arial 20 bold'))
r1.place(x=350 , y=400)

r2 = Radiobutton(top, text='Female', value='Female',variable=var , font=('Arial 20 bold'))
r2.place(x=450 , y=400)

r3 = Radiobutton(top, text='Other', value='Other',variable=var , font=('Arial 20 bold'))
r3.place(x=590 , y=400)

L9=Label(top,text='Email', bg='purple', fg='white', font=('Forte 20 bold'))
L9.place(x=200 , y=450)
E5=Entry(top,font=('Arial 20 bold'))
E5.place(x=350 , y=450)

L9=Label(top,text='RgDate', bg='purple', fg='white', font=('Forte 20 bold'))
L9.place(x=200 , y=500)
cal2 = DateEntry(top, width=20,bg='darkblue',fg='white', year=2025 , font=('Arial 20 bold'))
cal2.place(x=350,y=500)


L10=Label(top,text='Address', bg='purple', fg='white', font=('Forte 20 bold'))
L10.place(x=200 , y=550)
E6=Entry(top,font=('Arial 20 bold'))
E6.place(x=350 , y=550)

B1=Button(top,text='submit' , font=('Arial 20 bold'),command=insert)
B1.place(x=350 , y=600)

B2=Button(top,text='Login' , font=('Arial 20 bold'),command=login)
B2.place(x=500 , y=600)



#top.config(bg='blue')

top.mainloop()


