"ACCESSORIES"
"AUDIO PRODUCT"
from tkinter import *
from PIL import Image,ImageTk
import tkinter as tk
s1=tk.Tk()
s1.wm_state("zoomed")
s1.title("ONE PLUS")
Imgpath=("C:\\one plus\\product\\logo.png")
Img=Image.open(Imgpath)
bgimg=ImageTk.PhotoImage(Img)
bglabel=Label(s1,i=bgimg)
bglabel.place(relwidth=1,relheight=1)
'''iconimg=Image.open('C:\\one plus\\product\\bg.webp')
tkicon=ImageTk.PhotoImage(iconimg)
s1.iconphoto(False,tkicon)'''
image1=Image.open('C:\\one plus\\product\\10014.png')
im1=ImageTk.PhotoImage(image1)
button=tk.Button(s1,image=im1,fg='black')
button.place(x=150,y=100)
l=Label(s1,text='',font=("TimesNewRoman"),fg="black")
l.place(x=380,y=350)
image2=Image.open('C:\\one plus\\product\\10015.png')
im2=ImageTk.PhotoImage(image2)
button=tk.Button(s1,image=im2,fg='black')
button.place(x=540,y=100)
l=Label(s1,text='',font=("TimesNewRoman"),fg="black")
l.place(x=600,y=350)
image3=Image.open('C:\\one plus\\product\\10016.png')
im3=ImageTk.PhotoImage(image3)
button=tk.Button(s1,image=im3,fg='black')
button.place(x=1050,y=100)
