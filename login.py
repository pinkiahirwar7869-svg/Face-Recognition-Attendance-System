
from tkinter import*
from tkinter import ttk
import tkinter
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import os
import cv2
from main import Face_Recognition_System



def main():
     win=Tk()
     app=Login_Window(win)
     win.mainloop()
     

class Login_Window:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.title("Login System")  
          self.root.geometry("1360x768+0+0")       # set window geometry
          
          
        #   self.bg=ImageTk.PhotoImage(file=r"D:\face_recognition\picture\p1.jpg")
        #   lbl_bg=Label(self.root,image=self.bg)
        #   lbl_bg.place(x=0,y=0,relwidth=1,relheight=1)
        
          img=Image.open(r"picture\p1.jpg")        # write r so automatically convert into in double slace
          img=img.resize((1360,768),Image.Resampling.LANCZOS)
          self.photoimg=ImageTk.PhotoImage(img)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg)
          f_lbl.place(x=0,y=0,width=1360,height=768)

          
          frame=Frame(self.root,bg="black")
          frame.place(x=610,y=170,width=340,height=450)
          
          img1=Image.open(r"picture\p13.jpg")        # write r so automatically convert into in double slace
          img1=img1.resize((100,100),Image.Resampling.LANCZOS)
          self.photoimg1=ImageTk.PhotoImage(img1)                # variable name- photoimg

          f_lbl1=Label(image=self.photoimg1,bg="black",borderwidth=0)
          f_lbl1.place(x=730,y=175,width=100,height=100)
          
          get_str=Label(frame,text="Get Started",font=("times new roman",20,"bold"),fg="white",bg="black")
          get_str.place(x=95,y=100)

          username_label=Label(frame,text="Username",font=("times new roman",15,"bold"),fg="white",bg="black")
          username_label.place(x=70,y=155)
          
          self.textuser=ttk.Entry(frame,font=("times new roman",15,"bold"))
          self.textuser.place(x=40,y=180,width=270)
          
          password_label=Label(frame,text="Password",font=("times new roman",15,"bold"),fg="white",bg="black")
          password_label.place(x=70,y=225)
          
          self.textpass=ttk.Entry(frame,font=("times new roman",15,"bold"))
          self.textpass.place(x=40,y=250,width=270)
          
          #===========================ICON
          img2=Image.open(r"picture\p13.jpg")        # write r so automatically convert into in double slace
          img2=img2.resize((25,25),Image.Resampling.LANCZOS)
          self.photoimg2=ImageTk.PhotoImage(img2)                # variable name- photoimg

          f_lbl2=Label(image=self.photoimg2,bg="black",borderwidth=0)
          f_lbl2.place(x=650,y=323,width=25,height=25)
          
          
          img3=Image.open(r"picture\p15.png")        # write r so automatically convert into in double slace
          img3=img3.resize((25,25),Image.Resampling.LANCZOS)
          self.photoimg3=ImageTk.PhotoImage(img3)                # variable name- photoimg

          f_lbl3=Label(image=self.photoimg3,bg="black",borderwidth=0)
          f_lbl3.place(x=650,y=395,width=25,height=25)
          
          #Login button
          login_btn=Button(frame,command=self.login,text="Login",font=("times new roman",13,"bold"),bd=3,relief=RIDGE,bg="red",fg="white",activeforeground="white",activebackground="red")
          login_btn.place(x=110,y=300,width=120,height=35)

           #Register button
          register_btn=Button(frame,text="New User Register",command=self.register_window,borderwidth=0,font=("times new roman",12,"bold"),relief=RIDGE,bg="black",fg="white",activeforeground="white",activebackground="black")
          register_btn.place(x=15,y=350,width=160)
          
           #Forgate button
          forgate_btn=Button(frame,command=self.forgat_password_window,text="Forget Password",borderwidth=0,font=("times new roman",12,"bold"),relief=RIDGE,bg="black",fg="white",activeforeground="white",activebackground="black")
          forgate_btn.place(x=10,y=370,width=160)

     def register_window(self):
          self.new_window=Toplevel(self.root)
          self.app=Register_Window(self.new_window)

     # def login(self):
     #    if self.textuser.get()=="" or self.textpass.get()=="":
     #         messagebox.showerror("Eroor","All Feild Required")
     #    elif self.textuser.get()=="xyz" and self.textpass.get()=="abc":
     #          messagebox.showinfo("Success","Welcome to Attendence System")
     #    else:
     #         conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
     #         my_cursor=conn.cursor()
     #         my_cursor.execute("Select * from Register where Email=%s and Password=%s",(
                                                                                            
     #                                                                                      self.var_email.get(),
     #                                                                                      self.var_pass.get()
                                                
     #                                                                                   ))
     #         row=my_cursor.fetchone()
     #         if row==None:
     #              messagebox.showerror("Error","Invalid Username & Password")
     #         else:
     #              open_main=messagebox.askyesno("YesNo","Access only admin")
     #              if open_main>0:
     #                   self.new_window=Toplevel(self.new_window)
     #                   self.app=Face_Recognition_System(self.new_window)    #add project
     #              else:
     #                   if not open_main:
     #                        return
     #         conn.commit()
     #         conn.close()
     def login(self):
      if self.textuser.get()=="" or self.textpass.get()=="":
        messagebox.showerror("Error","All Fields Required")
      else:
        conn = mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
        my_cursor = conn.cursor()
        my_cursor.execute("Select * from Register where Email=%s and Password=%s",(
            self.textuser.get(),
            self.textpass.get()
        ))
        row = my_cursor.fetchone()
        if row == None:
            messagebox.showerror("Error","Invalid Username & Password")
        else:
            open_main = messagebox.askyesno("YesNo","Access only admin")
            if open_main > 0:
                self.new_window = Toplevel(self.root)
                self.app = Face_Recognition_System(self.new_window)
            else:
                return
        conn.commit()
        conn.close()
     #================================RESET PASSWORD====================
     def reset_password(self):
          if self.combo_security_q.get()=="Select":
               messagebox.showerror("Error","Select Security Question",parent=self.root2)
          elif self.txt_security.get()=="":
               messagebox.showerror("Error","Please Enter The Answer",parent=self.root2)
          elif self.txt_newpass.get()=="":
               messagebox.showerror("Error","Please enter the new password",parent=self.root2)
          else:
               conn = mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
               my_cursor = conn.cursor()
               query=("select * from Register where Email=%s and SecurityQ=%s and SecurityA=%s")
               value=(self.textuser.get(),self.combo_security_q.get(),self.txt_security.get())
               my_cursor.execute(query,value)
               row=my_cursor.fetchone()
               if row==None:
                    messagebox.showerror("Error","Please enter the correct Answer",parent=self.root2)
               else:
                    query=("update Register set Password=%s where Email=%s")
                    value = (self.txt_newpass.get(),self.textuser.get())
                    my_cursor.execute(query,value)
                    
               conn.commit()
               conn.close()
               messagebox.showinfo("Info","Your password has been reset SuccessFully, please login with new password",parent=self.root2)
               self.root2.destroy()

                 
       
     #===========================FORGATE PASSWORD==============
                  
     def forgat_password_window(self):
          if self.textuser.get()=="":
               messagebox.showerror("Error","Please inter the Email addressto reset password")
          else:
                 conn = mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
                 my_cursor = conn.cursor()
                 query=("select * from Register where Email=%s")
                 value=(self.textuser.get(),)
                 my_cursor.execute(query,value)
                 row=my_cursor.fetchone()
                 #print(row)
                 
                 if row==None:
                      messagebox.showerror("My Error","Please enter the valid username")
                 else:
                      conn.close()
                      self.root2=Toplevel()
                      self.root2.title("Forgate Password")
                      self.root2.geometry("340x450+610+170")
                      
                      
                      l=Label(self.root2,text="Forgate Password",font=("times new roman",20,"bold"),fg="red",bg="white")
                      l.place(x=0,y=0,relwidth=1)
                      
                      security_q=Label(self.root2,text="Select Security Question",font=("times new roman",15,"bold"),bg="white",fg="black")
                      security_q.place(x=50,y=80)
                      
                      self.combo_security_q=ttk.Combobox(self.root2,font=("times new roman",15,"bold"),state="Read Only")
                      self.combo_security_q["values"]=("Select","Your Birth Place","Your Pet Name","Your favorate Hero")
                      self.combo_security_q.current(0)
                      self.combo_security_q.place(x=50,y=110,width=250)
                      
                      security_a=Label(self.root2,text="Security Answer",font=("times new roman",15,"bold"),bg="white",fg="black")
                      security_a.place(x=50,y=150)
                      
                      self.txt_security=ttk.Entry(self.root2,font=("times new roman",15))
                      self.txt_security.place(x=50,y=180,width=250)
                      
                      new_password=Label(self.root2,text="New Password",font=("times new roman",15,"bold"),bg="white",fg="black")
                      new_password.place(x=50,y=220)
                      
                      self.txt_newpass=ttk.Entry(self.root2,font=("times new roman",15))
                      self.txt_newpass.place(x=50,y=250,width=250)
                      
                      btn=Button(self.root2,text="Reset",command=self.reset_password,font=("times new roman",15,"bold"),fg="white",bg="green")
                      btn.place(x=100,y=290)
                 
             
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
          b1=Button(frame,image=self.photoimg2,command=self.return_login,borderwidth=0,cursor="hand2")
          b1.place(x=370,y=420,width=200)
          
          
          #==============Function declaration
          
     def register_data(self):
          if self.var_fname.get()=="" or self.var_email.get()=="" or self.var_security_q.get()=="Select":
               messagebox.showerror("Error","All Fields Are Required",parent=self.root)
          elif self.var_pass.get()!=self.var_conf_pass.get():
               messagebox.showerror("Error","password & confirm password must be same",parent=self.root)
          elif self.var_check.get()==0:
               messagebox.showerror("Error","Please Agree our Term & condition",parent=self.root)
          else:
              conn=mysql.connector.connect(host="localhost",user="root",password="Wfxtrk@67gh",database="face_recognition")
              my_cursor=conn.cursor()
              query=("select * from Register where Email=%s")
              value=(self.var_email.get(),)
              my_cursor.execute(query,value)
              row=my_cursor.fetchone()
              if row!=None:
                   messagebox.showerror("Error","User Already Exit,please tyr another email",parent=self.root)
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
              messagebox.showinfo("Success","Register SuccessFully",parent=self.root)


     def return_login(self):
          self.root.destroy()
if __name__ == "__main__":                   # calling main
       main()                  # closint mainloop
                         