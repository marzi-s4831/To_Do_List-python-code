#import sys
#import io
from to_do_list import ToDoList
import pandas as pd

#sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
menu_1 = """**********
Welcome to the to do list - task management.
For choosing any command, please enter the command number:

1. create a new list
2. select an exiting list
**********"""

menu_2 = """**********
Please choose your command:

1. create a task
2. show task list
3. remove / complete a task
4. return to the first menu
**********"""

def load_csv(file_name):
        try:
            new_tdl = ToDoList(file_name)
            new_tdl.load_csv()
            
        except:
            print("ERROR! please try again")
            return 2
        else:
            print("your file added succesfully")
            return 3
            
    
def create_csv(file_name):
    df = pd.DataFrame(columns=['کار', 'جزئیات', 'اولویت'])
    df.to_csv(file_name, index=False, encoding='utf-8-sig')
    new_tdl = ToDoList(file_name)
    new_tdl.load_csv()
    print(f"The file {file_name} created succesfully")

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
        state_1_input = input()
        state = 2

    if state == 2:
        if int(state_1_input) == 1:
            file_name = input("Please enter the file name(ex: my_list):")
            if not file_name.endswith('.csv'):
                file_name = file_name + ".csv"
            create_csv(file_name)
            state = 3

        elif int(state_1_input) == 2: 
            file_name = input("please enter the file path(ex: c:/User/Desktop/my_todolist.csv)")
            if not file_name.endswith('.csv'):
                file_name = file_name + ".csv"
                state = load_csv(file_name)
                
        
        else:
            print("error, try again")
            file_name = input("نام فایل را وارد کنید(مثلا my_todolist):")

    if state == 3:
        print(menu_2)
        state_3_input = input()

        if int(state_3_input) == 1:
            make_a_task()
            state = 3
        
        elif int(state_3_input) == 2:
            show_list()
            if_return = input("جهت بازگشت به فهرست کلید 1 را وارد نمایید:")
            if int(if_return) == 1:
                state == 3
        
        elif int(state_3_input) == 3:
            remove_task()
            if_return = input("جهت بازگشت به فهرست کلید 1 را وارد نمایید:")
            if int(if_return) == 1:
                state == 3

        elif int(state_3_input) == 4:
            state = 2

        else:
            print("An error accured, please try again")     


     