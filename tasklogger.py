tasks = []
print("Welcome to Task Logger")
while True:
    task = input("Enter a task: ")
    if task == "done":
        print("Closing Task Logger...")
        break
    if task == "list":
        for item in tasks:
            print (item)
    else:
        tasks.append(task)
        print("You added: " + task)
   
  
