import sys
import io
from to_do_list import ToDoList
import pandas as pd

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

menu_1 = f"""**********
به برنامه مدریت لیست کارها خوش آمدید؛لطفا عملیات مورد نظر خود را انتخاب کنید:
    
    (با فشردن شماره مربوط به هر گزینه میتوانید آن گزینه را انتخاب کنید)
   
    1. ایجاد یک لیست مدریت جدید
    2. افزودن لیست موجود
**********"""

menu_2 = f"""**********
عملیات خود را انتخاب کنید:

    1. ایجاد یک کار جدید
    2. مشاهده لیست کارها
    3. حذف کار جدید
    4. بازگشت به منوی قبل
**********"""

def load_csv(file_name):
        new_tdl = ToDoList(file_name)
        new_tdl.pd.load_csv()
    
def create_csv(file_name):
    df = pd.DataFrame(columns=['کار', 'جزئیات', 'اولویت'])
    df.to_csv(file_name, index=False, encoding='utf-8-sig')
    new_tdl = ToDoList(file_name)
    new_tdl.pd.load_csv()
    print("فایل با موفقیت ایجاد شد")

def make_a_task():
    print("برای ایجاد کار جدید اطلاعات مورد نیاز را وارد کنید:")
    job = input("عنوان کار را وارد کنید(مثلا خرید از فروشگاه):")
    detail = input("توضیحات خود را برای کار وارد کنید")
    priority = input("اولویت کار را وارد کنید(بالا)(H)، متوسط(M)، یا پایین(L):")
    new_job = ToDoList.add_task(job, detail, priority)
    print(f"کار{job}، با جزئیات{detail}، و با اولویت {priority} به لیست کار شما اضافه شد")

def show_list():
    return ToDoList.show_task()

def remove_task():
    ToDoList.show_task()
    index = input("عدد مورد نظر با کار را وارد کنید:")
    ToDoList.remove_task(index)
    print("کاراز لیست حذف شد.")

if __name__ == '__main__' :
     start = True
     state = 1

while start:
    if state == 1:
        print(menu_1)
        state_1_input = input(int())
        state = 2

    if state == 2:
        if state_1_input == 1:
            file_name = input("نام فایل را وارد کنید(مثلا my_todolist):")
            print(file_name)
            if not file_name.endswith('.csv'):
                file_name = file_name + ".csv"
                print(file_name)
                create_csv(file_name)
                state = 3

        elif state_1_input == 2: 
            file_name = input("مسیر فایل را وارد کنید:(مثلا c:/User/Desktop/my_todolist.csv)")
            if not file_name.endswith('.csv'):
                file_name = file_name + ".csv"
                load_csv(file_name)
                state = 3
        
        else:
            print("دریافت نشد، مجدد امتحان کنید")
            file_name = input("نام فایل را وارد کنید(مثلا my_todolist):")

    if state == 3:
        print(menu_2)
        state_3_input = input(int())

        if state_3_input == 1:
            make_a_task()
            state = 3
        
        elif state_3_input == 2:
            show_list()
            if_return = input("جهت بازگشت به فهرست کلید 1 را وارد نمایید:")
            if int(if_return) == 1:
                state == 3
        
        elif state_3_input == 3:
            remove_task()
            if_return = input("جهت بازگشت به فهرست کلید 1 را وارد نمایید:")
            if int(if_return) == 1:
                state == 3

        elif state_3_input == 4:
            state = 2
       ###     


     