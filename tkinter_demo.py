# import tkinter module and all its functions.
import tkinter as tk 
from tkinter import *


# create a function to get the digit pressed by the user.
def get_digit(digit):
    # get the current value of the result label.
    current_value = result_label.cget("text")

    # if the current value is 0, replace it with the digit pressed by the user.
    if current_value == "0":
        result_label.config(text=str(digit))
    else:
        # otherwise, append the digit pressed by the user to the current value.
        result_label.config(text=current_value + str(digit))

# create a function to clear the result label.
def clear():
    result_label.config(text=" ")

# define global variables to store the first number, second number and operator.
first_number = second_number = operator = None

# create a function to get the operator pressed by the user.
def get_operator(op):
    global first_number, operator
    first_number = int(result_label["text"])
    operator = op
    result_label.config(text="")

# create a function to calculate the result based on the operator pressed by the user.
def result():
    # define global variables to store the first number, second number and operator.
    global first_number, second_number, operator

    # get the second number from the result label.
    second_number = int(result_label["text"])
    # 
    if operator == "+":
        result_label.config(text=str(first_number + second_number))
    elif operator == "-":
        result_label.config(text=str(first_number - second_number))
    elif operator == "*":
        result_label.config(text=str(first_number * second_number))
    else:
        if second_number == 0:
            result_label.config(text="Error")
        else:

            result_label.config(text=str(round(first_number / second_number, 2)))



# create a window.
root = tk.Tk()

# set the title of the window and its size , resizable property.
root.title("My Calculator")
root.geometry("280x380")
root.resizable(0, 0)

# set the background color of the window.
root.configure(bg="black")

# create a label to display the result of the calculation.
result_label = Label(
    root,
    text="0",
    bg="black",
    fg="white",
    font=("Arial", 20,"bold"),
    anchor="e"
)

# place the label in the window using grid layout manager.
result_label.grid(
    row=0,
    column=0,
    pady=(50,25),
    columnspan=5,
    stick="we"
    )



# create a button for the number 7.
btn7 = Button(
    root,
    text='7',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(7)
    )

# place the button in the window using grid layout manager.
btn7.grid(
    row=1,
    column=0
    )

# create a button for the number 8.
btn8 = Button(
    root,
    text='8',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(8)
    )

# place the button in the window using grid layout manager.
btn8.grid(
    row=1,
    column=1
    )

# create a button for the number 9.
btn9 = Button(
    root,
    text='9',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(9)
    )

# place the button in the window using grid layout manager.
btn9.grid(
    row=1,
    column=2
    )

# create a button for the number addition.
btn_add = Button(
    root,
    text='+',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_operator('+')
    
    )

# place the button in the window using grid layout manager.
btn_add.grid(
    row=1,
    column=3
    )

# Now we will create buttons for the numbers 4, 5, 6 and subtraction operator.

# create a button for the number 4.
btn4 = Button(
    root,
    text='4',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(4)
    )

# place the button in the window using grid layout manager.
btn4.grid(
    row=2,
    column=0
    )

# create a button for the number 5.
btn5 = Button(
    root,
    text='5',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(5)  
    )

# place the button in the window using grid layout manager.
btn5.grid(
    row=2,
    column=1
    )

# create a button for the number 6.
btn6 = Button(
    root,
    text='6',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(6)
    )

# place the button in the window using grid layout manager.
btn6.grid(
    row=2,
    column=2
    )

# create a button for the number addition.
btn_sub = Button(
    root,
    text='-',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_operator('-')
    )

# place the button in the window using grid layout manager.
btn_sub.grid(
    row=2,
    column=3
    )

# Now we will create buttons for the numbers 1, 2, 3 and multiplication operator.

# create a button for the number 1.
btn1 = Button(
    root,
    text='1',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(1)
    )

# place the button in the window using grid layout manager.
btn1.grid(
    row=3,
    column=0
    )

# create a button for the number 2.
btn2 = Button(
    root,
    text='2',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(2)
    )

# place the button in the window using grid layout manager.
btn2.grid(
    row=3,
    column=1
    )

# create a button for the number 3.
btn3 = Button(
    root,
    text='3',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(3)
    )

# place the button in the window using grid layout manager.
btn3.grid(
    row=3,
    column=2
    )

# create a button for the number multiplication.
btn_multi = Button(
    root,
    text='*',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,  
    command=lambda: get_operator('*')
    )

# place the button in the window using grid layout manager.
btn_multi.grid(
    row=3,
    column=3
    )

# Now we will create buttons for the clear,number 0 and division operator.



# create a button for the number clear.
btn_clr = Button(
    root,
    text='C',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: clear()
    
    )

# place the button in the window using grid layout manager.
btn_clr.grid(
    row=4,
    column=0
    )

# create a button for the number 0.
btn0 = Button(
    root,
    text='0',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_digit(0)
    )

# place the button in the window using grid layout manager.
btn0.grid(
    row=4,
    column=1
)


# create a button for the number Equal.
btn_equal = Button(
    root,
    text='=',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command = lambda:result()
    
    )

# place the button in the window using grid layout manager.
btn_equal.grid(
    row=4,
    column=2
    )

# create a button for the number Division.
btn_div = Button(
    root,
    text='/',
    bg="#ffffff",
    fg='black',
    font=('verdana', 14),
    width=5, height=2,
    command=lambda: get_operator('/')
   
    )

# place the button in the window using grid layout manager.
btn_div.grid(
    row=4,
    column=3
    )


# start the main event loop of the window.
root.mainloop()
