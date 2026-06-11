from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Student:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.geometry("1360x768+0+0")       # set window geometry
          self.root.title("Face Recognition System")           # title name

          #============VARIABLE=============
          self.var_Department=StringVar()
          self.var_Course=StringVar()
          self.var_Year=StringVar()
          self.var_sem=StringVar()
          self.var_stu_id=StringVar()
          self.var_Name=StringVar()
          self.var_Email=StringVar()
          self.var_Div=StringVar()
          self.var_Dob=StringVar()
          self.var_Gender=StringVar()
          self.var_Phone=StringVar()
          self.var_Address=StringVar()
          self.var_Teacher=StringVar()
         


          #===========FIRST IMAGE=========

          img=Image.open(r"D:\face_recognition\picture\d1.jpg")        # write r so automatically convert into in double slace
          img=img.resize((500,130),Image.Resampling.LANCZOS)
          self.photoimg=ImageTk.PhotoImage(img)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg)
          f_lbl.place(x=0,y=0,width=500,height=130)

          #===========FSECOND IMAGE=========

          img1=Image.open(r"D:\face_recognition\picture\d2.jpg")        # write r so automatically convert into in double slace
          img1=img1.resize((500,130),Image.Resampling.LANCZOS)
          self.photoimg1=ImageTk.PhotoImage(img1)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg1)
          f_lbl.place(x=500,y=0,width=500,height=130)

          #===========THERD IMAGE=========

          img2=Image.open(r"D:\face_recognition\picture\d3.jpg")        # write r so automatically convert into in double slace
          img2=img2.resize((500,130),Image.Resampling.LANCZOS)
          self.photoimg2=ImageTk.PhotoImage(img2)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg2)
          f_lbl.place(x=1000,y=0,width=500,height=130)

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
          Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
          Left_frame.place(x=10,y=7,width=720,height=580)

          img_left=Image.open(r"D:\face_recognition\picture\d3.jpg")        # write r so automatically convert into in double slace
          img_left=img_left.resize((720,100),Image.Resampling.LANCZOS)
          self.photoimg_left=ImageTk.PhotoImage(img_left)                # variable name- photoimg

          f_lbl=Label(Left_frame,image=self.photoimg_left)
          f_lbl.place(x=5,y=0,width=720,height=100)

          # current  course detail
          cuurent_course_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="Current Course Details",font=("times new roman",12,"bold"))
          cuurent_course_frame.place(x=5,y=100,width=710,height=105)

          # Department
          Department_label=Label(cuurent_course_frame,text="Department",font=("times new roman",12,"bold"),bg="white")
          Department_label.grid(row=0,column=0,padx=10)

          Department_combo=ttk.Combobox(cuurent_course_frame,textvariable=self.var_Department,font=("times new roman",12,"bold"),state="Read Only",width=20)
          Department_combo["values"]=("Select Department","Computer Science","IT","IOT","Civil")
          Department_combo.current(0)
          Department_combo.grid(row=0,column=1,padx=2,pady=10)


          # Course
          course_label=Label(cuurent_course_frame,text="Course",font=("times new roman",12,"bold"),bg="white")
          course_label.grid(row=0,column=2,padx=10,sticky=W)

          course_combo=ttk.Combobox(cuurent_course_frame,textvariable=self.var_Course,font=("times new roman",12,"bold"),state="Read Only",width=20)
          course_combo["values"]=("Select Course","BE","B.SC","B.TECH","BA")
          course_combo.current(0)
          course_combo.grid(row=0,column=3,padx=2,pady=10,sticky=W)

           # Year
          year_label=Label(cuurent_course_frame,text="Year",font=("times new roman",12,"bold"),bg="white")
          year_label.grid(row=1,column=0,padx=10,sticky=W)

          year_combo=ttk.Combobox(cuurent_course_frame,textvariable=self.var_Year,font=("times new roman",12,"bold"),state="Read Only",width=20)
          year_combo["values"]=("Select Year","2025","2026","2027","2028")
          year_combo.current(0)
          year_combo.grid(row=1,column=1,padx=2,pady=10,sticky=W)

          # Semester
          semester_label=Label(cuurent_course_frame,text="Semester",font=("times new roman",12,"bold"),bg="white")
          semester_label.grid(row=1,column=2,padx=10,sticky=W)

          semester_combo=ttk.Combobox(cuurent_course_frame,textvariable=self.var_sem,font=("times new roman",12,"bold"),state="Read Only",width=20)
          semester_combo["values"]=("Select Semester","sem-1","sem-2","sem-3","sem-4","sem-5","sem-6","sem-7","sem-8")
          semester_combo.current(0)
          semester_combo.grid(row=1,column=3,padx=2,pady=10,sticky=W)

          # class student details
          class_student_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="Class Student Details",font=("times new roman",12,"bold"))
          class_student_frame.place(x=5,y=210,width=710,height=400)

          # Student ID
          studentID_label=Label(class_student_frame,text="stu_Id:",font=("times new roman",12,"bold"),bg="white")
          studentID_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

          studentID_entry=ttk.Entry(class_student_frame,textvariable=self.var_stu_id,width=20,font=("times new roman",12,"bold"))
          studentID_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

          # Student name
          studentName_label=Label(class_student_frame,text="Name:",font=("times new roman",12,"bold"),bg="white")
          studentName_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

          studentName_entry=ttk.Entry(class_student_frame,textvariable=self.var_Name,width=20,font=("times new roman",12,"bold"))
          studentName_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

       

        
           # class division
          class_div_label=Label(class_student_frame,text="Division:",font=("times new roman",12,"bold"),bg="white")
          class_div_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

          class_div_combo=ttk.Combobox(class_student_frame,textvariable=self.var_Div,font=("times new roman",12,"bold"),state="Read Only",width=16)
          class_div_combo["values"]=("A","B","C")
          class_div_combo.current(0)
          class_div_combo.grid(row=2,column=1,padx=10,pady=5,sticky=W)

          #    # GENDER
          gender_label=Label(class_student_frame,text="Gender:",font=("times new roman",12,"bold"),bg="white")
          gender_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

          gender_combo=ttk.Combobox(class_student_frame,textvariable=self.var_Gender,font=("times new roman",12,"bold"),state="Read Only",width=16)
          gender_combo["values"]=("Male","Female","other")
          gender_combo.current(0)
          gender_combo.grid(row=3,column=1,padx=10,pady=5,sticky=W)
        

          # date of birth
          dob_label=Label(class_student_frame,text="Dob:",font=("times new roman",12,"bold"),bg="white")
          dob_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

          dob_entry=ttk.Entry(class_student_frame,textvariable=self.var_Dob,width=20,font=("times new roman",12,"bold"))
          dob_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

           # email
          email_label=Label(class_student_frame,text="Email:",font=("times new roman",12,"bold"),bg="white")
          email_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

          email_entry=ttk.Entry(class_student_frame,textvariable=self.var_Email,width=20,font=("times new roman",12,"bold"))
          email_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

          # phone number
          phone_label=Label(class_student_frame,text="Phone:",font=("times new roman",12,"bold"),bg="white")
          phone_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

          phone_entry=ttk.Entry(class_student_frame,textvariable=self.var_Phone,width=20,font=("times new roman",12,"bold"))
          phone_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

          # address
          address_label=Label(class_student_frame,text="Address:",font=("times new roman",12,"bold"),bg="white")
          address_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

          address_entry=ttk.Entry(class_student_frame,textvariable=self.var_Address,width=20,font=("times new roman",12,"bold"))
          address_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

          # teacher name
          teacher_label=Label(class_student_frame,text="TeacherName:",font=("times new roman",12,"bold"),bg="white")
          teacher_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

          teacher_entry=ttk.Entry(class_student_frame,textvariable=self.var_Teacher,width=20,font=("times new roman",12,"bold"))
          teacher_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

          # radio button
          self.var_radio1=StringVar()
          radiobutton1=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="take photo sample",value="yes")
          radiobutton1.grid(row=6,column=0)

          
          radiobutton2=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="no photo sample",value="no")
          radiobutton2.grid(row=6,column=1)

          # button frames
          btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
          btn_frame.place(x=0,y=200,width=710,height=35)

          #save button
          save_btn=Button(btn_frame,text="Save",command=self.add_data,width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          save_btn.grid(row=0,column=0)

           #update button
          update_btn=Button(btn_frame,command=self.update_data,text="Update",width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          update_btn.grid(row=0,column=1)

           #delete button
          delete_btn=Button(btn_frame,command=self.delete_data,text="Delete",width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          delete_btn.grid(row=0,column=2)

         #reset button
          reset_btn=Button(btn_frame,command=self.reset_data,text="Reset",width="17",font=("times new roman",13,"bold"),bg="blue",fg="white")
          reset_btn.grid(row=0,column=3)

           # button frames2
          btn_frame1=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
          btn_frame1.place(x=0,y=235,width=710,height=35)


         #take_photo button
          take_photo_btn=Button(btn_frame1,command=self.genrate_dataset,text="take photo",width="35",font=("times new roman",13,"bold"),bg="blue",fg="white")
          take_photo_btn.grid(row=0,column=0)

         #update_photo button
          update_photo_btn=Button(btn_frame1,text="Update photo",width="35",font=("times new roman",13,"bold"),bg="blue",fg="white")
          update_photo_btn.grid(row=0,column=1)

       

          # right label frame
          Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
          Right_frame.place(x=740,y=10,width=725,height=580)

          img_right=Image.open(r"D:\face_recognition\picture\d4.jpg")        # write r so automatically convert into in double slace
          img_right=img_right.resize((725,100),Image.Resampling.LANCZOS)
          self.photoimg_right=ImageTk.PhotoImage(img_right)                # variable name- photoimg

          f_lbl=Label(Right_frame,image=self.photoimg_right)
          f_lbl.place(x=5,y=0,width=725,height=100)

          #============SEARCH SYSTEM=================

          search_frame=LabelFrame(Right_frame,bd=2,bg="white",relief=RIDGE,text="Search System",font=("times new roman",12,"bold"))
          search_frame.place(x=5,y=100,width=710,height=70)

          search_label=Label(search_frame,text="search by",font=("times new roman",12,"bold"),bg="red",fg="white")
          search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

          search_combo=ttk.Combobox(search_frame,font=("times new roman",12,"bold"),state="Read Only",width=12)
          search_combo["values"]=("Select","stu_id","Phone")
          search_combo.current(0)
          search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

          search_entry=ttk.Entry(search_frame,width=12,font=("times new roman",12,"bold"))
          search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)


         #search_photo button
          search_photo_btn=Button(search_frame,text="Search",width="11",font=("times new roman",12,"bold"),bg="blue",fg="white")
          search_photo_btn.grid(row=0,column=3,padx=4)
         #showAll_photo button
          showAll_photo_btn=Button(search_frame,text="ShowAll",width="11",font=("times new roman",12,"bold"),bg="blue",fg="white")
          showAll_photo_btn.grid(row=0,column=4,padx=4)

          #table frame
          table_frame=Frame(Right_frame,bd=2,bg="white",relief=RIDGE)
          table_frame.place(x=5,y=170,width=710,height=200)

          # scroll bar
          scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
          scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

          self.student_table=ttk.Treeview(table_frame,columns=("Department","Course","Year","Semester","stu_id","Name","Division","Gender","Dob","Email","Phone","Address","Teacher","photoSample"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
          scroll_x.pack(side=BOTTOM,fill=X)
          scroll_y.pack(side=LEFT,fill=Y)
          scroll_x.config(command=self.student_table.xview)
          scroll_y.config(command=self.student_table.yview)

          self.student_table.heading("Department",text="Department")
          self.student_table.heading("Course",text="Course")
          self.student_table.heading("Year",text="Year")
          self.student_table.heading("Semester",text="Semester")
          self.student_table.heading("stu_id",text="stu_id")
          self.student_table.heading("Name",text="Name")
          self.student_table.heading("Division",text="Division")
          self.student_table.heading("Gender",text="Gender")
          self.student_table.heading("Dob",text="Dob")
          self.student_table.heading("Email",text="Email")
          self.student_table.heading("Phone",text="Phone")
          self.student_table.heading("Address",text="Address")
          self.student_table.heading("Teacher",text="Teacher")
          self.student_table.heading("photoSample",text="photoSample")
          self.student_table["show"]="headings"


          self.student_table.column("Department",width=100)
          self.student_table.column("Course",width=100)
          self.student_table.column("Year",width=70)
          self.student_table.column("Semester",width=70)
          self.student_table.column("stu_id",width=100)
          self.student_table.column("Name",width=100)
          self.student_table.column("Division",width=100)
          self.student_table.column("Gender",width=100)
          self.student_table.column("Dob",width=100)
          self.student_table.column("Email",width=100)
          self.student_table.column("Phone",width=100)
          self.student_table.column("Address",width=100)
          self.student_table.column("Teacher",width=100)
          self.student_table.column("photoSample",width=150)

          self.student_table.pack(fill=BOTH,expand=1)
          self.student_table.bind("<ButtonRelease>",self.get_cursor)
          self.fetch_data()

          #========================FUNCTION DECLARATION=================
     def add_data(self):
          if self.var_Department.get()=="select Department" or self.var_Name.get()=="" or self.var_stu_id.get()=="":
               messagebox.showerror("Error","All fields required",parent=self.root)
          else:
               try:
                    conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
                    my_cursor=conn.cursor()
                    my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(

                                                                                           self.var_Department.get(),
                                                                                           self.var_Course.get(),
                                                                                           self.var_Year.get(),
                                                                                           self.var_sem.get(),
                                                                                           self.var_stu_id.get(),
                                                                                           self.var_Name.get(),
                                                                                           self.var_Div.get(),
                                                                                           self.var_Gender.get(),
                                                                                           self.var_Dob.get(),
                                                                                           self.var_Email.get(),
                                                                                           self.var_Phone.get(),
                                                                                           self.var_Address.get(),
                                                                                           self.var_Teacher.get(),
                                                                                           self.var_radio1.get()
                                                                                      ))    
                    conn.commit()
                    self.fetch_data()
                    conn.close()  
                    messagebox.showinfo("success","student details has been addedd successfully",parent=self.root)      
               except Exception as es:
                    messagebox.showerror("error",f"Due to :{str(es)}",parent=self.root)

     #======================fetch database================
     def fetch_data(self):
          conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
          my_cursor=conn.cursor()
          my_cursor.execute("select * from student")
          data=my_cursor.fetchall()

          if len(data)!=0:
               self.student_table.delete(*self.student_table.get_children())
               for i in data:
                    self.student_table.insert("",END,values=i)
               conn.commit()
          conn.close()     

     #======================CURSOR FUNCTION================
     def get_cursor(self,event=""):
          cursor_focus=self.student_table.focus()
          content=self.student_table.item(cursor_focus)
          data=content["values"]

          self.var_Department.set(data[0])
          self.var_Course.set(data[1])
          self.var_Year.set(data[2])
          self.var_sem.set(data[3])
          self.var_stu_id.set(data[4])
          self.var_Name.set(data[5])
          self.var_Div.set(data[7])
          self.var_Gender.set(data[9])      
          self.var_Dob.set(data[8])
          self.var_Email.set(data[6])
          self.var_Phone.set(data[10])      
          self.var_Address.set(data[11])    
          self.var_Teacher.set(data[12])   
          self.var_radio1.set(data[13])         

          #=================update function=============
     def update_data(self):   
      if self.var_Department.get()=="select Department" or self.var_Name.get()=="" or self.var_stu_id.get()=="":
        messagebox.showerror("Error","All fields required",parent=self.root)  
      else:
        try:
            Update = messagebox.askyesno("Update","Do You Want TO Update Student Detail",parent=self.root)
            if Update:
                conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
                my_cursor=conn.cursor()
                my_cursor.execute("""
                    UPDATE student 
                    SET Department=%s, Course=%s, Year=%s, Semester=%s, Name=%s, Division=%s, Gender=%s, Dob=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, photoSample=%s 
                    WHERE stu_id=%s
                """, (
                    self.var_Department.get(),
                    self.var_Course.get(),
                    self.var_Year.get(),
                    self.var_sem.get(),
                    self.var_Name.get(),
                    self.var_Div.get(),
                    self.var_Gender.get(),
                    self.var_Dob.get(),
                    self.var_Email.get(),
                    self.var_Phone.get(),
                    self.var_Address.get(),
                    self.var_Teacher.get(),
                    self.var_radio1.get(),
                    self.var_stu_id.get()
                ))
            else:
                if not Update:
                 return
            messagebox.showinfo("Success","Student details successfully updated",parent=self.root)
            conn.commit()
            self.fetch_data()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error",f"Due To: {str(es)}",parent=self.root)

            #========================delete & reset function====================
     def delete_data(self):
         if self.var_stu_id.get()=="":
             messagebox.showerror("Error","Student id must be required",parent=self.root)
         else:
             try:
                 delete=messagebox.askyesno("Student delete page","Do You Want TO Delete Student Detail",parent=self.root)
                 if delete>0:
                     conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
                     my_cursor=conn.cursor()
                     sql="delete from student where stu_id=%s"
                     val=(self.var_stu_id.get(),)
                     my_cursor.execute(sql,val)
                 else:
                     if not delete:
                         return
                     
                 conn.commit()
                 self.fetch_data()
                 conn.close()  
                 messagebox.showinfo("Delete","Successfully delete student details",parent=self.root)
             except Exception as es:
               messagebox.showerror("Error",f"Due To: {str(es)}",parent=self.root)


    #=============reset===
     def reset_data(self):
          self.var_Department.set("Select Department"), 
          self.var_Course.set("Select Course"),
          self.var_Year.set("Select Year"),
          self.var_sem.set("Select semester"),
          self.var_stu_id.set(""),
          self.var_Name.set(""),
          self.var_Email.set(""),
          self.var_Div.set("Select Division"),
          self.var_Dob.set(""),
          self.var_Gender.set("Male"),
          self.var_Phone.set(""),
          self.var_Address.set(""),
          self.var_Teacher.set(""),
          self.var_radio1.set("")      
          
              #=============genrate data set or take photo samples=========
     def genrate_dataset(self):
          if self.var_Department.get()=="select Department" or self.var_Name.get()=="" or self.var_stu_id.get()=="":
           messagebox.showerror("Error","All fields are required",parent=self.root)  
          else:
              try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
                my_cursor=conn.cursor()
                my_cursor.execute("select * from student")
                myresult=my_cursor.fetchall()
                Id=0
                for x in myresult:
                    Id+=1
                my_cursor.execute("""
                    UPDATE student 
                    SET Department=%s, Course=%s, Year=%s, Semester=%s, Name=%s, Division=%s, Gender=%s, Dob=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, photoSample=%s 
                    WHERE stu_id=%s
                """, (
                    self.var_Department.get(),
                    self.var_Course.get(),
                    self.var_Year.get(),
                    self.var_sem.get(),
                    self.var_Div.get(),
                    self.var_Name.get(),
                    self.var_Gender.get(),
                    self.var_Dob.get(),
                    self.var_Email.get(),
                    self.var_Phone.get(),
                    self.var_Address.get(),
                    self.var_Teacher.get(),
                    self.var_radio1.get(),
                    self.var_stu_id.get()
                ))    
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()

                #==============load predefind data on face frontals from [encv] 
                face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                
                def face_cropped(img):
                    if img is None:
                      return None

                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,5)  #scalling factor=1.3, minimum neighbour=5     
                    
                    for(x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                    return None
                    
                cap=cv2.VideoCapture(0)
                if not cap.isOpened():
                  messagebox.showerror("Error", "Camera not accessible", parent=self.root)
                  return

                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if not ret:
                      continue  # skip this frame if camera failed

                    if face_cropped(my_frame) is not None:
                        img_id+=1
                        face=cv2.resize(face_cropped(my_frame),(450,450))
                        face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                        file_name_path = os.path.join(r"D:\face_recognition\Face_Picture", f"Face_Picture.{Id}.{img_id}.jpg")
                        cv2.imwrite(file_name_path,face)
                        cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                        cv2.imshow("crooped face",face)

                    if cv2.waitKey(1)==13 or int(img_id)==5:    # automatic delete window
                        break
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result","Genating data sets completed!!!")
              except Exception as es:
                messagebox.showerror("Error",f"Due To: {str(es)}",parent=self.root)
  




if __name__ == "__main__":                   # calling main
     root=Tk()                                #calling root from toolkit
     obj=Student(root)              # obj of previes class 
     root.mainloop()                            # closint mainloop
               