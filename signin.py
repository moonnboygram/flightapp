import tkinter as tk
from PIL import Image, ImageTk
#import webbrowser
from tkinter import ttk
import subprocess
from tkinter import messagebox as msg
import sqlite3
import hashlib

UserRole = [
    "Admin",
    "User"
]

def front_office():
    subprocess.Popen(["python", "office.py"])

def main():
    subprocess.Popen (["python", "admin.py"])

def login():
    username = entry2.get()
    userrole = entryuser.get()
    password = entry3.get()

    if username == "" or password == "":
        msg.showinfo("Alert", "Enter your username and password")
    elif username == "ur": 
        msg.showinfo ("propt", "Unauthorize username and password")

        return
    
    con = sqlite3.connect(
        "Airline.db"
    )
    
    cur = con.cursor() #for creating table
    hashed_password = hashlib.sha256 (password.encode()).hexdigest()

    cur.execute("""
    select * from users where username = ? and password = ? """, (username, password))
    result = cur.fetchone()

    if result:
        msg.showinfo("Alert", "Login successful")
        con.close()
        master.destroy()  


        if userrole.lower() == "admin":
            main()
        elif userrole.lower() == "user":
            front_office()
        
    else:
        msg.showwarning ("Warning", "Unauthorize Access")
        con.close()




master = tk.Tk()
master.geometry("400x300+300+0")
master.title("Signin Page")
master.configure(bg = "#FAF6E3")

#load and fade image

image = Image.open ("bg.jpg").convert("RGBA")
image = image.resize((400,350))

#transperency level

image.putalpha(80)
photo = ImageTk.PhotoImage(image)

bg_label = tk.Label (master, image=photo, bg = "#FAF6E3")
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
bg_label.image = photo

#def login():
    #webbrowser.open("https://www.facebook.com")

label1 = tk.Label(master, text = "Login", font = ("verdana", 20,"bold"), fg = "#AC9008", bg = "#FAF6E3")
label1.grid(row = 0, column=1, pady = 20)

label2 = tk.Label(master, text = "Username:", font = ("verdana", 10, "bold" ), fg = "#AC9008", bg = "#FAF6E3")
label2.grid (row = 1, column = 0, pady = 1)
entry2 = tk.Entry (master, width = 30, relief = "flat")
entry2.grid (row =1, column =1, pady = 20)

labeluser = tk.Label(master, text = " User Role:", font = ("verdana", 10, "bold"), fg = "#AC9008", bg ="#FAF6E3")
labeluser.grid (row =2, column = 0, pady = 0)
entryuser = ttk.Combobox (width = 30, value = UserRole)
entryuser.grid (row =2, column = 1, pady = 5)

label3 = tk.Label (master, text = "Password:", font = ("verdana", 10, "bold"), fg = "#AC9008", bg = "#FAF6E3")
label3.grid (row = 3, column = 0,)
entry3 = tk.Entry (master, width = 30, relief = "flat", show = "*")
entry3.grid (row =3, column = 1, pady = 5)

login_btn = tk.Button (master, text = "Login", font = ("verdana", 10, "bold"), fg = "#FAF6E3", 
                       bg = "#AC9008", width = 10, command = login) #command = login
login_btn.grid (row =4, column= 1, pady= 30)
master.mainloop()
