#import sys
#import io
from to_do_list import ToDoList
import pandas as pd

#sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
tdl_object = None

print("Welcome to the to do list - task management program.")

menu_1 = """**********
For choosing any command, please enter the command number:

1. Create a new list
2. Select an exiting list
**********"""

menu_2 = """**********
Please choose your command:

1. Create a task
2. Show task list
3. Remove / complete a task
4. Return to the first menu
**********"""

def load_csv(file_name):
    global tdl_object
    tdl_object = ToDoList(file_name)
    try:
        tdl_object.load_csv()  
    except:
        print("ERROR! please try again")
        return 2
    else:
        print("Your file added succesfully")
        return 3
            
    
def create_csv(file_name):
    global tdl_object
    tdl_object = ToDoList(file_name)
    df = pd.DataFrame(columns=['کار', 'جزئیات', 'اولویت'])
    df.to_csv(file_name, index=False, encoding='utf-8-sig')
    tdl_object.load_csv()
    print(f"The file {file_name} created succesfully")

def make_a_task():
    print("For creating a task, please enter the informations:")
    job = input("Enter the task name(ex : shopping): ")
    detail = input("Enter the details of your job: ")
    priority = input("Enter the priority(high(H), medium(M), low(L)): ")
    tdl_object.add_task(job, detail, priority)
    print(f"the task:{job}\nwith details:{detail}\nand with {priority} priority added to your tasks")

def show_list():
    return tdl_object.show_task()

def remove_task():
    tdl_object.show_task()
    index = int(input("Enter the task number: "))
    tdl_object.remove_task(index)
    print("The task removed from your list")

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
            file_name = input("Please enter the file path(ex: c:/User/Desktop/my_todolist.csv)")
            if not file_name.endswith('.csv'):
                file_name = file_name + ".csv"
            state = load_csv(file_name)
                
        else:
            print("ERROR, try again")
            file_name = input("Please enter the file name(ex: my_list):")

    if state == 3:
        print(menu_2)
        state_3_input = input()

        if int(state_3_input) == 1:
            make_a_task()

        elif int(state_3_input) == 2:
            show_list()
        
        elif int(state_3_input) == 3:
            remove_task()

        elif int(state_3_input) == 4:
            state = 1

        else:
            print("An ERROR accured, please try again")     


     