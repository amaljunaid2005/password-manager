from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_pass():
    pass_entry.delete(0, "end")
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for char in range(randint(8, 10))]
    password_symbols = [choice(symbols) for char in range(randint(2, 4))]
    password_numbers = [choice(numbers) for char in range(randint(2, 4))]

    password_list= password_letters + password_numbers + password_symbols

    shuffle(password_list)

    password = "".join(password_list)

    pass_entry.insert(0,password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    email=email_entry.get()
    password=pass_entry.get()
    website=web_entry.get()
    new_data={
        website: {
            "email": email,
            "password": password
        }
    }
    if len(password)==0 or len(email)==0 or len(website)==0:
        messagebox.showinfo(title="Alert",message="Please fill in all the fields.")
    else:
        ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email} "
                                                             f"\nPassword: {password} \nIs it ok to save?")
        if ok:
            try:
                with open("data.json","r") as pass_file:
                    data= json.load(pass_file)
            except FileNotFoundError:
                data=new_data
            else:
                data.update(new_data)
            finally:
                with open("data.json","w") as pass_file:
                    json.dump(data, pass_file, indent=4)
                    web_entry.delete(0,"end")
                    pass_entry.delete(0,"end")

# ---------------------------- SEARCH PASSWORD ------------------------------- #
def find_password():
    website=web_entry.get()
    try:
        with open("data.json","r") as pass_file:
            pass_data=json.load(pass_file)
    except FileNotFoundError:
        messagebox.showinfo("Error", "No Data File Found")
    else:
        if website in pass_data:
            email=pass_data[website]["email"]
            password=pass_data[website]["password"]
            messagebox.showinfo(website, f"Email: {email} \nPassword: {password}")
        else:
            messagebox.showinfo("Error", "No details for this website exists")

# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("Password Manager")
window.config(pady=50,padx=50)

canvas=Canvas(width=200, height=200)
logo_img=PhotoImage(file="logo.png")
canvas.create_image(100,100, image=logo_img)
canvas.grid(column=1, row=0)

web_label=Label(text="Website:")
web_label.grid(column=0,row=1)

web_entry=Entry()
web_entry.focus()
web_entry.grid(row=1,column=1)

email_label=Label(text="Email/Username:")
email_label.grid(column=0,row=2)

email_entry=Entry(width=35)
email_entry.insert(0,"amaljunaid2005@gmail.com")
email_entry.grid(row=2,column=1,columnspan=2)

pass_label=Label(text="Password:")
pass_label.grid(column=0, row=3)

pass_entry=Entry(width=20)
pass_entry.grid(column=1, row=3)

generate_button=Button(text="Generate Password", width=11, command=generate_pass)
generate_button.grid(column=2,row=3)

add_button=Button(text="Add", width=33, command=save)
add_button.grid(row=4,column=1,columnspan=2)

search_button=Button(text="Search",width=11, command=find_password)
search_button.grid(column=2,row=1)

window.mainloop()
