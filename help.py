
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Help:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.geometry("1360x768+0+0")       # set window geometry
          self.root.title("Face Recognition System")    
          
          
          title_lbl=Label(self.root,text="Help Desk",font=("times new roman",30,"bold"),bg="white",fg="red")
          title_lbl.place(x=0,y=0,width=1360,height=40)

          img_top=Image.open(r"picture\h1.avif")        # write r so automatically convert into in double slace
          img_top=img_top.resize((1360,700),Image.Resampling.LANCZOS)
          self.photoimg_top=ImageTk.PhotoImage(img_top)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg_top)
          f_lbl.place(x=0,y=55,width=1360,height=700)
          
          #frame
          dev_label=Label(f_lbl,text="Send your Query on:pinkiahirwar7869@gmail.com",font=("times new roman",20,"bold"),fg="blue")
          dev_label.place(x=550,y=110)
          

if __name__ == "__main__":                   # calling main
        root=Tk()                                #calling root from toolkit
        obj=Help(root)              # obj of previes class 
        root.mainloop()                            # closint mainloop
                                           # closint mainloop
               