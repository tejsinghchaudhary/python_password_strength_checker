import tkinter as tk
from password_strength_checker import password_strength_checker

#create the main application window
root = tk.Tk()

#set the application title
root.title("Password Strength Checker")

#set the application window size
root.geometry("1024x768")

#set the background color of the application window
root.configure(bg="#f00909")


#create the application heading

heading = tk.Label(

    root,
    text = "Password Stregnth Checker",
    font = ("Arial",50,"bold"),
    bg = "#f00909",
    fg = "white"
)


#display the heading

heading.pack(pady=30)

#create a label for password input

password_label = tk.Label(
    root,
    text = "Enter your password: ",
    font = ("Arial",12),
    bg = "#f00909",
    fg = "white"
)

password_label.pack(pady=10)

#create the password input field

password_entry = tk.Entry(
    root,
    width = 30,
    font = ("Arial",14),
    show = "*"
)

password_entry.pack(pady=10)


#function to show or hide the password

def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.config(show = "")
        show_button.config(text = "Hide Password")

    else:
        password_entry.config(show = "*")
        show_button.config(text = "show password")



#create the show/hide password button

show_button = tk.Button(
    root,
    text = "Show Password",
    command = toggle_password
)

show_button.pack(pady=5)


#function to check password strength

def check_password():

    password = password_entry.get()

    result = password_strength_checker(password)

    result_label.config(text = result)


#create the check password button

check_button= tk.Button(
    root,
    text = "Check Password",
    command = check_password,
    font = ("Arial",12,"bold")
)

check_button.pack(pady=10)


#create a label to display password strength

result_label = tk.Label(
    root,
    text = "",
    font = ("Arial", 12, "bold"),
    bg = "#f00909",
    fb = "white"
)

result_label.pack(pady=10)

#run the application
root.mainloop()