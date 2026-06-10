# Build a program that lets the user manage a to-do list while it runs:

# Show a menu of options: add a task, remove a task, show all tasks, quit
# Store the tasks in a Python list
# Add → ask for a task, put it in the list
# Remove → take a task out of the list
# Show → print all current tasks
# Keep looping the menu until the user chooses quit

# Done when: you can add several tasks, see them, remove one, see the updated list, and quit cleanly — all without restarting the program.

tasks = []

print("Welcome to your to-do list: ")

while True:
  choice = input('''
choose one of the following actions:
      1 to add a task
      2 to remove a task
      3 to show all task 
      4 to quit
your choice: 
''')
  if choice == "1":
    task = input("write the task to add: ")
    tasks.append(task)
  elif choice == "2":
    index_to_rmv = int(input("write the position of the task to remove: "))
    if 1 <= index_to_rmv <= len(tasks):
        del tasks[index_to_rmv - 1]
    else:
        print("Invalid position.")
  elif choice == "3":
    if len(tasks) == 0:
        print("No tasks yet.")
    for i, task in enumerate(tasks, start=1):
        print(i, task)
  elif choice == "4":
    break
  else:
      print("Invalid choice, try again.")