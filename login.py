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

def showpassword():
    if E3.cget('show') == "*":
        E3.config(show='')
    else:
        E3.config(show="*")

def Login():
    import pymysql as sql
    db=sql.connect(host='localhost',user='root',password='@Ramdas5799',db='project3pm')
    cur=db.cursor()
    cur.execute("select * from admin where username=%s and pasword=%s",(E2.get(),E3.get()))
    result = cur.fetchone()
    if result == None:
        messagebox.showinfo("Result", 'Login fail')
    else:
        top.destroy()
        import home

img = ImageTk.PhotoImage(file=r"C:\DUCAT 2025\images2\pamban-bridge-2.jpg")

L1=Label(top,image=img)
L1.pack()

L=Label(top,text='Welcome Admin Login', bg='purple', fg='white', font=('Forte 25 bold'))
L.place(x=500 , y=50)

L3=Label(top,text='Username', bg='purple', fg='white', font=('Arial 20 bold'))
L3.place(x=200 , y=150)

E2=Entry(top,font=('Arial 20 bold'))
E2.place(x=350 , y=150)

L4=Label(top,text='Password', bg='purple', fg='white', font=('Arial 20 bold'))
L4.place(x=200 , y=200)

E3=Entry(top,font=('Arial 20 bold'),show='*')
E3.place(x=350 , y=200)






B1=Button(top,text='Login' , font=('Arial 20 bold'),command=Login)
B1.place(x=350 , y=250)

c=Checkbutton(top, command=showpassword)
c.place(x=670 , y=210)

top.mainloop()