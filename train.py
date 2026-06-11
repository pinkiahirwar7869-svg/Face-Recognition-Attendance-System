from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import cv2
import os
import numpy as np

class Train:
     def __init__(self,root):                # define root 
          self.root=root                
          self.root.geometry("1360x768+0+0")       # set window geometry
          self.root.title("Face Recognition System")           # title name

          title_lbl=Label(self.root,text="Train Data Set",font=("times new roman",30,"bold"),bg="white",fg="red")
          title_lbl.place(x=0,y=0,width=1360,height=40)

          img_top=Image.open(r"picture\i2.jpg")        # write r so automatically convert into in double slace
          img_top=img_top.resize((1360,768),Image.Resampling.LANCZOS)
          self.photoimg_top=ImageTk.PhotoImage(img_top)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg_top)
          f_lbl.place(x=0,y=55,width=1360,height=384)

          #button-----------------------------------------------------------------

          b1_1=Button(self.root,text="TRAIN DATA",command=self.train_data,cursor="hand2",font=("times new roman",20,"bold"),bg="red",fg="black")
          b1_1.place(x=0,y=400,width=1360,height=60)

          img_bottom=Image.open(r"picture\i2.jpg")        # write r so automatically convert into in double slace
          img_bottom=img_bottom.resize((1360,768),Image.Resampling.LANCZOS)
          self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)                # variable name- photoimg

          f_lbl=Label(self.root,image=self.photoimg_bottom)
          f_lbl.place(x=0,y=450,width=1360,height=325)




     def train_data(self):
          data_dir = "Face_Picture"
          path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

          faces = []
          ids = []

          for image in path:

               img = Image.open(image).convert('L')
               imageNp = np.array(img, 'uint8')

               id = int(os.path.split(image)[1].split('.')[1])

               print("File =", image)
               print("ID =", id)

               faces.append(imageNp)
               ids.append(id)

               cv2.imshow("Training", imageNp)
               cv2.waitKey(1)

          # IMPORTANT: for loop ke BAAD
          ids = np.array(ids)

          print("Unique IDs =", np.unique(ids))
          print("Total Images =", len(faces))

          clf = cv2.face.LBPHFaceRecognizer_create()
          clf.train(faces, ids)
          clf.write("classifier.xml")

          cv2.destroyAllWindows()

          messagebox.showinfo(
               "Result",
               "Training data set completed!"
          )


           #============================= train data classifier and save

          clf=cv2.face.LBPHFaceRecognizer_create()
          clf.train(faces, ids)
          clf.write("classifier.xml")
          cv2.destroyAllWindows()
          messagebox.showinfo("Result","Training data set completed!")
           


if __name__ == "__main__":                   # calling main
        root=Tk()                                #calling root from toolkit
        obj=Train(root)              # obj of previes class 
        root.mainloop()                            # closint mainloop
                                           # closint mainloop
               