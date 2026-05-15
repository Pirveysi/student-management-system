import sqlite3
from tkinter import messagebox

def connection_student():
    conn=sqlite3.connect('mft.db')
    c=conn.cursor()
    c.execute('''CREATE TABLE if not exists student(id integer PRIMARY KEY AUTOINCREMENT,
                name text,family text,father text,gender text,day int,month text,year int,national int,mobile int,mail text,username text,password text)''')
    conn.commit()
    conn.close()


def insert_student(name,family,father,gender,day,month,year,national,mobile,mail,username,password):
    if name and family and father and gender and day and month and year and national and mobile and mail and username and password:
        conn=sqlite3.connect('mft.db')
        c=conn.cursor()
        c.execute("""INSERT INTO student VALUES(NULL,?,?,?,?,?,?,?,?,?,?,?,?)""", (name,family,father,gender,day,month,year,national,mobile,mail,username,password))
        conn.commit()
        conn.close()
        messagebox.showinfo("ثبت اطلاعات","اطلاعات با موقيت ثبت گرديد")
    else:
        messagebox.showinfo("خطا","تمامي فبلد ها اجباري بوده و مي بايستي تکميل گردد")

def view_student():
  conn=sqlite3.connect('mft.db')
  c=conn.cursor()
  c.execute("SELECT * from student")
  rows=c.fetchall()
  conn.close()
  return rows

def update_student(id,name,family,father,gender,day,month,year,national,mobile,mail,username,password):
  conn=sqlite3.connect('mft.db')
  conn.execute("UPDATE student SET name=? ,family=? ,father=? ,gender=? ,day= ?,month=? ,year= ?,national= ?,mobile=? ,mail= ?,username= ?,password= ? WHERE id=?",
               (name,family,father,gender,day,month,year,national,mobile,mail,username,password,id))
  conn.commit()
  conn.close()
  messagebox.showinfo("ويرايش اطلاعات","اطلاعات با موفقيت بروز رساني گرديد")


def delete_student(id):
  conn=sqlite3.connect('mft.db')
  conn.execute("DELETE from student WHERE id=?",(id,))
  conn.commit()
  conn.close()
  messagebox.showinfo("حذف اطلاعات","اطلاعات دانشجو با موفقيت حذف گرديد")

def search_student(id,family,national):
  conn=sqlite3.connect('mft.db')
  cur_obj=conn.cursor()
  cur_obj.execute("SELECT * from student WHERE id=? or family=? or national=?",
                  (id,family,national,))
  rows=cur_obj.fetchall()
  conn.close()
  return rows

def connection_lesson():
    conn=sqlite3.connect('mft.db')
    c=conn.cursor()
    c.execute('''CREATE TABLE if not exists lesson(id integer PRIMARY KEY AUTOINCREMENT,
                name text,unit int,pre1 text,pre2 text, pre3 text)''')
    conn.commit()
    conn.close()

def insert_lesson(name,unit,pre1,pre2,pre3):
    if name and unit:
        conn=sqlite3.connect('mft.db')
        c=conn.cursor()
        c.execute("""INSERT INTO lesson VALUES(NULL,?,?,?,?,?)""", (name,unit,pre1,pre2,pre3))
        conn.commit()
        conn.close()
        messagebox.showinfo("ثبت اطلاعات","اطلاعات با موقيت ثبت گرديد")

    else:
        messagebox.showinfo("خطا","تمامي فبلد ها اجباري بوده و مي بايستي تکميل گردد")

def view_lesson():
    conn=sqlite3.connect('mft.db')
    c=conn.cursor()
    c.execute("SELECT * from lesson")
    rows=c.fetchall()
    conn.close()
    return rows

def delete_lesson(id):
  conn=sqlite3.connect('mft.db')
  conn.execute("DELETE from lesson WHERE id=?",(id,))
  conn.commit()
  conn.close()
  messagebox.showinfo("حذف اطلاعات","اطلاعات دانشجو با موفقيت حذف گرديد")

def get_value(id):
  conn=sqlite3.connect('mft.db')
  c=conn.cursor()
  c.execute("select pre1,pre2,pre3 from lesson WHERE id=?",(id,))
  value=c.fetchall()
  i = 0
  list1=[]
  for i in range(3):
      column=[elt[i] for elt in value]
      list1.append(column)
  #values=[x[0] for x in value]
  #value.append([x[0] and x[1] and x[2] for x in c.fetchall()])
  ##templist=list(c.fetchall())
  conn.commit()
  conn.close()
  return list1

connection_student()

connection_lesson()
