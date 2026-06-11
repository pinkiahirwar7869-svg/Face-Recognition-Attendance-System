
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Developer:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.geometry("1360x768+0+0")       # set window geometry
          self.root.title("Face Recognition System")    
          
          
          title_lbl=Label(self.root,text="Developer",font=("times new roman",30,"bold"),bg="white",fg="red")
          title_lbl.place(x=0,y=0,width=1360,height=40)

          img_top=Image.open(r"picture\d6.webp")        # write r so automatically convert into in double slace
          img_top=img_top.resize((1360,700),Image.Resampling.LANCZOS)
          self.photoimg_top=ImageTk.PhotoImage(img_top)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg_top)
          f_lbl.place(x=0,y=55,width=1360,height=700)
          
          #frame
          main_frame=Frame(f_lbl,bd=2,bg="white")
          main_frame.place(x=400,y=200,width=500,height=200)
          
          img_top1=Image.open(r"picture\d1.avif")        # write r so automatically convert into in double slace
          img_top1=img_top1.resize((200,200),Image.Resampling.LANCZOS)
          self.photoimg_top1=ImageTk.PhotoImage(img_top1)                # variable name- photoimg

          f_lbl=Label(main_frame,image=self.photoimg_top1)
          f_lbl.place(x=300,y=0,width=200,height=200)

          
          #Developer information
          dev_label=Label(main_frame,text="Hello my name is pinki",font=("times new roman",20,"bold"),fg="blue",bg="white")
          dev_label.place(x=0,y=5)
          
          dev_label=Label(main_frame,text="I am full stack  developer",font=("times new roman",20,"bold"),fg="blue",bg="white")
          dev_label.place(x=0,y=40)
          
           #===========THERD IMAGE=========

          # img2=Image.open(r"D:\face_recognition\picture\d3.jpg")        # write r so automatically convert into in double slace
          # img2=img2.resize((500,400),Image.Resampling.LANCZOS)
          # self.photoimg2=ImageTk.PhotoImage(img2)                # variable name- photoimg

          # f_lbl=Label(main_frame,image=self.photoimg2)
          # f_lbl.place(x=0,y=210,width=500,height=400)
          

if __name__ == "__main__":                   # calling main
        root=Tk()                                #calling root from toolkit
        obj=Developer(root)              # obj of previes class 
        root.mainloop()                            # closint mainloop
                                           # closint mainloop
               