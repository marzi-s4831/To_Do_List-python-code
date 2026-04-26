import sys
import io
from to_do_list import ToDoList
import pandas as pd

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

menu_1 = f"""**********
به برنامه مدریت لیست کارها خوش آمدبد؛لطفا عملیات مورد نظر خود را انتخاب کنید:
    
    (با فشردن شماره مربوط به هر گزینه میتوانید آن گزینه را انتخاب کنید)
   
    1. ایجاد یک لیست مدریت جدید
    2. افزودن لیست موجود
**********"""

menu_2 = f"""**********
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


if __name__ == '__main__' :
     start = True
     state = 1

while start:
    if state == 1:
        print(menu_1)
        state = 2

    if state == 2:
        state_2_input = input(int())

        if state_2_input == 1:
            file_name = input("نام فایل را وارد کنید(مثلا my_todolist):")
            if not file_name.endswith('.csv'):
                file_name = file_name + ".csv"
                create_csv(file_name)
                state = 3

        elif state_2_input == 2: 
            file_name = input("مسیر فایل را وارد کنید:(مثلا c:\User\Desktop\my_todolist.csv)")
            if not file_name.endswith('.csv'):
                file_name = file_name + ".csv"
                load_csv(file_name)
                state = 3
        
        else:
             print("دریافت نشد، مجدد امتحان کنید")
             state_2_input = input(int())


     