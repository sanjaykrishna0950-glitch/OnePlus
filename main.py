from tkinter import *
from PIL import Image,ImageTk
import tkinter as tk
s=tk.Tk()
s.wm_state("zoomed")
s.title(" ONE PLUS")
Imgpath="C:\\one plus\\product\\10018.webp"
Img=Image.open(Imgpath)
bgimg=ImageTk.PhotoImage(Img)
bglabel=Label(s,i=bgimg)
bglabel.place(relwidth=1,relheight=1)
iconimg=Image.open("C:\\one plus\\product\\10018.webp")
tkicon=ImageTk.PhotoImage(iconimg)
s.iconphoto(False,tkicon)

l=Label(s,text='PHONE',font=('TimesNewRoman',15),bg='gray',fg='black')
l.place(x=310,y=90)
l=Label(s,text='TABLET',font=('TimesNewRoman',15),bg='gray',fg='black')
l.place(x=420,y=90)
l=Label(s,text='AUDIO',font=('TimesNewRoman',15),bg='gray',fg='black')
l.place(x=540,y=90)
l=Label(s,text='TV & DISPLAY',font=('TimesNewRoman',15),bg='gray',fg='black')
l.place(x=640,y=90)
l=Label(s,text='ACCESSORIES',font=('TimesNewRoman',15),bg='gray',fg='black')
l.place(x=830,y=90)
l=Label(s,text='OFFER',font=('TimesNewRoman',15),bg='gray',fg='black')
l.place(x=930,y=90)
