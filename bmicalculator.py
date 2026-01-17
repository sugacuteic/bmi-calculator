from tkinter import *
from tkinter.ttk import *
screen = Tk()
screen.geometry("800x600")
screen.config(background= "white", relief = GROOVE, borderwidth = 10)
screen.title("check your health!")


Label(screen, text = "BMI CALCULATOR", font = ("Arial", 30, "bold", "underline")).grid(row = 0, column = 1, columnspan = 2, padx = 20, pady = 20)
Label(screen, text = "enter height :", font = ("Arial", 15, "bold")).grid(row = 1, column = 0, padx = 20, pady = 20)
Label(screen, text = "enter weight :", font = ("Arial", 15, "bold")).grid(row = 2, column = 0, padx = 20, pady = 20)
height = Entry(screen, font = ("Arial", 15, "bold"))
height.grid(row = 1, column = 1, padx = 20, pady = 20)
weight = Entry(screen, font = ("Arial", 15, "bold")) 
weight.grid(row = 2, column = 1, padx = 20, pady = 20)

vh = ['mt', 'cm', 'feet']
vw = ['kg', 'g', 'pound']
a = StringVar()
hunit = Combobox(screen, values = vh, textvariable = a)
hunit.grid(row = 1, column = 2, padx = 20, pady = 20)
wunit = Combobox(screen, values = vw, textvariable = a)
wunit.grid(row = 2, column = 2, padx = 20, pady = 20)
screen.mainloop()