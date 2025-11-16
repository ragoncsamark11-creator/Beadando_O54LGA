import tkinter as tk
from tkinter import ttk

def calculate_miles_to_km():
    """Converts the value in the entry field from miles to kilometers."""
    try:
        
        miles_input = entry.get()
        
        
        km_output = float(miles_input) * 1.61
        
       
        output_label.config(text=f'{km_output:.2f} km')
        
    except ValueError:
        output_label.config(text='Invalid Input')

window = tk.Tk()
window.title('Miles to Kilometers Converter')

window.geometry('300x150') 

title_label = ttk.Label(
    master=window, 
    text='Miles to Kilometers Converter', 
    font='Arial 15 bold')
title_label.pack(pady=10)

input_frame = ttk.Frame(master=window)

entry = ttk.Entry(master=input_frame)

button = ttk.Button(
    master=input_frame, 
    text='Convert', 
    command=calculate_miles_to_km)

entry.pack(side='left', padx=10)
button.pack(side='left')
input_frame.pack(pady=10)
output_label = ttk.Label(
    master=window, 
    text='Output will be shown here', 
    font='Arial 12')
output_label.pack()
window.mainloop()
