#!/usr/bin/env python
 
# -*- coding: utf-8 -*-

from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import tkinter as tk
from PIL import Image, ImageTk
import Backend
from tkinter.messagebox import showinfo
import sqlite3

font_title =("B nazanin", 35)

count = 0
z=0


class tkinterApp(tk.Tk):
     
    # __init__ function for class tkinterApp
    def __init__(self, *args, **kwargs):
         
        # __init__ function for class Tk
        tk.Tk.__init__(self, *args, **kwargs)
         
        # creating a container
        container = tk.Frame(self) 
        container.pack(side = "top", fill = "both", expand = True)
  
        container.grid_rowconfigure(0, weight = 1)
        container.grid_columnconfigure(0, weight = 1)
  
        # initializing frames to an empty array
        self.frames = {} 
  
        # iterating through a tuple consisting
        # of the different page layouts
        for F in (StartPage, student, management, teacher,lesson,edit_student,course):
  
            frame = F(container, self)
  
            # initializing frame of that object from
            # startpage, student, management respectively with
            # for loop
            self.frames[F] = frame
  
            frame.grid(row = 0, column = 0, sticky ="nsew")
  
        self.show_frame(StartPage)
        
        self.configure(bg='blue')
    # to display the current frame passed as
    # parameter
    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()
    
  
# first window frame startpage
  
class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        self.image = ImageTk.PhotoImage(Image.open('mft3.png'))
        self.label = Label(self, image=self.image)
        self.label.grid(row = 0, column = 1)
        
        self.image1 = ImageTk.PhotoImage(Image.open('mft2.jpg'))
        self.label1 = Label(self, image=self.image1)
        self.label1.grid()
        
        
        photo = PhotoImage(file = r"mft4.png")
        Button(self, text = 'Click Me !', image = photo).grid(row = 1, column = 1)
         
        #label of frame Layout 2
        #label = ttk.Label(self, text ="لطفا وارد شويد", font = font_title)
        #label.grid( row = 0, column =1,padx = 10, pady = 10)
        
        def clear():
            user_name.delete(0,END)
            password.delete(0,END)
        
        labelframe = LabelFrame(self, text="لطفا وارد شويد",labelanchor="ne")
        labelframe.grid(row = 1, column = 1,padx=0,pady=0)
        #MFT
        self.image = ImageTk.PhotoImage(Image.open('mft2.png'))
        self.label = Label(labelframe, image=self.image)
        self.label.grid(row = 0, column = 1)
 

        def login():

            uname=user_name.get()
            pwd=password.get()
            #applying empty validation
            if uname=='' or pwd=='':
                messagebox.showinfo("ناقص بودن اطلاعات","نام کاربري يا کلمه عبور وارد نشده است")
                
            elif uname=="admin" and pwd=="mft":
                controller.show_frame(management)
                
            else:
                messagebox.showinfo("اشتباه بودن اطلاعات","نام کاربري يا کلمه عبور اشتباه وارد شده است")
            clear()
        
        lbl1=Label(labelframe,text="ورود به سامانه جهت پرسنل دانشگاه")
        lbl1.grid(row=1,column=1,sticky='e')
        lbl1.config(font=('Tahoma',8),fg='red',justify='right')
      

        lbl_user_name=Label(labelframe,text=":نام کاربري")
        lbl_password=Label(labelframe,text=":رمز عبور")

        lbl_user_name.grid(row=3,column=2,sticky='e')
        lbl_password.grid(row=4,column=2,sticky='e')


        lbl_user_name.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_password.config(font=('Tahoma',8),fg='blue',justify='right')

  
        user_name= Entry(labelframe,width=35)
        user_name.config(font=('Tahoma',8))
        user_name.grid(row=3,column=1,sticky=W)

        password= Entry(labelframe,width=35,show="*")
        password.config(font=('Tahoma',8))
        password.grid(row=4,column=1,sticky=W)
        
        button2 = ttk.Button(labelframe, text ="ورود",command= login)
        button2.grid(row = 5, column = 1, padx = 10, pady = 10)
          

        separator = ttk.Separator(labelframe, orient='horizontal')
        separator.grid(row = 6, column = 1, sticky="ew")

        #Student
        self.image2 = ImageTk.PhotoImage(Image.open('student.png'))
        self.label2 = Label(labelframe, image=self.image2)
        self.label2.grid(row = 7, column = 1)

        lbl2=Label(labelframe,text="ورود به سامانه جهت استفاده دانشجويان")
        lbl2.grid(row=8,column=1,sticky='e')
        lbl2.config(font=('Tahoma',8),fg='red',justify='right')
      

        lbl_user_name2=Label(labelframe,text=":نام کاربري")
        lbl_password2=Label(labelframe,text=":رمز عبور")

        lbl_user_name2.grid(row=9,column=2,sticky='e')
        lbl_password2.grid(row=10,column=2,sticky='e')


        lbl_user_name2.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_password2.config(font=('Tahoma',8),fg='blue',justify='right')

  
        user_name2 = Entry(labelframe,width=35)
        user_name2.config(font=('Tahoma',8))
        user_name2.grid(row=9,column=1,sticky=W)

        password2 = Entry(labelframe,width=35,show="*")
        password2.config(font=('Tahoma',8))
        password2.grid(row=10,column=1,sticky=W)
        
                       
        ## button to show frame 2 with text layout2
        button3 = ttk.Button(labelframe, text ="ورود",
        command = lambda : controller.show_frame(management))
     
        # putting the button in its place by
        # using grid
        button3.grid(row = 11, column = 1, padx = 10, pady = 10)

       
        ## button to show Register Page

        btn_register = Button(labelframe, text ="ثبت نام",command = lambda : controller.show_frame(student) ,relief=FLAT,font=('Tahoma',8),fg='#D0312D',justify='right')
        btn_register.grid(row = 12, column = 1, padx = 10, pady = 10)

        ## button to show Forgot Page
        btn_forgot = Button(labelframe, text ="رمز خورا فراموش کرده ايد؟",command = lambda : controller.show_frame(management),relief=FLAT,font=('Tahoma',8),fg='#D0312D',justify='right')
        btn_forgot.grid(row =13, column = 1, padx = 10, pady = 10)

  
# student window
class student(tk.Frame):
     
    def __init__(self, parent, controller):
         
        tk.Frame.__init__(self, parent)
        self.image = ImageTk.PhotoImage(Image.open('mft3.png'))
        self.label = Label(self, image=self.image)
        self.label.grid(row = 0, column = 1)
        
        self.image1 = ImageTk.PhotoImage(Image.open('mft2.jpg'))
        self.label1 = Label(self, image=self.image1)
        self.label1.grid()

        def clear():
            en_name.delete(0,END)
            en_family.delete(0,END)
            en_father.delete(0,END)
            en_national_code.delete(0,END)
            en_mobile.delete(0,END)
            en_mail.delete(0,END)
            en_user.delete(0,END)
            en_pass.delete(0,END)
        
        photo = PhotoImage(file = r"mft4.png")
        Button(self, text = 'Click Me !', image = photo).grid(row = 1, column = 1)
         
        def add_entry():
            Backend.insert_student(en_name.get(),en_family.get(),en_father.get(),
                 gender.get(),day.get(),month.get(),year.get(),en_national_code.get(),en_mobile.get(),en_mail.get(),en_user.get(),en_pass.get())
            clear()

        labelframe = LabelFrame(self, text="فرم ثبت نام دانشجو",labelanchor="ne")
        labelframe.grid(row = 1, column = 1,padx=0,pady=0)

        self.image = ImageTk.PhotoImage(Image.open('mft2.png'))
        self.label = Label(labelframe, image=self.image)
        self.label.grid(row = 0, column = 1)

        lbl1=Label(labelframe,text="لطفا اطلاعات زير را تکميل نماييد")
        lbl1.grid(row=1,column=1,sticky='e')
        lbl1.config(font=('Tahoma',8),fg='red',justify='right')
      
        lbl_code=Label(labelframe,text=":کد دانشجويي")
        lbl_name=Label(labelframe,text=":نام")
        lbl_family=Label(labelframe,text=":نام خانوادگي")
        lbl_father=Label(labelframe,text=":نام پدر")
        lbl_gender=Label(labelframe,text=":جنسيت")
        lbl_birth=Label(labelframe,text=":تاريخ تولد")
        lbl_day=Label(labelframe,text=":روز -")
        lbl_month=Label(labelframe,text=":ماه -")
        lbl_year=Label(labelframe,text=":سال -")
        lbl_national_code=Label(labelframe,text=":کدملي")
        lbl_mobile=Label(labelframe,text=":شماره همراه")
        lbl_mail=Label(labelframe,text=":ايميل")
        lbl_user=Label(labelframe,text=": نام کاربري")
        lbl_pass=Label(labelframe,text=":رمزعبور")

        lbl_code.grid(row=3,column=2,sticky='e')        
        lbl_name.grid(row=4,column=2,sticky='e')
        lbl_family.grid(row=5,column=2,sticky='e')
        lbl_father.grid(row=6,column=2,sticky='e')
        lbl_gender.grid(row=7,column=2,sticky='e')
        lbl_birth.grid(row=8,column=2,sticky='e')
        lbl_day.grid(row=9,column=2,sticky='e')
        lbl_month.grid(row=10,column=2,sticky='e')
        lbl_year.grid(row=11,column=2,sticky='e')
        lbl_national_code.grid(row=12,column=2,sticky='e')
        lbl_mobile.grid(row=13,column=2,sticky='e')
        lbl_mail.grid(row=14,column=2,sticky='e')
        lbl_user.grid(row=15,column=2,sticky='e')
        lbl_pass.grid(row=16,column=2,sticky='e')

        lbl_code.config(font=('Tahoma',8),fg='blue',justify='right')       
        lbl_name.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_family.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_father.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_gender.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_birth.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_day.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_month.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_year.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_national_code.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_mobile.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_mail.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_user.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_pass.config(font=('Tahoma',8),fg='blue',justify='right')
  
        en_name = Entry(labelframe,width=35,justify='right')
        en_name.config(font=('Tahoma',8))
        en_name.grid(row=4,column=1,sticky=W)

        en_family = Entry(labelframe,width=35,justify='right')
        en_family.config(font=('Tahoma',8))
        en_family.grid(row=5,column=1,sticky=W)

        en_father = Entry(labelframe,width=35,justify='right')
        en_father.config(font=('Tahoma',8))
        en_father.grid(row=6,column=1,sticky=W)

        gender=StringVar()
        gender.set('Gender')
        Radiobutton(labelframe,text='مرد',value='مرد',var=gender).grid(row=7,column=1,padx=60,sticky=E)
        Radiobutton(labelframe,text='زن',value='زن',var=gender).grid(row=7,column=1,padx=10,sticky=E)

        day=StringVar()
        birth_day=ttk.Combobox(labelframe,textvariable=day,values=('1','2','3','4','5','6','7','8','9','10','11','12',
                                                               '13','14','15','16','17','18','19','20','21','22',
                                                               '23','23','24','25','26','27','28','29','30','31'),state='readonly').grid(row=9,column=1,sticky=E)

        month=StringVar()
        birth=ttk.Combobox(labelframe,textvariable=month,values=('فروردين','ارديبهشت','خرداد','تير','مرداد','شهريور','مهر','آبان','آذر',
                                                          'دي','بهمن','اسفند'),state='readonly').grid(row=10,column=1,sticky=E)
        year=StringVar()
        Spinbox(labelframe,from_=1340,to=1378,textvariable=year,state='readonly').grid(row=11,column=1,sticky=E)


        en_national_code = Entry(labelframe,width=35)
        en_national_code.config(font=('Tahoma',8))
        en_national_code.grid(row=12,column=1,sticky=W)

        en_mobile = Entry(labelframe,width=35)
        en_mobile.config(font=('Tahoma',8))
        en_mobile.grid(row=13,column=1,sticky=W)

        en_mail = Entry(labelframe,width=35)
        en_mail.config(font=('Tahoma',8))
        en_mail.grid(row=14,column=1,sticky=W)

        en_user = Entry(labelframe,width=35)
        en_user.config(font=('Tahoma',8))
        en_user.grid(row=15,column=1,sticky=W)

        en_pass = Entry(labelframe,width=35)
        en_pass.config(font=('Tahoma',8),show="*")
        en_pass.grid(row=16,column=1,sticky=W)

                       
        ## button to show frame 2 with text layout2
        button2 = Button(labelframe, text ="  ثبت نام  ",
        command = add_entry,font=('Tahoma',8))
     
        # putting the button in its place by
        # using grid
        button2.grid(row = 17, column = 1, padx = 10, pady = 10)


        ## button to show Main Page
        btn_register = Button(labelframe, text ="بازگشت به صفحه مديريت",command = lambda : controller.show_frame(management),relief=FLAT,font=('Tahoma',8),fg='#D0312D',justify='right')
        btn_register.grid(row = 18, column = 1, padx = 10, pady = 10)

# edit student window
class edit_student(tk.Frame):
     
    def __init__(self, parent, controller):
         
        tk.Frame.__init__(self, parent)
        self.image = ImageTk.PhotoImage(Image.open('mft3.png'))
        self.label = Label(self, image=self.image)
        self.label.grid(row = 0, column = 1)
        
        selected_tuple=tuple()

        def refresh():
            tree.selection()
            fetchdata = tree.get_children()
            for f in fetchdata:
                tree.delete(f)
        
        def delete():
          global selected_tuple
          Backend.delete_student(en_code.get())
          controller.show_frame(management)
        
    
        def update():
            global selected_tuple
            Backend.update_student(en_code.get(),en_name.get(),en_family.get(),en_father.get(),
                 gender.get(),day.get(),month.get(),year.get(),en_national_code.get(),en_mobile.get(),en_mail.get(),en_user.get(),en_pass.get())
            controller.show_frame(management)
        
        def search():
            refresh()

            search_data=Backend.search_student(se_code.get(),se_family.get(),se_national_code.get())
            if len(search_data)!=0:
                for row in search_data:
                  tree.insert("",END,values=row)
            else:
              messagebox.showinfo("نتيجه","نتيجه اي يافت نشد")
            clear()

        def show():
          refresh()
          for row in Backend.view_student():
            tree.insert("",END,values=row)
          clear()
          
        def clear():
            se_code.delete(0,END)
            se_family.delete(0,END)
            se_national_code.delete(0,END)
            en_code.delete(0,END)
            en_name.delete(0,END)
            en_family.delete(0,END)
            en_father.delete(0,END)
            en_gender.delete(0,END)
            en_day.delete(0,END)
            en_month.delete(0,END)
            en_year.delete(0,END)
            en_national_code.delete(0,END)
            en_mobile.delete(0,END)
            en_mail.delete(0,END)
            en_user.delete(0,END)
            en_pass.delete(0,END)


        def select_item(event):
            global selected_tuple
            clear()
            rowid=tree.identify_row(event.y)
            item=tree.item(tree.focus())
            selected_tuple=item['values']
            en_code.insert(END,selected_tuple[0])
            en_name.insert(END,selected_tuple[1])
            en_family.insert(END,selected_tuple[2])
            en_father.insert(END,selected_tuple[3])
            en_gender.insert(END,selected_tuple[4])
            en_day.insert(END,selected_tuple[5])
            en_month.insert(END,selected_tuple[6])
            en_year.insert(END,selected_tuple[7])
            en_national_code.insert(END,selected_tuple[8])
            en_mobile.insert(END,selected_tuple[9])
            en_mail.insert(END,selected_tuple[10])
            en_user.insert(END,selected_tuple[11])
            en_pass.insert(END,selected_tuple[12])
            
            
        content = ttk.Frame(self, padding=(3,3,12,12))
        tree = ttk.Treeview(content)


        tree["columns"] = ("zero","one", "two", "three", "four","five","six","seven","eight","nine","ten","eleven","twelve")
        
        tree.column("#0", width=0, anchor='c',stretch=NO)
        tree.column("zero", width=100, anchor='c',stretch=NO)
        tree.column("one", width=100, anchor='c',stretch=NO)
        tree.column("two", width=100, anchor='c',stretch=NO)
        tree.column("three", width=100, anchor='c',stretch=NO)
        tree.column("four", width=100, anchor='c',stretch=NO)
        tree.column("five", width=100, anchor='c',stretch=NO)
        tree.column("six", width=100, anchor='c',stretch=NO)
        tree.column("seven", width=100, anchor='c',stretch=NO)
        tree.column("eight", width=100, anchor='c',stretch=NO)
        tree.column("nine", width=100, anchor='c',stretch=NO)
        tree.column("ten", width=100, anchor='c',stretch=NO)
        tree.column("eleven", width=100, anchor='c',stretch=NO)
        tree.column("twelve", width=100, anchor='c',stretch=NO)
        
        tree.heading("zero", text="شماره دانشجويي")
        tree.heading("one", text="نام")
        tree.heading("two", text="نام خانوادگي")
        tree.heading("three", text="نام پدر")
        tree.heading("four", text="جنسيت")
        tree.heading("five", text="روز تولد")
        tree.heading("six", text="ماه تولد")
        tree.heading("seven", text="سال تولد")
        tree.heading("eight", text="کد ملي")
        tree.heading("nine", text="موبايل")
        tree.heading("ten", text="ايميل")
        tree.heading("eleven", text="نام کاربري")
        tree.heading("twelve", text="رمز عبور")

        
        cursor = Backend.view_student()
        i = 0

        for row in cursor:
            tree.insert('', i,
                        values=(row[0],row[1], row[2],
                                row[3], row[4],row[5],row[6],row[7],row[8],row[9],row[10],row[11],row[12]))
            
            i = i + 1
        #tree.bind
        tree.bind('<ButtonRelease-1>', select_item)


        # attach a Horizontal (x) scrollbar to the frame
        treeXScroll = ttk.Scrollbar(self, orient=HORIZONTAL)
        treeXScroll.configure(command=tree.xview)
        tree.configure(xscrollcommand=treeXScroll.set)

        # attach a verticaL (Y) scrollbar to the frame
        treeYScroll = ttk.Scrollbar(self, orient=VERTICAL)
        treeYScroll.configure(command=tree.yview)
        tree.configure(yscrollcommand=treeYScroll.set)
        
        # set position of all above objects by grid
        content.grid(column=0, row=1, sticky=(N, S, E, W))
        tree.grid(column=0, row=1, columnspan=3, rowspan=2,ipady = 10, sticky=(N))
        treeXScroll.grid(column=0, row=1, sticky=W + E)
        treeYScroll.grid(column=0,row=1,ipady = 94, sticky=(E + NE))


        # Handling Resize
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=3)
        content.columnconfigure(2, weight=3)
        content.columnconfigure(3, weight=1)
        content.columnconfigure(4, weight=1)
        content.rowconfigure(1, weight=1)


              
        
        photo = PhotoImage(file = r"mft4.png")
        Button(self, text = 'Click Me !', image = photo).grid(row = 1, column = 1)
         

        labelframe = LabelFrame(self, text="فرم اصلاح اطلاعات دانشجو",labelanchor="ne")
        labelframe.grid(row = 1, column = 1,padx=0,pady=0)

        self.image = ImageTk.PhotoImage(Image.open('mft2.png'))
        self.label = Label(labelframe, image=self.image)
        self.label.grid(row = 0, column = 1)

        lbl1=Label(labelframe,text="لطفا اطلاعات زير را تکميل نماييد")
        lbl1.grid(row=1,column=1,sticky='e')
        lbl1.config(font=('Tahoma',8),fg='red',justify='right')
      
        lbl_code=Label(labelframe,text=":کد دانشجويي")
        lbl_name=Label(labelframe,text=":نام")
        lbl_family=Label(labelframe,text=":نام خانوادگي")
        lbl_father=Label(labelframe,text=":نام پدر")
        lbl_gender=Label(labelframe,text=":جنسيت")
        lbl_birth=Label(labelframe,text=":تاريخ تولد")
        lbl_day=Label(labelframe,text=":روز -")
        lbl_month=Label(labelframe,text=":ماه -")
        lbl_year=Label(labelframe,text=":سال -")
        lbl_national_code=Label(labelframe,text=":کدملي")
        lbl_mobile=Label(labelframe,text=":شماره همراه")
        lbl_mail=Label(labelframe,text=":ايميل")
        lbl_user=Label(labelframe,text=": نام کاربري")
        lbl_pass=Label(labelframe,text=":رمزعبور")

        lbl_code.grid(row=3,column=2,sticky='e')        
        lbl_name.grid(row=4,column=2,sticky='e')
        lbl_family.grid(row=5,column=2,sticky='e')
        lbl_father.grid(row=6,column=2,sticky='e')
        lbl_gender.grid(row=7,column=2,sticky='e')
        lbl_birth.grid(row=8,column=2,sticky='e')
        lbl_day.grid(row=9,column=2,sticky='e')
        lbl_month.grid(row=10,column=2,sticky='e')
        lbl_year.grid(row=11,column=2,sticky='e')
        lbl_national_code.grid(row=12,column=2,sticky='e')
        lbl_mobile.grid(row=13,column=2,sticky='e')
        lbl_mail.grid(row=14,column=2,sticky='e')
        lbl_user.grid(row=15,column=2,sticky='e')
        lbl_pass.grid(row=16,column=2,sticky='e')

        lbl_code.config(font=('Tahoma',8),fg='blue',justify='right')       
        lbl_name.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_family.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_father.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_gender.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_birth.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_day.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_month.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_year.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_national_code.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_mobile.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_mail.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_user.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_pass.config(font=('Tahoma',8),fg='blue',justify='right')

        en_code = Entry(labelframe,width=10,justify='center',background='#f0f0f0',foreground='red')
        en_code.config(font=('Tahoma',8))
        en_code.grid(row=3,column=1,sticky=W)
  
        en_name = Entry(labelframe,width=35,justify='right')
        en_name.config(font=('Tahoma',8))
        en_name.grid(row=4,column=1,sticky=W)

        en_family = Entry(labelframe,width=35,justify='right')
        en_family.config(font=('Tahoma',8))
        en_family.grid(row=5,column=1,sticky=W)

        en_father = Entry(labelframe,width=35,justify='right')
        en_father.config(font=('Tahoma',8))
        en_father.grid(row=6,column=1,sticky=W)

        gender=StringVar()
        gender.set('Gender')
        Radiobutton(labelframe,text='مرد',value='مرد',var=gender).grid(row=7,column=1,padx=60,sticky=E)
        Radiobutton(labelframe,text='زن',value='زن',var=gender).grid(row=7,column=1,padx=10,sticky=E)

        
        en_gender = Entry(labelframe,width=10,justify='center',background='#f0f0f0',foreground='red')
        en_gender.config(font=('Tahoma',8))
        en_gender.grid(row=7,column=1,sticky=W)

        day=StringVar()
        birth_day=ttk.Combobox(labelframe,textvariable=day,values=('1','2','3','4','5','6','7','8','9','10','11','12',
                                                               '13','14','15','16','17','18','19','20','21','22',
                                                               '23','23','24','25','26','27','28','29','30','31'),state='readonly').grid(row=9,column=1,sticky=E)
        
        en_day = Entry(labelframe,width=10,justify='center',background='#f0f0f0',foreground='red')
        en_day.config(font=('Tahoma',8))
        en_day.grid(row=9,column=1,sticky=W)

        month=StringVar()
        birth=ttk.Combobox(labelframe,textvariable=month,values=('فروردين','ارديبهشت','خرداد','تير','مرداد','شهريور','مهر','آبان','آذر',
                                                          'دي','بهمن','اسفند'),state='readonly').grid(row=10,column=1,sticky=E)
        
        en_month = Entry(labelframe,width=10,justify='center',background='#f0f0f0',foreground='red')
        en_month.config(font=('Tahoma',8))
        en_month.grid(row=10,column=1,sticky=W)

        
        year=StringVar()
        Spinbox(labelframe,from_=1340,to=1378,textvariable=year,state='readonly').grid(row=11,column=1,sticky=E)

        en_year = Entry(labelframe,width=10,justify='center',background='#f0f0f0',foreground='red')
        en_year.config(font=('Tahoma',8))
        en_year.grid(row=11,column=1,sticky=W)
        
        en_national_code = Entry(labelframe,width=35)
        en_national_code.config(font=('Tahoma',8))
        en_national_code.grid(row=12,column=1,sticky=W)

        en_mobile = Entry(labelframe,width=35)
        en_mobile.config(font=('Tahoma',8))
        en_mobile.grid(row=13,column=1,sticky=W)

        en_mail = Entry(labelframe,width=35)
        en_mail.config(font=('Tahoma',8))
        en_mail.grid(row=14,column=1,sticky=W)

        en_user = Entry(labelframe,width=35)
        en_user.config(font=('Tahoma',8))
        en_user.grid(row=15,column=1,sticky=W)

        en_pass = Entry(labelframe,width=35)
        en_pass.config(font=('Tahoma',8))
        en_pass.grid(row=16,column=1,sticky=W)

                       
        ## button updating
        button2 = Button(labelframe, text ="بروزرساني",font=('Tahoma',8),command=update)
        button2.grid(row = 17, column = 1, padx = 50, pady = 10,sticky=SE)

        ## button deleting
        button2 = Button(labelframe, text ="حذف",font=('Tahoma',8),command=delete)
        button2.grid(row = 17, column = 1, padx = 20, pady = 10,sticky=SW)

        lbl_code=Label(self,text="لطفا فيلد مورد نر خود را تکميل و دکمه جستجو را انتخاب نماييد")
        lbl_code.grid(row = 1, column = 0, padx = 30, pady = 200,sticky=SE)        
        lbl_code.config(font=('Tahoma',8),fg='red',justify='right')        

        lbl_code=Label(self,text=":کد دانشجويي")
        lbl_code.grid(row = 1, column = 0, padx = 30, pady = 150,sticky=SE)        
        lbl_code.config(font=('Tahoma',8),fg='blue',justify='right')       

        se_code = Entry(self,width=10,justify='left')
        se_code.config(font=('Tahoma',8))
        se_code.grid(row = 1, column = 0, padx = 100, pady = 150,sticky=SE)

        lbl_se_family=Label(self,text=":نام خانوادگي")
        lbl_se_family.grid(row = 1, column = 0, padx = 210, pady = 150,sticky=SE)
        lbl_se_family.config(font=('Tahoma',8),fg='blue',justify='right')
        
        se_family = Entry(self,width=10,justify='right')
        se_family.config(font=('Tahoma',8))
        se_family.grid(row = 1, column = 0, padx = 280, pady = 150,sticky=SE)

        lbl_national_code=Label(self,text=":کدملي")
        lbl_national_code.grid(row = 1, column = 0, padx = 250, pady = 150,sticky=SW)
        lbl_national_code.config(font=('Tahoma',8),fg='blue',justify='right')
        
        se_national_code = Entry(self,width=10,justify='left')
        se_national_code.config(font=('Tahoma',8))
        se_national_code.grid(row = 1, column = 0, padx = 180, pady = 150,sticky=SW)
        
        ## button searching
        button2 = Button(self, text ="  جستجو  ",font=('Tahoma',8),command=search)
        button2.grid(row = 1, column = 0, padx = 50, pady = 150,sticky=SW)
        
        ## button searching
        button2 = Button(labelframe, text ="دانشجويان",font=('Tahoma',8),command=show)
        button2.grid(row = 17, column = 2, padx = 10, pady = 10,sticky=E)

        ## button to show Main Page
        btn_register = Button(labelframe, text ="بازگشت به صفحه مديريت",command = lambda : controller.show_frame(management),relief=FLAT,font=('Tahoma',8),fg='#D0312D',justify='right')
        btn_register.grid(row = 18, column = 1, padx = 10, pady = 10,sticky=E)
  
# Teacher window
class teacher(tk.Frame):
     
    def __init__(self, parent, controller):
         
        tk.Frame.__init__(self, parent)
        self.image = ImageTk.PhotoImage(Image.open('mft3.png'))
        self.label = Label(self, image=self.image)
        self.label.grid(row = 0, column = 1)
        
        self.image1 = ImageTk.PhotoImage(Image.open('mft2.jpg'))
        self.label1 = Label(self, image=self.image1)
        self.label1.grid()
        
        
        photo = PhotoImage(file = r"mft4.png")
        Button(self, text = 'Click Me !', image = photo).grid(row = 1, column = 1)
         
        #label of frame Layout 2
        #label = ttk.Label(self, text ="لطفا وارد شويد", font = font_title)
        #label.grid( row = 0, column =1,padx = 10, pady = 10)

        labelframe = LabelFrame(self, text="فرم ثبت نام استاد",labelanchor="ne")
        labelframe.grid(row = 1, column = 1,padx=0,pady=0)

        self.image = ImageTk.PhotoImage(Image.open('mft2.png'))
        self.label = Label(labelframe, image=self.image)
        self.label.grid(row = 0, column = 1)

        lbl1=Label(labelframe,text="لطفا اطلاعات زير را تکميل نماييد")
        lbl1.grid(row=1,column=1,sticky='e')
        lbl1.config(font=('Tahoma',8),fg='red',justify='right')
      
        lbl_code=Label(labelframe,text=":کد استاد")
        lbl_name=Label(labelframe,text=":نام")
        lbl_family=Label(labelframe,text=":نام خانوادگي")
        lbl_father=Label(labelframe,text=":نام پدر")
        lbl_gender=Label(labelframe,text=":جنسيت")
        lbl_birth=Label(labelframe,text=":تاريخ تولد")
        lbl_day=Label(labelframe,text=":روز -")
        lbl_month=Label(labelframe,text=":ماه -")
        lbl_year=Label(labelframe,text=":سال -")
        lbl_national_code=Label(labelframe,text=":کدملي")
        lbl_mobile=Label(labelframe,text=":شماره همراه")
        lbl_mail=Label(labelframe,text=":ايميل")

        lbl_code.grid(row=3,column=2,sticky='e')       
        lbl_name.grid(row=4,column=2,sticky='e')
        lbl_family.grid(row=5,column=2,sticky='e')
        lbl_father.grid(row=6,column=2,sticky='e')
        lbl_gender.grid(row=7,column=2,sticky='e')
        lbl_birth.grid(row=8,column=2,sticky='e')
        lbl_day.grid(row=9,column=2,sticky='e')
        lbl_month.grid(row=10,column=2,sticky='e')
        lbl_year.grid(row=11,column=2,sticky='e')
        lbl_national_code.grid(row=12,column=2,sticky='e')
        lbl_mobile.grid(row=13,column=2,sticky='e')
        lbl_mail.grid(row=14,column=2,sticky='e')

        lbl_code.config(font=('Tahoma',8),fg='blue',justify='right')       
        lbl_name.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_family.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_father.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_gender.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_birth.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_day.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_month.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_year.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_national_code.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_mobile.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_mail.config(font=('Tahoma',8),fg='blue',justify='right')
  
        en_name = Entry(labelframe,width=35,justify='right')
        en_name.config(font=('Tahoma',8))
        en_name.grid(row=4,column=1,sticky=W)

        en_family = Entry(labelframe,width=35,justify='right')
        en_family.config(font=('Tahoma',8))
        en_family.grid(row=5,column=1,sticky=W)

        en_father = Entry(labelframe,width=35,justify='right')
        en_father.config(font=('Tahoma',8))
        en_father.grid(row=6,column=1,sticky=W)

        gender=StringVar()
        gender.set('Gender')
        Radiobutton(labelframe,text='مرد',value='مرد',var=gender).grid(row=7,column=1,padx=60,sticky=E)
        Radiobutton(labelframe,text='زن',value='زن',var=gender).grid(row=7,column=1,padx=10,sticky=E)

        day=StringVar()
        birth_day=ttk.Combobox(labelframe,textvariable=day,values=('1','2','3','4','5','6','7','8','9','10','11','12',
                                                               '13','14','15','16','17','18','19','20','21','22',
                                                               '23','23','24','25','26','27','28','29','30','31'),state='readonly').grid(row=9,column=1,sticky=E)

        month=StringVar()
        birth=ttk.Combobox(labelframe,textvariable=month,values=('فروردين','ارديبهشت','خرداد','تير','مرداد','شهريور','مهر','آبان','آذر',
                                                          'دي','بهمن','اسفند'),state='readonly').grid(row=10,column=1,sticky=E)
        year=StringVar()
        Spinbox(labelframe,from_=1340,to=1378,textvariable=year,state='readonly').grid(row=11,column=1,sticky=E)


        en_national_code = Entry(labelframe,width=35)
        en_national_code.config(font=('Tahoma',8))
        en_national_code.grid(row=12,column=1,sticky=W)

        en_mobile = Entry(labelframe,width=35)
        en_mobile.config(font=('Tahoma',8))
        en_mobile.grid(row=13,column=1,sticky=W)

        en_mail = Entry(labelframe,width=35)
        en_mail.config(font=('Tahoma',8))
        en_mail.grid(row=14,column=1,sticky=W)

                       
        ## button to show frame 2 with text layout2
        button2 = Button(labelframe, text ="  ثبت نام  ",
        command = lambda : controller.show_frame(StartPage),font=('Tahoma',8))
     
        # putting the button in its place by
        # using grid
        button2.grid(row = 16, column = 1, padx = 10, pady = 10)


        ## button to show Main Page
        btn_register = Button(labelframe, text ="بازگشت به صفحه مديريت",command = lambda : controller.show_frame(management),relief=FLAT,font=('Tahoma',8),fg='#D0312D',justify='right')
        btn_register.grid(row = 17, column = 1, padx = 10, pady = 10)

# lesson window
class lesson(tk.Frame):
    def __init__(self, parent, controller):
        
        tk.Frame.__init__(self, parent)
        self.image = ImageTk.PhotoImage(Image.open('mft3.png'))
        self.label = Label(self, image=self.image)
        self.label.grid(row = 0, column = 1)
        
        self.image1 = ImageTk.PhotoImage(Image.open('mft2.jpg'))
        self.label1 = Label(self, image=self.image1)
        self.label1.grid()
        
        
        photo = PhotoImage(file = r"mft4.png")
        Button(self, text = 'Click Me !', image = photo).grid(row = 1, column = 1)
         

        

        labelframe = LabelFrame(self, text="فرم ثبت نام دروس",labelanchor="ne")
        labelframe.grid(row = 1, column = 1,padx=0,pady=0)

        self.image = ImageTk.PhotoImage(Image.open('mft2.png'))
        self.label = Label(labelframe, image=self.image)
        self.label.grid(row = 0, column = 1)

        lbl1=Label(labelframe,text="لطفا اطلاعات زير را تکميل نماييد")
        lbl1.grid(row=1,column=1,sticky='e')
        lbl1.config(font=('Tahoma',8),fg='red',justify='right')
      
        lbl_code=Label(labelframe,text=":کد درس")
        lbl_name=Label(labelframe,text=":نام درس")
        lbl_unit=Label(labelframe,text=":تعداد واحد")
        lbl_teacher=Label(labelframe,text=":نام استاد")
        lbl_pre=Label(labelframe,text=":پيشنياز")
        
        lbl_code.grid(row=3,column=2,sticky='e')
        lbl_name.grid(row=4,column=2,sticky='e')
        lbl_unit.grid(row=5,column=2,sticky='e')
        lbl_teacher.grid(row=6,column=2,sticky='e')
        lbl_pre.grid(row=7,column=2,sticky='e')
        
        lbl_code.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_name.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_unit.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_teacher.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_pre.config(font=('Tahoma',8),fg='blue',justify='right')
  
        en_name = Entry(labelframe,width=35,justify='right')
        en_name.config(font=('Tahoma',8))
        en_name.grid(row=4,column=1,sticky=W)

        en_unit = Entry(labelframe,width=35,justify='right')
        en_unit.config(font=('Tahoma',8))
        en_unit.grid(row=5,column=1,sticky=W)

        my_entries = []
        def add():
            global count
            global month
            global hamid
            MAX_NUM = 4
            if count <= MAX_NUM:
                month=StringVar()
                my_entries.append(ttk.Combobox(labelframe,textvariable=month,values=('ICDL1','ICDL2','EXCEL','Power Point','WEB',
                                                                                     'Frontend','WEB1','WEB2','WEB3','Network','CCNA','CCNA Security','CCNP')))
                my_entries[-1].grid(row=count+8,column=1,sticky=E)
                count += 1 
                last_elemnt=my_entries[-1]
                   
            btn = tk.Button(labelframe, text='X',background='red', command=lambda : remove(last_elemnt,btn))
            btn.grid(row=count+7, column=2,padx=5,sticky=W)
            my_entries.append(btn)
         
        def remove(widget1, widget2):
            widget1.grid_remove()
            widget2.grid_remove()
            
        button3 = tk.Button(labelframe, text ='اضافه کردن پيشنياز',background='green',foreground='white',command = add)
        button3.grid(row=7, column=1, padx=10)
        convert_list=[]
        def add_entry():
            i=0
            for i in range(len(my_entries)):
                if i%2==0:
                    convert_list.append(my_entries[i].get())
            print(convert_list)
            Backend.insert_lesson(en_name.get(),en_unit.get(),convert_list[0],
                 convert_list[1],convert_list[2])
                       
        ## button to show frame 2 with text layout2
        button2 = Button(labelframe, text ="  ثبت درس  ",
        command = add_entry,font=('Tahoma',8))
     
        # putting the button in its place by
        # using grid
        button2.grid(row = 13, column = 1, padx = 10, pady = 10)


        ## button to show Main Page
        btn_register = Button(labelframe, text ="بازگشت به صفحه مديريت",command = lambda : controller.show_frame(management),relief=FLAT,font=('Tahoma',8),fg='#D0312D',justify='right')
        btn_register.grid(row = 14, column = 1, padx = 10, pady = 10)



class course(tk.Frame):
     
    def __init__(self, parent, controller):
         
        tk.Frame.__init__(self, parent)
        self.image = ImageTk.PhotoImage(Image.open('mft3.png'))
        self.label = Label(self, image=self.image)
        self.label.grid(row = 0, column = 1)
        
        selected_tuple=tuple()

        def refresh():
            tree.selection()
            fetchdata = tree.get_children()
            for f in fetchdata:
                tree.delete(f)
        
        def delete():
          global selected_tuple
          Backend.delete_lesson(en_code.get())
          controller.show_frame(management)
        
    
        ##def update():
            ##global selected_tuple
            ##Backend.update_student(en_code.get(),en_name.get(),en_family.get(),en_father.get(),
                 ##gender.get(),day.get(),month.get(),year.get(),en_national_code.get(),en_mobile.get(),en_mail.get(),en_user.get(),en_pass.get())
            ##controller.show_frame(management)
        
        ##def search():
            ##refresh()

           ##search_data=Backend.search_student(se_code.get(),se_family.get(),se_national_code.get())
            ##if len(search_data)!=0:
                ##for row in search_data:
                 ## tree.insert("",END,values=row)
           ## else:
             ## messagebox.showinfo("نتيجه","نتيجه اي يافت نشد")
            ##clear()
        def get_value():
            database_select=Backend.get_value(en_code.get())
            return database_select
            ##for i in range(len(get_data)):
                ##databse_select.append(getdata[i])
            ##print (databse_select)

        def show():
          refresh()
          for row in Backend.view_lesson():
            tree.insert("",END,values=row)
          clear()
          
        def clear():
            en_code.delete(0,END)
            en_name.delete(0,END)
            en_unit.delete(0,END)



        def select_item(event):
            global selected_tuple
            clear()
            rowid=tree.identify_row(event.y)
            item=tree.item(tree.focus())
            selected_tuple=item['values']
            en_code.insert(END,selected_tuple[0])
            en_name.insert(END,selected_tuple[1])
            en_unit.insert(END,selected_tuple[2])
            
            
        content = ttk.Frame(self, padding=(3,3,12,12))
        tree = ttk.Treeview(content)


        tree["columns"] = ("zero","one", "two")
        
        tree.column("#0", width=0, anchor='c',stretch=NO)
        tree.column("zero", width=227, anchor='c',stretch=NO)
        tree.column("one", width=227, anchor='c',stretch=NO)
        tree.column("two", width=227, anchor='c',stretch=NO)
        
        tree.heading("zero", text="کد درس")
        tree.heading("one", text="نام درس")
        tree.heading("two", text="تعداد واحد")

        
        cursor = Backend.view_lesson()
        i = 0

        for row in cursor:
            tree.insert('', i,
                        values=(row[0],row[1], row[2]))
            i= i + 1
        #tree.bind
        tree.bind('<ButtonRelease-1>', select_item)


        # attach a Horizontal (x) scrollbar to the frame
        treeXScroll = ttk.Scrollbar(self, orient=HORIZONTAL)
        treeXScroll.configure(command=tree.xview)
        tree.configure(xscrollcommand=treeXScroll.set)

        # attach a verticaL (Y) scrollbar to the frame
        treeYScroll = ttk.Scrollbar(self, orient=VERTICAL)
        treeYScroll.configure(command=tree.yview)
        tree.configure(yscrollcommand=treeYScroll.set)
        
        # set position of all above objects by grid
        content.grid(column=0, row=1, sticky=(N, S, E, W))
        tree.grid(column=0, row=1, columnspan=3, rowspan=2,ipady = 10, sticky=(N))
        treeXScroll.grid(column=0, row=1, sticky=W + E)
        treeYScroll.grid(column=0,row=1,ipady = 94, sticky=(E + NE))


        # Handling Resize
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=3)
        content.columnconfigure(2, weight=3)
        content.columnconfigure(3, weight=1)
        content.columnconfigure(4, weight=1)
        content.rowconfigure(1, weight=1)


              
        
        photo = PhotoImage(file = r"mft4.png")
        Button(self, text = 'Click Me !', image = photo).grid(row = 1, column = 1)
         

        labelframe = LabelFrame(self, text="فرم اصلاح اطلاعات دانشجو",labelanchor="ne")
        labelframe.grid(row = 1, column = 1,padx=0,pady=0)

        self.image = ImageTk.PhotoImage(Image.open('mft2.png'))
        self.label = Label(labelframe, image=self.image)
        self.label.grid(row = 0, column = 1)

        lbl1=Label(labelframe,text="لطفا اطلاعات زير را تکميل نماييد")
        lbl1.grid(row=1,column=1,sticky='e')
        lbl1.config(font=('Tahoma',8),fg='red',justify='right')
      
        lbl_code=Label(labelframe,text=": کد درس")
        lbl_name=Label(labelframe,text=": نام درس")
        lbl_unit=Label(labelframe,text=": تعداد واحد")


        lbl_code.grid(row=3,column=2,sticky='e')        
        lbl_name.grid(row=4,column=2,sticky='e')
        lbl_unit.grid(row=5,column=2,sticky='e')

        lbl_code.config(font=('Tahoma',8),fg='blue',justify='right')       
        lbl_name.config(font=('Tahoma',8),fg='blue',justify='right')
        lbl_unit.config(font=('Tahoma',8),fg='blue',justify='right')


        en_code = Entry(labelframe,width=10,justify='center',background='#f0f0f0',foreground='red')
        en_code.config(font=('Tahoma',8))
        en_code.grid(row=3,column=1,sticky=W)
  
        en_name = Entry(labelframe,width=35,justify='right')
        en_name.config(font=('Tahoma',8))
        en_name.grid(row=4,column=1,sticky=W)

        en_unit = Entry(labelframe,width=35,justify='right')
        en_unit.config(font=('Tahoma',8))
        en_unit.grid(row=5,column=1,sticky=W)
        
        

        my_entries = []
        def add():
            global count
            global z
            MAX_NUM = 2
            templist=get_value()
            print(get_value())
            if count <= MAX_NUM:

                my_entries.append(ttk.Checkbutton(labelframe,text=templist[z]))
                my_entries[-1].grid(row=count+7,column=1,sticky=E)
                count += 1
                z+=1
                last_elemnt=my_entries[-1]
                   
            btn = tk.Button(labelframe, text='X',background='red', command=lambda : remove(last_elemnt,btn))
            btn.grid(row=count+6, column=2,padx=5,sticky=W)
            my_entries.append(btn)
         
        def remove(widget1, widget2):
            widget1.grid_remove()
            widget2.grid_remove()

        button3 = tk.Button(labelframe, text ='نمايش دروس پيشنياز',background='green',foreground='white',command = add)
        button3.grid(row=6, column=1, padx=10)
        convert_list=[]
                       
        ## button updating
        #button2 = Button(labelframe, text ="بروزرساني",font=('Tahoma',8),command=update)
        #button2.grid(row = 17, column = 1, padx = 50, pady = 10,sticky=SE)

        ## button deleting
        button2 = Button(labelframe, text ="حذف",font=('Tahoma',8),command=get_value)
        button2.grid(row = 17, column = 1, padx = 20, pady = 10,sticky=SW)

        lbl_code=Label(self,text="لطفاً از ليست بالا درس مورد نظر خور را انتخاب نماييد",font=('Tahoma',20))
        lbl_code.grid(row = 1, column = 0, padx = 30, pady = 200,sticky=SE)        
        lbl_code.config(font=('Tahoma',8),fg='red',justify='right')        

        chart = ttk.Treeview(self)
        chart.grid(row=1,column =0,padx = 10, pady = 10,sticky=SW)
        chart.insert("", index="end",iid="Top", text="چارت دروس ارائه شده")
        chart.insert("", index="end",iid="Main", text="ICDL1")
        chart.insert("Main", index="end", text="برنامه نويسي",iid="Main1")
        chart.insert("Main1", index="end", text="الگوريتم",iid="Main2")
        chart.insert("Main2", index="end", text="C++")
        chart.insert("Main2", index="end", text="C#",iid="Main3")
        chart.insert("Main3", index="end", text="HTML & CSS")
        chart.insert("Main3", index="end", text="Java Script")
        chart.insert("Main3", index="end", text="SQL")
        chart.insert("Main3", index="end", text="ASP")
        chart.insert("Main2", index="end", text="Java SE",iid="Main4")
        chart.insert("Main4", index="end", text="Java EE")        
        chart.insert("Main2", index="end", text="Python",iid="Main5")
        chart.insert("Main5", index="end", text="ML")
        chart.insert("Main5", index="end", text="Deep Learning")
        chart.insert("Main5", index="end", text="Image Processing") 
        chart.insert("Main2", index="end", text="Java Script")
        chart.insert("", index="end",iid="Main6", text="Network")
        chart.insert("Main6", index="end", text="Server1")
        chart.insert("Main6", index="end", text="Server2")
        chart.insert("Main6", index="end", text="Server3")
        ## button searching
        #button2 = Button(self, text ="  جستجو  ",font=('Tahoma',8),command=search)
        #3button2.grid(row = 1, column = 0, padx = 50, pady = 150,sticky=SW)
        
        ## button searching
        #button2 = Button(labelframe, text ="دانشجويان",font=('Tahoma',8),command=show)
        #button2.grid(row = 17, column = 2, padx = 10, pady = 10,sticky=E)

        ## button to show Main Page
        #btn_register = Button(labelframe, text ="بازگشت به صفحه مديريت",command = lambda : controller.show_frame(management),relief=FLAT,font=('Tahoma',8),fg='#D0312D',justify='right')
        #btn_register.grid(row = 18, column = 1, padx = 10, pady = 10,sticky=E)
  
# management window
class management(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.image = ImageTk.PhotoImage(Image.open('mft3.png'))
        self.label = Label(self, image=self.image)
        self.label.grid(row = 0, column = 1)
        
        self.image1 = ImageTk.PhotoImage(Image.open('mft2.jpg'))
        self.label1 = Label(self, image=self.image1)
        self.label1.grid()
        
                           
        photo = PhotoImage(file = r"mft4.png")
        Button(self, text = 'Click Me !', image = photo).grid(row = 1, column = 1)
         
        #label of frame Layout 2
        #label = ttk.Label(self, text ="لطفا وارد شويد", font = font_title)
        #label.grid( row = 0, column =1,padx = 10, pady = 10)

        labelframe = LabelFrame(self, text="گزينه مورد نظر خود را انتخاب کنيد",labelanchor="ne")
        labelframe.grid(row = 1, column = 1,padx=0,pady=0)

        #student
        self.image2 = ImageTk.PhotoImage(Image.open('student1.png'))
        btn9= Button(labelframe, image=self.image2,
        borderwidth=0,command = lambda : controller.show_frame(student))
        btn9.grid(row = 0, column = 2, padx = 10, pady = 1)       

        btn2 = Button(labelframe, text ="ثبت نام دانشجو",command = lambda : controller.show_frame(student),relief=FLAT,font=('Tahoma',8),fg='blue',justify='right')
        btn2.grid(row = 1, column = 2, padx = 10, pady = 10)

        self.image3 = ImageTk.PhotoImage(Image.open('s-student.png'))
        btn10= Button(labelframe, image=self.image3,
        borderwidth=0,command = lambda : controller.show_frame(edit_student))
        btn10.grid(row = 0, column = 1, padx = 10, pady = 1)          

        btn3 = Button(labelframe, text ="مشاهده و ويرايش اطلاعات دانشجو",command = lambda : controller.show_frame(edit_student),relief=FLAT,font=('Tahoma',8),fg='blue',justify='right')
        btn3.grid(row = 1, column = 1, padx = 10, pady = 10)


        self.image4 = ImageTk.PhotoImage(Image.open('teacher.png'))
        btn11= Button(labelframe, image=self.image4,
        borderwidth=0,command = lambda : controller.show_frame(teacher))
        btn11.grid(row = 2, column = 2, padx = 10, pady = 1) 

        btn4 = Button(labelframe, text ="ثبت نام استاد",command = lambda : controller.show_frame(teacher),relief=FLAT,font=('Tahoma',8),fg='blue',justify='right')
        btn4.grid(row = 3, column = 2, padx = 10, pady = 10)

        self.image5 = ImageTk.PhotoImage(Image.open('s-teacher.png'))
        #self.label5 = Label(labelframe, image=self.image5)
        #self.label5.grid(row = 2, column = 1)

        btn12= Button(labelframe, image=self.image5,
        borderwidth=0,command = lambda : controller.show_frame(student))
        btn12.grid(row = 2, column = 1, padx = 10, pady = 1) 

        btn5 = Button(labelframe, text ="مشاهده و ويرايش اطلاعات اساتيد",command = lambda : controller.show_frame(student),relief=FLAT,font=('Tahoma',8),fg='blue',justify='right')
        btn5.grid(row = 3, column = 1, padx = 10, pady = 10)

        #lesson

        self.image6 = ImageTk.PhotoImage(Image.open('lesson.png'))
        #self.label6 = Label(labelframe, image=self.image6)
        #self.label6.grid(row = 4, column = 2)

        btn14= Button(labelframe, image=self.image6,
        borderwidth=0,command = lambda : controller.show_frame(lesson))
        btn14.grid(row = 4, column = 2, padx = 10, pady = 1) 

        btn6 = Button(labelframe, text ="ثبت درس",command = lambda : controller.show_frame(lesson),relief=FLAT,font=('Tahoma',8),fg='blue',justify='right')
        btn6.grid(row = 5, column = 2, padx = 10, pady = 10)

        self.image7 = ImageTk.PhotoImage(Image.open('university.png'))
        #self.label7 = Label(labelframe, image=self.image7)
        #self.label7.grid(row = 4, column = 1)

        btn15= Button(labelframe, image=self.image7,
        borderwidth=0,command = lambda : controller.show_frame(student))
        btn15.grid(row = 4, column = 1, padx = 10, pady = 1) 

        btn7 = Button(labelframe, text ="انتخاب واحد",command = lambda : controller.show_frame(course),relief=FLAT,font=('Tahoma',8),fg='blue',justify='right')
        btn7.grid(row = 5, column = 1, padx = 10, pady = 10)

        #Score
        self.image8 = ImageTk.PhotoImage(Image.open('score1.png'))
        #self.label8 = Label(labelframe, image=self.image8)
        #self.label8.grid(row = 6, column = 2)

        btn16= Button(labelframe, image=self.image8,
        borderwidth=0,command = lambda : controller.show_frame(student))
        btn16.grid(row = 6, column = 2, padx = 10, pady = 1) 

        btn8 = Button(labelframe, text ="ليست نمرات",command = lambda : controller.show_frame(student),relief=FLAT,font=('Tahoma',8),fg='blue',justify='right')
        btn8.grid(row = 7, column = 2, padx = 10, pady = 10)

        ## ruturn main page
        btn_forgot = Button(labelframe, text ="بازگشت به صفحه اصلي",command = lambda : controller.show_frame(StartPage),relief=FLAT,font=('Tahoma',10),fg='#D0312D',justify='right')
        btn_forgot.grid(row =7, column = 1, padx = 10, pady = 10)

        
        ##lbl1=Label(labelframe,text="لطفا اطلاعات زير را تکميل نماييد")
        ##lbl1.grid(row=1,column=0,sticky='e')
        ##lbl1.config(font=('Tahoma',8),fg='red',justify='right')
  
  
# Driver Code

app = tkinterApp()
app.geometry("1005x500+200+150")
app.resizable(False,False)
app.title("نرم  افزار انتخاب واحد دانشجويان")
 
app.mainloop()
