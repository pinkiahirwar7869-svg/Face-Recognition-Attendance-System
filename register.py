
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector


class Register_Window:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.title("Register Page")  
          self.root.geometry("1360x768+0+0") 
          
          #==========Variables
          self.var_fname=StringVar()
          self.var_last_name=StringVar()
          self.var_contact=StringVar()
          self.var_email=StringVar()
          self.var_security_q=StringVar()
          self.var_security_a=StringVar()
          self.var_pass=StringVar()
          self.var_conf_pass=StringVar()
          
          
        #=======bg image
          img=Image.open(r"picture\bg3.jpg")        # write r so automatically convert into in double slace
          img=img.resize((1360,760),Image.Resampling.LANCZOS)
          self.photoimg=ImageTk.PhotoImage(img)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg)
          f_lbl.place(x=0,y=0,width=1360,height=768)
          
        #==============left-image
          left_img=Image.open(r"picture\bg7.jpg")        # write r so automatically convert into in double slace
          left_img=left_img.resize((470,550),Image.Resampling.LANCZOS)
          self.left_photoimg=ImageTk.PhotoImage(left_img)                # variable name- photoimg

          left_lbl=Label(self.root,image=self.left_photoimg)
          left_lbl.place(x=50,y=100,width=470,height=550)
          
       #=============frame
          frame=Frame(self.root,bg="white")
          frame.place(x=520,y=100,width=800,height=550)
          
          register_lbl=Label(frame,text="Register Here",font=("times new roman",20,"bold"),fg="darkgreen",bg="white")
          register_lbl.place(x=20,y=20)
          
          #==================label & entry
          #----------------row 1
          fname=Label(frame,text="First Name",font=("times new roman",20,"bold"),bg="white")
          fname.place(x=50,y=100)
          
          fname_entry=ttk.Entry(frame,textvariable=self.var_fname,font=("times new roman",15,"bold"))
          fname_entry.place(x=55,y=130,width=250)
          
          last_name=Label(frame,text="Last Name",font=("times new roman",15,"bold"),bg="white",fg="black")
          last_name.place(x=370,y=100)
          
          self.txt_lname=ttk.Entry(frame,textvariable=self.var_last_name,font=("times new roman",15,"bold"))
          self.txt_lname.place(x=370,y=130,width=250)
          
           #----------------row 2
          contact=Label(frame,text="Contact",font=("times new roman",15,"bold"),bg="white",fg="black")
          contact.place(x=50,y=170)
          
          self.txt_contact=ttk.Entry(frame,textvariable=self.var_contact,font=("times new roman",15,"bold"))
          self.txt_contact.place(x=50,y=200,width=250)
          
          email=Label(frame,text="Email",font=("times new roman",15,"bold"),bg="white",fg="black")
          email.place(x=370,y=170)
          
          self.txt_email=ttk.Entry(frame,textvariable=self.var_email,font=("times new roman",15,"bold"))
          self.txt_email.place(x=370,y=200,width=250)
          
           #----------------row 3
          security_q=Label(frame,text="Select Security Question",font=("times new roman",15,"bold"),bg="white",fg="black")
          security_q.place(x=50,y=240)
          
          self.combo_security_q=ttk.Combobox(frame,textvariable=self.var_security_q,font=("times new roman",15,"bold"),state="Read Only")
          self.combo_security_q["values"]=("Select","Your Birth Place","Your Pet Name","Your favorate Hero")
          self.combo_security_q.current(0)
          self.combo_security_q.place(x=50,y=270,width=250)
          
          security_a=Label(frame,text="Security Answer",font=("times new roman",15,"bold"),bg="white",fg="black")
          security_a.place(x=370,y=240)
          
          self.txt_security=ttk.Entry(frame,textvariable=self.var_security_a,font=("times new roman",15))
          self.txt_security.place(x=370,y=270,width=250)
          
           #----------------row 4
          pswd=Label(frame,text="Password",font=("times new roman",15,"bold"),bg="white",fg="black")
          pswd.place(x=50,y=310)
          
          self.txt_pswd=ttk.Entry(frame,textvariable=self.var_pass,font=("times new roman",15,"bold"))
          self.txt_pswd.place(x=50,y=340,width=250)
         
          confirm_pswd=Label(frame,text="Confirm Password",font=("times new roman",15,"bold"),bg="white",fg="black")
          confirm_pswd.place(x=370,y=310)
          
          self.txt_confirm_pswd=ttk.Entry(frame,textvariable=self.var_conf_pass,font=("times new roman",15,"bold"))
          self.txt_confirm_pswd.place(x=370,y=340,width=250)
          
          #=============Checkbutton
          self.var_check=IntVar()
          self.checkbtn=Checkbutton(frame,variable=self.var_check,text="I Agree The Term & Condition",font=("times new roman",12,"bold"),onvalue=1,offvalue=0)
          self.checkbtn.place(x=50,y=380)
         
         #========button
          img1=Image.open(r"picture/r1.png")        # write r so automatically convert into in double slace
          img1=img1.resize((200,50),Image.Resampling.LANCZOS)
          self.photoimg1=ImageTk.PhotoImage(img1)                # variable name- photoimg
          b1=Button(frame,image=self.photoimg1,command=self.register_data,borderwidth=0,cursor="hand2")
          b1.place(x=40,y=420,width=200)
          
          img2=Image.open(r"picture/l1.jpg")        # write r so automatically convert into in double slace
          img2=img2.resize((200,50),Image.Resampling.LANCZOS)
          self.photoimg2=ImageTk.PhotoImage(img2)                # variable name- photoimg
          b1=Button(frame,image=self.photoimg2,borderwidth=0,cursor="hand2")
          b1.place(x=370,y=420,width=200)
          
          
          #==============Function declaration
          
     def register_data(self):
          if self.var_fname.get()=="" or self.var_email.get()=="" or self.var_security_q.get()=="Select":
               messagebox.showerror("Error","All Fields Are Required")
          elif self.var_pass.get()!=self.var_conf_pass.get():
               messagebox.showerror("Error","password & confirm password must be same")
          elif self.var_check.get()==0:
               messagebox.showerror("Error","Please Agree our Term & condition")
          else:
              conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
              my_cursor=conn.cursor()
              query=("select * from Register where Email=%s")
              value=(self.var_email.get(),)
              my_cursor.execute(query,value)
              row=my_cursor.fetchone()
              if row!=None:
                   messagebox.showerror("Error","User Already Exit,please tyr another email")
              else:
                   my_cursor.execute("insert into Register values(%s,%s,%s,%s,%s,%s,%s)",(
                                                                                          self.var_fname.get(),
                                                                                          self.var_last_name.get(),
                                                                                          self.var_contact.get(),
                                                                                          self.var_email.get(),
                                                                                          self.var_security_q.get(),
                                                                                          self.var_security_a.get(),
                                                                                          self.var_pass.get()
                                                                                         ))
              conn.commit()
              conn.close()
              messagebox.showinfo("Success","Register SuccessFully")
              
          
          
          
          

          
          
if __name__ == "__main__":                   # calling main
        root=Tk()                                #calling root from toolkit
        obj=Register_Window(root)              # obj of previes class 
        root.mainloop()                            # closint mainloop
                                           # closint mainloop
                         