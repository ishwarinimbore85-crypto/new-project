from tkinter import *

root = Tk()
root.title("Cafe Billing System")
root.geometry("400x400")

Label(root,text="Cafe Billing System",font=("Arial",16)).pack()

Label(root,text="Coffee ₹50").pack()
coffee = Entry(root)
coffee.pack()

Label(root,text="Sandwich ₹80").pack()
sandwich = Entry(root)
sandwich.pack()

Label(root,text="Pizza ₹120").pack()
pizza = Entry(root)
pizza.pack()

def bill():
    c=int(coffee.get())
    s=int(sandwich.get())
    p=int(pizza.get())

    total=(c*50)+(s*80)+(p*120)

    result.config(text="Total Bill = ₹"+str(total))

Button(root,text="Calculate Bill",command=bill).pack()

result=Label(root,text="")
result.pack()

root.mainloop()