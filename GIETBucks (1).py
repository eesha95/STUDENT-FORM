from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox

root = Tk()
root.title("Student Form")
root.iconbitmap("star.ico")
root.geometry('1000x1000+0+0')
root.configure(background='#ffffff')

# Dummy login data (Immutable Tuple)
users = (
    ("student1@gmail.com", "12345"),
    ("student2@gmail.com", "abc123"),
    ("admin@gmail.com", "admin")
)

def login():
    email = email_entry.get()
    password = password_entry.get()

    for user in users:
        if email == user[0] and password == user[1]:
            messagebox.showinfo("Login", "Login Successful")
            return

    messagebox.showerror("Login", "Invalid Email or Password")

# image
img = Image.open('star.png')
resize_img = img.resize((500,500))
img = ImageTk.PhotoImage(resize_img)

img_label = Label(root, image=img, bg='#ffffff')
img_label.pack(pady=10, padx=20)

# text label
text_label = Label(root, text="Backdoor : Starbucks", font=('Calibri Light', 18,'bold'), bg='#ffffff', fg='black')
text_label.pack(pady=10, padx=20)

email_label = Label(root, text="Email", font=('Calibri Light', 18,'bold'), bg='#ffffff', fg='black')
email_label.pack(pady=(20,5))

email_entry = Entry(root, font=('Calibri Light', 18,'bold'), fg='black', bg='grey')
email_entry.pack(pady=(5,10))

password_label = Label(root, text="Password", font=('Calibri Light', 18,'bold'), bg='#ffffff', fg='black')
password_label.pack(pady=(20,5))

password_entry = Entry(root, font=('Calibri Light', 18,'bold'), fg='black', bg='grey', show="*")
password_entry.pack(pady=(5,10))

login_btn = Button(root, text="Login", font=('Calibri Light', 18,'bold'), bg='#ffffff', fg='black', command=login)
login_btn.pack(pady=(5,10))

root.mainloop()
