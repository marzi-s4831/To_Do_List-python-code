import sys
import io
from to_do_list import ToDoList
import pandas as pd

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

menue_1 = f"""**********
به برنامه مدریت لیست کارها (To Do List) خوش آمدبد؛لطفا عملیات مورد نظر خود را انتخاب کنید:
    
    (با فشردن شماره مربوط به هر گزینه میتوانید آن گزینه را انتخاب کنید)
   
    1. ایجاد یک لیست مدریت جدید
    2. افزودن لیست موجود
**********"""

menue_2 = f"""**********
عملیات خود را انتخاب کنید:

    1. ایجاد یک کار جدید
    2. مشاهده لیست کارها
    3. حذف کار جدید
    4. بازگشت
**********"""
def load_csv(file_name):
        new_tdl = ToDoList(file_name)
        new_tdl.pd.load_csv()
    
def create_csv(file_name):
    df = pd.DataFrame(columns=['کار', 'جزئیات', 'اولویت'])
    df.to_csv(file_name, index=False, encoding='utf-8-sig')
    new_tdl = ToDoList(file_name)
    new_tdl.pd.load_csv()

file_name = input("مسیر فایل را وارد کنید:(مثلا c:\User\Desktop\my_todolist.csv)")
if not file_name.endswith('.csv'):
    file_name = file_name + ".csv"
load_csv(file_name)

file_name = input("نام فایل را وارد کنید(مثلا my_todolist):")
if not file_name.endswith('.csv'):
    file_name = file_name + ".csv"
create_csv(file_name)
     