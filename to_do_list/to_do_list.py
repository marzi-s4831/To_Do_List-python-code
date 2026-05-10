import pandas as pd

class Task():
    def __init__(self, job, detail, priority):
        self.job = job
        self.detail = detail
        self.priority = priority

    def to_dict(self):
        return {
            "task" : self.job,
            "detail" : self.detail,
            "priority" : self.priority
        }

class ToDoList():

    def __init__(self, file_name):
        self.tasks = []
        self.file_name = file_name
    
    def save(self):
        df = pd.DataFrame(self.tasks)
        df.to_csv(self.file_name, index=False, encoding='utf-8-sig')

    def load_csv(self):
        df = pd.read_csv(self.file_name, encoding='utf-8-sig')
        self.tasks = []
        for index, row in df.iterrows():
            task_object = Task(row["task"], row["detail"], row["priority"])
            self.tasks.append(task_object.to_dict())

    def show_task(self):
        if not self.tasks:
            print("\nYour list is empty\n")
        else:
            print("YOUR LIST: ")
            print("**********")
            for i, task in enumerate(self.tasks):
                print(f"{i} : {task['task']} - {task['detail']} - {task['priority']}")
            print("**********")

    def add_task(self, job, detail, priority):
        task_object = Task(job, detail, priority)
        self.tasks.append(task_object.to_dict())
        self.save()

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save()

    