from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog

mydata=[]
class Attendence:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.geometry("1360x768+0+0")       # set window geometry
          self.root.title("Face Recognition System")           # title name
          
          # ===========Variable-------
          self.var_atten_id=StringVar()
          self.var_atten_Name=StringVar()
          self.var_atten_Department=StringVar()
          self.var_atten_Time=StringVar()
          self.var_atten_Date=StringVar()
          self.var_atten_Attendence=StringVar()
          
          
          ########1----
          img=Image.open(r"D:\face_recognition\picture\d1.jpg")        # write r so automatically convert into in double slace
          img=img.resize((700,200),Image.Resampling.LANCZOS)
          self.photoimg=ImageTk.PhotoImage(img)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg)
          f_lbl.place(x=0,y=0,width=700,height=200)

          #===========FSECOND IMAGE=========

          img1=Image.open(r"D:\face_recognition\picture\d2.jpg")        # write r so automatically convert into in double slace
          img1=img1.resize((700,200),Image.Resampling.LANCZOS)
          self.photoimg1=ImageTk.PhotoImage(img1)  
          
          f_lbl=Label(self.root,image=self.photoimg1)
          f_lbl.place(x=700,y=0,width=700,height=200)
          
           #===========BACKGROUND IMAGE=========
          img3=Image.open(r"D:\face_recognition\picture\m10.jpg")        # write r so automatically convert into in double slace
          img3=img3.resize((1360,768),Image.Resampling.LANCZOS)
          self.photoimg3=ImageTk.PhotoImage(img3)                # variable name- photoimg

          bg_img=Label(self.root,image=self.photoimg3)
          bg_img.place(x=0,y=130,width=1360,height=768)

          title_lbl=Label(bg_img,text="STUDENT ATTENDANCE SYSTEM",font=("times new roman",20,"bold"),bg="white",fg="red")
          title_lbl.place(x=0,y=0,width=1360,height=25)

          main_frame=Frame(bg_img,bd=2,bg="white")
          main_frame.place(x=10,y=30,width=1330,height=640)
          
          
          # left label frame
          Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Attendeence Details",font=("times new roman",12,"bold"))
          Left_frame.place(x=10,y=10,width=720,height=580)

          img_left=Image.open(r"D:\face_recognition\picture\d3.jpg")        # write r so automatically convert into in double slace
          img_left=img_left.resize((720,130),Image.Resampling.LANCZOS)
          self.photoimg_left=ImageTk.PhotoImage(img_left)                # variable name- photoimg

          f_lbl=Label(Left_frame,image=self.photoimg_left)
          f_lbl.place(x=5,y=0,width=720,height=130)
          
          left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
          left_inside_frame.place(x=0,y=135,width=717,height=300)
          
          
          # lableand Entry
          
          #attendence id
          AttendenceID_label=Label(left_inside_frame,text="AttendenceId:",font=("times new roman",12,"bold"),bg="white")
          AttendenceID_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

          AttendenceID_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_id,font=("times new roman",12,"bold"))
          AttendenceID_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

           #Name
          name_label=Label(left_inside_frame,text="Name:",font=("times new roman",12,"bold"),bg="white")
          name_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)
          
          Atten_name=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_Name,font=("times new roman",12,"bold"))
          Atten_name.grid(row=0,column=3,padx=10,pady=5,sticky=W)
          
          #Department
          dep_label=Label(left_inside_frame,text="Department:",font=("times new roman",12,"bold"),bg="white")
          dep_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

          Atten_dep=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_Department,font=("times new roman",12,"bold"))
          Atten_dep.grid(row=1,column=1,padx=10,pady=5,sticky=W)
          
           #time
          time_label=Label(left_inside_frame,text="Time:",font=("times new roman",12,"bold"),bg="white")
          time_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

          Atten_time=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_Time,font=("times new roman",12,"bold"))
          Atten_time.grid(row=1,column=3,padx=10,pady=5,sticky=W)
          
           #date
          date_label=Label(left_inside_frame,text="Date:",font=("times new roman",12,"bold"),bg="white")
          date_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

          Atten_date=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_Date,font=("times new roman",12,"bold"))
          Atten_date.grid(row=2,column=1,padx=10,pady=5,sticky=W)
          
           #attendence 
          Attendencelabel=Label(left_inside_frame,text="Attendence status:",font=("times new roman",12,"bold"),bg="white")
          Attendencelabel.grid(row=2,column=2,padx=10,pady=5,sticky=W)

          self.atten_status=ttk.Combobox(left_inside_frame,width=18,textvariable=self.var_atten_Attendence,font=("times new roman",12,"bold"),state="readonly")
          self.atten_status["values"]=("Status","Present","Absent")
          self.atten_status.grid(row=2,column=3,padx=10,pady=8,sticky=W)
          self.atten_status.current(0)

           # button frames
          btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
          btn_frame.place(x=0,y=260,width=715,height=35)

          #save button
          Import_btn=Button(btn_frame,text="Import csv",command=self.import_csv,width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          Import_btn.grid(row=0,column=0)

           #update button
          Export_btn=Button(btn_frame,text="Export csv",command=self.export_csv,width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          Export_btn.grid(row=0,column=1)

           #delete button
          Update_btn=Button(btn_frame,text="Update",width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          Update_btn.grid(row=0,column=2)

         #reset button
          Reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          Reset_btn.grid(row=0,column=3)



          
          # right label frame
          Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Attendence Details",font=("times new roman",12,"bold"))
          Right_frame.place(x=740,y=10,width=580,height=600)

          table_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
          table_frame.place(x=5,y=5,width=573,height=450)
          
          # scroll bar
          Scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
          Scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
          
          self.AttendenceReportTable=ttk.Treeview(table_frame,column=("Id","Name","Department","Time","Date","Attendence"),xscrollcommand=Scroll_x.set,yscrollcommand=Scroll_y.set)
          
          Scroll_x.pack(side=BOTTOM,fill=X)
          Scroll_y.pack(side=RIGHT,fill=Y)
          
          Scroll_x.config(command=self.AttendenceReportTable.xview)
          Scroll_y.config(command=self.AttendenceReportTable.yview)
          
          self.AttendenceReportTable.heading("Id",text="Attendence ID")
          self.AttendenceReportTable.heading("Name",text="Name")
          self.AttendenceReportTable.heading("Department",text="Department")
          self.AttendenceReportTable.heading("Time",text="Time")
          self.AttendenceReportTable.heading("Date",text="Date")
          self.AttendenceReportTable.heading("Attendence",text="Attendence")
          
          self.AttendenceReportTable["show"]="headings"
          self.AttendenceReportTable.column("Id",width=100)
          self.AttendenceReportTable.column("Name",width=100)
          self.AttendenceReportTable.column("Department",width=100)
          self.AttendenceReportTable.column("Time",width=100)
          self.AttendenceReportTable.column("Date",width=100)
          self.AttendenceReportTable.column("Attendence",width=100)
          
          self.AttendenceReportTable.pack(fill=BOTH,expand=1)
          
          self.AttendenceReportTable.bind("<ButtonRelease>",self.get_cursor)
          
          #=========fatch data==
     def fetchData(self,rows):
          self.AttendenceReportTable.delete(*self.AttendenceReportTable.get_children())
          for i in rows:
               self.AttendenceReportTable.insert("",END,values=i)
               
       #import csv        
     def import_csv(self):
          global mydata
          mydata.clear()
          fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("ALL File","*.*")),parent=self.root)
          with open(fln) as myfile:
               csvread=csv.reader(myfile,delimiter=",")
               for i in csvread:
                    mydata.append(i)
               self.fetchData(mydata)  
     
     #export csv
     def export_csv(self):
           try:
              if len(mydata)<1:
                   messagebox.showerror("NO Data Found to export",parent=self.root)   
                   return False
              fln=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("ALL File","*.*")),parent=self.root)
              with open(fln,"w",newline="") as myfile:
                    exp_write=csv.writer(myfile,delimiter=",")
                    for i in mydata:
                         exp_write.writerow(i)
                         messagebox.showinfo("Data Export","Your Data Exported to"+os.path.basename(fln)+" successfully")
           except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
                
     def get_cursor(self,event=""):
          cursor_row=self.AttendenceReportTable.focus()
          content=self.AttendenceReportTable.item(cursor_row)
          rows=content['values']
          self.var_atten_id.set(rows[0])
          self.var_atten_Name.set(rows[1])
          self.var_atten_Department.set(rows[2])
          self.var_atten_Time.set(rows[3])
          self.var_atten_Date.set(rows[4])
          self.var_atten_Attendence.set(rows[5])
          
     def reset_data(self):
          self.var_atten_id.set("")
          self.var_atten_Name.set("")
          self.var_atten_Department.set("")
          self.var_atten_Time.set("")
          self.var_atten_Date.set("")
          self.var_atten_Attendence.set("")
          
          
          
          
if __name__ == "__main__":                   # calling main
        root=Tk()                                #calling root from toolkit
        obj=Attendence(root)              # obj of previes class 
        root.mainloop()                            # closint mainloop
                      