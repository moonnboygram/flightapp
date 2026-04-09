# create a signup page with Fullname, Username and password 

from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox as msg
import sqlite3 
import subprocess
import hashlib #for a more professional and secure password, bcrypt
from tkinter import ttk

UserRole = [
    "Admin",
    "User"

]


top = Tk()
top.geometry("500x400+300+0")
top.title("sign up")
top.configure(background= "white")
image = Image.open ("bg.jpg")
photo = ImageTk.PhotoImage(image)  

def signup():
    subprocess.Popen(["python", "signin.py"]) #Subprocess.Popen helps you to get to another page

def sign():
    fullname = entry1.get()
    username = entry2.get()
    password = entry3.get()
    userrole = entryuser.get()
    remark = entry4.get("1.0", "end").strip() #means start from the first point to the end
             
    if fullname == "" or username == "" or password == "" or userrole == "" or remark.strip()== "":
        msg.showinfo("alert", "Empty Record Not Allowed! Please Fill The Form.")
        return
    # else:
        # con = sqlite3.connect("Airline.db")
        # cur = con.cursor()
    
    try:
        con = sqlite3.connect("Airline.db")
        cur = con.cursor()

        hashed_password = hashlib.sha256 (password.encode()).hexdigest()
        
        cur.execute("""insert into users(fullname, username, userrole, password, remark)
                    values(?,?,?,?,?)""",(fullname, username, userrole, hashed_password, remark))
        
        con.commit()
        con.close()

         
        msg.showinfo("Alert", "Successfully Registered")
        top.destroy()
        signup()

    except sqlite3.IntegrityError:
        msg.showinfo("Alert", "Username Already Exist")

imagelabel = Label(top, image = photo)
imagelabel.place(relheight= 1, relwidth= 1 ) 

signup1 = Label (top, text = "Sign up page", font = ("verdana", 20, "bold"),background = "white", fg = "black")
signup1.grid (row = 0, column= 1)

fullname = Label (top, text = "Fullname:", font = ("verdana", 10, "bold"), bg = "white", fg = "black")
fullname.grid (row = 1, column = 0)
entry1 = Entry (top, width=50)
entry1.grid (row = 1, column = 1, pady = 10)

username = Label (top, text = "Username:", font = ("verdana", 10,"bold"), bg = "white", fg = "black")
username.grid (row = 2, column = 0)
entry2 = Entry (top, width=50)
entry2.grid (row = 2, column= 1, pady = 10)

labeluser = Label(top, text = "User Role:", font = ("verdana", 10, "bold"), bg = "white", fg = "black")
labeluser.grid (row = 3, column = 0)
entryuser = ttk.Combobox (width = 50, value = UserRole)
entryuser.grid(row =3, column = 1, pady = 10)

password = Label (top, text = "Password:", font = ("verdana", 10, "bold"), bg = "white", fg = "black")
password.grid ( row = 4, column = 0)
entry3 = Entry (top,show = "*", width =50)
entry3.grid(row = 4, column = 1)

remark = Label (top, text = "Remark", font = ("verdana", 10, "bold"), fg = "black", bg = "white")
remark.grid (row = 5, column= 0)
entry4 = Text (top, width = 40, height = 10)
entry4.grid (row = 5, column= 1, pady = 10)

btn = Button (top, text = "sign up", font = ("verdana", 10, "bold"), bg = "white", fg= "black", width =20, command=sign)
btn.grid (row = 6, column =1)

top.mainloop()
 