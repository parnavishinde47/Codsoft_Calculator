"""
Simple Calculator
A basic calculator that performs arithmetic operations
"""
import tkinter as tk
from tkinter import ttk, messagebox


def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract two numbers"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

def power(x, y):
    """Raise x to the power of y"""
    return x ** y

def perform_calculation():
    try:
        num1 = float (entry_num1.get())
        num2 = float (entry_num2.get())
        operation = operation_choice.get().strip()

        if operation == "Add (+)":
            result = add(num1,num2)
            symbol = "+"
        elif operation =="Substract (-)"  : 
            result = subtract(num1, num2)
            symbol = "-"
        elif operation == "Multiply (*)":
            result = multiply(num1, num2)
            symbol = "*"
        elif operation == "Divide (/)":
            result = divide(num1, num2)
            symbol = "/"
        elif operation == "Power (^)":
            result = power(num1, num2)
            symbol = "^"
        else:
            result = "Invalid operation"
            symbol = "?"

        result_label.config(text=f"RESULT: {num1} {symbol} {num2} = {result}")

    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid input.")

#gui setup 

root = tk.Tk()
root.title("CAlCULATOR")
root.geometry("400x300") 
root.resizable(False,False)

#heading 
heading = tk.Label(root, text="CALCULATOR", font=("Arial",16 ,"bold"))
heading.pack(pady = 10)

#number inputs 
frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=5)

tk.Label(frame_inputs, text="First number: ").grid(row=0,column=0, padx=5, pady=5)
entry_num1 = tk.Entry(frame_inputs)
entry_num1.grid(row=0, column=1, padx=5)

tk.Label(frame_inputs, text="Second number: ").grid(row=1,column=0, padx=5, pady=5)
entry_num2 = tk.Entry(frame_inputs)
entry_num2.grid(row=1, column=1, padx=5)

#operation dropdown 
operation_choice = ttk.Combobox(root, values=["Add (+)" ,"Substract (-)" ,"Multiply (*) ","Divide (/)","Power (^)"])
operation_choice.set("ADD (+)")
operation_choice.pack(pady=10)

# Calculate button
calculate_button = tk.Button(root, text="Calculate", command=perform_calculation)
calculate_button.pack(pady=5)

# Result display
result_label = tk.Label(root, text="Result: ", font=("Arial", 12))
result_label.pack(pady=10)

# Run GUI loop
root.mainloop()