from tkinter import*
from tkinter import ttk
from tkinter import messagebox
import tkinter
from PIL import Image, ImageTk
import os
import cv2
from student import Student
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendence
from developer import Developer
from help import Help
from time import strftime
from datetime import datetime


class Face_Recognition_System:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.geometry("1360x768+0+0")       # set window geometry
          self.root.title("Face Recognition System")           # title name
          
          #===========FIRST IMAGE=========

          img=Image.open(r"D:\face_recognition\picture\download1.jpg.jpg")        # write r so automatically convert into in double slace
          img=img.resize((500,130),Image.Resampling.LANCZOS)
          self.photoimg=ImageTk.PhotoImage(img)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg)
          f_lbl.place(x=0,y=0,width=500,height=130)


          #===========FSECOND IMAGE=========

          img1=Image.open(r"D:\face_recognition\picture\pic1.jpg.jpg")        # write r so automatically convert into in double slace
          img1=img1.resize((500,130),Image.Resampling.LANCZOS)
          self.photoimg1=ImageTk.PhotoImage(img1)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg1)
          f_lbl.place(x=500,y=0,width=500,height=130)

          #===========THERD IMAGE=========

          img2=Image.open(r"D:\face_recognition\picture\m5.jpg")        # write r so automatically convert into in double slace
          img2=img2.resize((500,130),Image.Resampling.LANCZOS)
          self.photoimg2=ImageTk.PhotoImage(img2)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg2)
          f_lbl.place(x=1000,y=0,width=500,height=130)

           #===========BACKGROUND IMAGE=========

          img3=Image.open(r"D:\face_recognition\picture\i5.jpg")        # write r so automatically convert into in double slace
          img3=img3.resize((1360,768),Image.Resampling.LANCZOS)
          self.photoimg3=ImageTk.PhotoImage(img3)                # variable name- photoimg

          bg_img=Label(self.root,image=self.photoimg3)
          bg_img.place(x=0,y=130,width=1360,height=768)

          title_lbl=Label(bg_img,text="FACE RECOGNITION ATTENDANCE SYSTEM",font=("times new roman",30,"bold"),bg="white",fg="red")
          title_lbl.place(x=0,y=0,width=1360,height=35)
          #====================time-----------
          def time():
               string=strftime('%H:%M:%S %p')
               lbl.config(text = string)
               lbl.after(1000, time)
          
          lbl=Label(title_lbl,font=("times new roman",14,"bold"),bg="white",fg="blue")
          lbl.place(x=0,y=0,width=110,height=50)  
          time()  
               

           #===========STUDENT BUTTON=========
          img4=Image.open(r"D:\face_recognition\picture\m8.jpg")        # write r so automatically convert into in double slace
          img4=img4.resize((220,200),Image.Resampling.LANCZOS)
          self.photoimg4=ImageTk.PhotoImage(img4)  

          b1=Button(bg_img,image=self.photoimg4,command=self.student_details,cursor="hand2")
          b1.place(x=200,y=80,width=220,height=200)   

          b1_1=Button(bg_img,text="STUDENT DETAILS",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="green",fg="black")
          b1_1.place(x=200,y=250,width=220,height=35)   


           #===========DETECT FACE BUTTON=========
          img5=Image.open(r"D:\face_recognition\picture\m11.jpg")        # write r so automatically convert into in double slace
          img5=img5.resize((220,220),Image.Resampling.LANCZOS)
          self.photoimg5=ImageTk.PhotoImage(img5)  

          b2=Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face_data)
          b2.place(x=500,y=80,width=220,height=200)   

          b2_2=Button(bg_img,text="FACE DETECTER",cursor="hand2",command=self.face_data,font=("times new roman",15,"bold"),bg="green",fg="black")
          b2_2.place(x=500,y=250,width=220,height=35)   


           #===========ATTENDANCE FACE BUTTON=========
          img6=Image.open(r"D:\face_recognition\picture\m7.jpg")        # write r so automatically convert into in double slace
          img6=img6.resize((220,220),Image.Resampling.LANCZOS)
          self.photoimg6=ImageTk.PhotoImage(img6)  

          b2=Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.attendence_data)
          b2.place(x=800,y=80,width=220,height=200)   

          b2_2=Button(bg_img,text="ATTENDANCE",cursor="hand2",command=self.attendence_data,font=("times new roman",15,"bold"),bg="green",fg="black")
          b2_2.place(x=800,y=250,width=220,height=35)   


           #===========HELP DESK  BUTTON=========
          img7=Image.open(r"D:\face_recognition\picture\download2.jpg.jpg")        # write r so automatically convert into in double slace
          img7=img7.resize((220,220),Image.Resampling.LANCZOS)
          self.photoimg7=ImageTk.PhotoImage(img7)  

          b2=Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.help_data)
          b2.place(x=1100,y=80,width=220,height=200)   

          b2_2=Button(bg_img,text="HELP DESK",cursor="hand2",command=self.help_data,font=("times new roman",15,"bold"),bg="green",fg="black")
          b2_2.place(x=1100,y=250,width=220,height=35)   


          #===========TRAIN  BUTTON=========
          img8=Image.open(r"D:\face_recognition\picture\m6.jpg")        # write r so automatically convert into in double slace
          img8=img8.resize((220,220),Image.Resampling.LANCZOS)
          self.photoimg8=ImageTk.PhotoImage(img8)  

          b2=Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.train_data)
          b2.place(x=200,y=300,width=220,height=200)   

          b2_2=Button(bg_img,text="TRAIN",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="green",fg="black")
          b2_2.place(x=200,y=500,width=220,height=35)   


           #===========PHOTOS  BUTTON=========
          img9=Image.open(r"D:\face_recognition\picture\m3.jpg")        # write r so automatically convert into in double slace
          img9=img9.resize((220,220),Image.Resampling.LANCZOS)
          self.photoimg9=ImageTk.PhotoImage(img9)  

          b2=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img)
          b2.place(x=500,y=300,width=220,height=200)   

          b2_2=Button(bg_img,text="PHOTOS",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="green",fg="black")
          b2_2.place(x=500,y=500,width=220,height=35)   



          #===========DEVELOPER  BUTTON=========
          img10=Image.open(r"D:\face_recognition\picture\download3.jpg")        # write r so automatically convert into in double slace
          img10=img10.resize((220,220),Image.Resampling.LANCZOS)
          self.photoimg10=ImageTk.PhotoImage(img10)  

          b2=Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.developer_data)
          b2.place(x=800,y=300,width=220,height=200)   

          b2_2=Button(bg_img,text="DEVELOPER",command=self.developer_data,cursor="hand2",font=("times new roman",15,"bold"),bg="green",fg="black")
          b2_2.place(x=800,y=500,width=220,height=35)   


           #===========EXIT  BUTTON=========
          img11=Image.open(r"D:\face_recognition\picture\d5.jpg")        # write r so automatically convert into in double slace
          img11=img11.resize((220,220),Image.Resampling.LANCZOS)
          self.photoimg11=ImageTk.PhotoImage(img11)  

          b2=Button(bg_img,image=self.photoimg11,cursor="hand2",command=self.exit)
          b2.place(x=1100,y=300,width=220,height=200)   

          b2_2=Button(bg_img,text="EXIT",cursor="hand2",command=self.exit,font=("times new roman",15,"bold"),bg="green",fg="black")
          b2_2.place(x=1100,y=500,width=220,height=35)  

     def open_img(self):
          os.startfile("Face_Picture")
          
     def exit(self):
          self.exit=tkinter.messagebox.askyesno("face recognition","Are You Sure You Want To Exit",parent=self.root)     
          if self.exit>0:
               self.root.destroy()
          else:
               return     

          #=======================function================ 
     def student_details(self):
          self.new_window=Toplevel(self.root)
          self.app=Student(self.new_window)

     def train_data(self):
          self.new_window=Toplevel(self.root)
          self.app=Train(self.new_window)
          
     def face_data(self):
          self.new_window=Toplevel(self.root)
          self.app=Face_Recognition(self.new_window)

     def attendence_data(self):
          self.new_window=Toplevel(self.root)
          self.app=Attendence(self.new_window)
          
     def developer_data(self):
          self.new_window=Toplevel(self.root)
          self.app=Developer(self.new_window)
          
     def help_data(self):
          self.new_window=Toplevel(self.root)
          self.app=Help(self.new_window)








if __name__ == "__main__":                   # calling main
     root=Tk()                                #calling root from toolkit
     obj=Face_Recognition_System(root)              # obj of previes class 
     root.mainloop()                            # closint mainloop
     




