from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from tkinter import filedialog
from tkinter import font
from tkinter import Tk,Label
import tkinter.font as font

a=1000
scr=Tk()
scr.geometry("800x700")
scr.config(background="Tan",bd=10,borderwidth=10,relief="ridge")

scr.title("BMI Calculator")
afont=font.Font(family="Impact",size=25,weight="normal",slant="italic")
label=Label(scr,text="Know your health",background="Tan",font=afont,borderwidth=5,relief=SUNKEN)
label.pack()

def bmic():
    wt=float(w.get())
    ht=float(h.get())
    bmi=wt/ht*ht
    msg=""
    if bmi<18.5:
        msg="You are unfortunately under weight"
    elif bmi<30:
        msg="You are perfectly healthy"
    print(msg,bmi)

Label(scr,text="Enter your weight(kg)",background="Tan").pack(side="top",anchor="nw",padx=100,pady=50)
w=Entry(scr,width=20,font="Ariel 20 bold",justify="center",takefocus=TRUE)
w.place(x=a/3,y=a//10)

Label(scr,text="Enter your height(m)",background="Tan").pack(side="top",anchor="nw",padx=100,pady=1)
h=Entry(scr,width=20,font="Ariel 20 bold",justify="center",takefocus=TRUE)
h.place(x=a/3,y=a//6)


b=Button(scr,text="Check Health",command=bmic).place(x=a/4,y=a//4)


scr.mainloop()

