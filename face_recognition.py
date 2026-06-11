from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np

class Face_Recognition:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.geometry("1360x768+0+0")       # set window geometry
          self.root.title("Face Recognition System")           # title name
          
          
          title_lbl=Label(self.root,text="FACE RECOGNITION SOFTWARE SYSTEM",font=("times new roman",40,"bold"),bg="white",fg="green")
          title_lbl.place(x=0,y=0,width=1360,height=35)

          #===========FIRST IMAGE=========

          img_top=Image.open(r"D:\face_recognition\picture\m13.jpg")        # write r so automatically convert into in double slace
          img_top=img_top.resize((650,700),Image.Resampling.LANCZOS)
          self.photoimg_top=ImageTk.PhotoImage(img_top)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg_top)
          f_lbl.place(x=0,y=55,width=650,height=700)
          
          #=================2nd image==========
          img_bottom=Image.open(r"picture\m14.jpg")        # write r so automatically convert into in double slace
          img_bottom=img_bottom.resize((950,650),Image.Resampling.LANCZOS)
          self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg_bottom)
          f_lbl.place(x=650,y=55,width=950,height=650)
          
          # button
          b1_1=Button(f_lbl,text="Face Recognition",command=self.face_recog,cursor="hand2",font=("times new roman",18,"bold"),bg="red",fg="white")
          b1_1.place(x=365,y=580,width=200,height=35)
          
          #===========================Attendance============
          
     def mark_attendance(self,i,n,d):
          with open("pinki.csv","r+",newline="\n") as f:
               myDataList=f.readlines()
               name_list=[]
               for line in myDataList :
                    entry=line.split((","))     #,saprated value
                    name_list.append(entry[0])
               if((i not in name_list) and (n not in name_list) and (d not in name_list) ):
                    now=datetime.now()
                    d1=now.strftime("%d/%m/%Y")
                    dtString=now.strftime("%H:%M:%S")
                    f.writelines(f"\n{i},{n},{d},{dtString},{d1},Present")
                    
          
          #=========================face recognition=========
          
     def face_recog(self):
          def draw_boundray(img, classifier, scaleFactor, minNeighbors, color, text, clf):
               gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
               features=classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
               
               coord=[]
               
               for(x,y,w,h) in features:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                    id, predict=clf.predict(gray_image[y:y+h, x:x+w])
                    confidence=int((100 * (1 - predict / 300)))
                    
                    conn = mysql.connector.connect(host="localhost", user="root", password="Wfxtrk@67gh", database="face_recognition")
                    my_cursor = conn.cursor()
                    
                    my_cursor.execute("select stu_id from student where stu_id="+str(id))
                    i=my_cursor.fetchone()
                    i="+".join(i)
                    
                    my_cursor.execute("select Name from student where stu_id="+str(id))
                    n=my_cursor.fetchone()
                    n="+".join(n)
                     
                    my_cursor.execute("select Department from student where stu_id="+str(id))
                    d=my_cursor.fetchone()
                    d="+".join(d)
                    
                    
                    if confidence >60:   # केवल high confidence पर DB query करें
                          cv2.putText(img, f" stu_id :{i}",(x,y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8,(0, 255, 255), 3)
                          cv2.putText(img, f" Name   :{n}",(x,y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 255), 3)
                          cv2.putText(img, f" Department :{d}",(x,y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 255), 3)
                          self.mark_attendance(i,n,d)
                    else:
                     cv2.rectangle(img,(x,y),(x+w,y+h),(0, 0, 255),3)
                     cv2.putText(img, f"Unknown Face", (x,y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    
                    # id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                    # confidence = int(100 * (1 - predict / 300))

                    # if confidence < 70:
                    #    conn = mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
                    #    my_cursor = conn.cursor()
                    #    my_cursor.execute("SELECT stu_id, Name, Department FROM student WHERE stu_id=%s",(id,))
                    #    result = my_cursor.fetchone()

                    #    if result:
                    #      i = str(result[0])
                    #      n = str(result[1])
                    #      d = str(result[2])

                    #      cv2.putText(img, f"ID: {i}", (x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(0,255,255),2)
                    #      cv2.putText(img, f"Name: {n}", (x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(0,255,255),2)
                    #      cv2.putText(img, f"Dept: {d}", (x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(0,255,255),2)
                    #      self.mark_attendance(i,n,d)
                    #      conn.close()

                    # else:
                    #      cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    #      cv2.putText(img,"Unknown Face",(x,y-10),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),2)

                    
                    coord=[x, y, w, h]

               return coord    
                               
          def recognize(img,clf,faceCascade):
                  coord =draw_boundray(img,faceCascade,1.1,10,(255,25,255),"Face",clf)
                  return img
     
          faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
          clf=cv2.face.LBPHFaceRecognizer_create()
          clf.read("classifier.xml")
     
          video_cap=cv2.VideoCapture(0)
     
          while True:
            ret,img=video_cap.read()
            img=recognize(img,clf,faceCascade)
            img = cv2.resize(img, (620, 460))
            cv2.imshow("Welcome to face detection system",img)
          
            if cv2.waitKey(1) & 0xFF == ord('q'):
                   break
          video_cap.release()
          cv2.destroyAllWindows()
          
    

                                              
if __name__ == "__main__":                   # calling main
     root=Tk()                                #calling root from toolkit
     obj=Face_Recognition(root)              # obj of previes class 
     root.mainloop()                            # closint mainloop
     
