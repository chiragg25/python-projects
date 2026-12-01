def display_task():
    print('\n1. View task')
    print('2. Add task')
    print('3. Delete task')
    print('4. Exit')

def view_task(tasks):
    if len(tasks)==0:
        print('To-do list is empty')
    else:
        for i, task in enumerate(tasks, start=1):
            print(f'{i}. {task}')

def add_task(tasks):
    task: str = input('Enter the task to add: ')
    tasks.append(task)
    print(f'Task {task} added successfully')

def delete_task(tasks):
    i: int = 1
    for task in tasks:
        print(f'{i}. {task}')
        i+=1
        
    try:
        task_index: int = int(input('Enter the task index to be deleted: '))
        if 1<=task_index<=len(tasks):
            removed_task: str = tasks.pop(task_index-1)
            print(f'Task {removed_task} removed successfully')
    except ValueError:
        print('Enter a valid index')

def todo_list():
    tasks=[]
    while True:
        display_task()
        choice: int = int(input('\nEnter choice: '))
        if choice == 1:
            view_task(tasks)
        elif choice == 2:
            add_task(tasks)
        elif choice == 3:
            delete_task(tasks)
        elif choice == 4:
            break
        else:
            print('\nInvalid choice.')
            
todo_list()
        