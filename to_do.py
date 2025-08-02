def task():
    tasks = []
    print("--------------- Wlcome to TO DO APP --------------")

    total_task = int(input("How many tasks want to you =  "))
    for i in range(1, total_task +1):
        task_name = input(f"Enter Task {i} = ")
        tasks.append(task_name)

    print(f"Today You To this tasks {tasks}")

    while True:
        operation = int(input(f"Enter 1 - Add \n 2 - Update \n 3 - Delete \n 4 - View \n 5 - Exit"))
        if operation == 1:
            add_task = input("Enter task which you want to add: ")
            tasks.append(add_task)
            print(f"Your task {add_task} is successfully add...")

        elif operation == 2:
            update_task = input("Enter which task want to you modify: ")
            if update_task in tasks:
                up = input(f"Enter Task Name: ")
                ind = tasks.index(update_task)
                tasks[ind] = up
                print(f"Your task {up} is successfully uodated...")

        elif operation == 3:
            delete = input("Enter which task want to you delete: ")
            if delete in tasks:
                ind = tasks.index(delete)
                del tasks[ind]
                print(f"Your task {delete} is successfully deleted...")

        elif operation == 4:
            print(f"Total tasks = {tasks}")

        elif operation == 5:
            print("Exit in app...")
            break
            
        else:
            print("Invalide Number")

task()