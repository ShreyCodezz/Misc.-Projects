import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    port=609,
    user="root",            
    password="2008", #your pass
    database="todo_app"     
)
cursor = conn.cursor()

# Function to add a new task
def add_task(task):
    cursor.execute("INSERT INTO tasks (task) VALUES (%s)", (task,))
    conn.commit()
    print(f'Your task "{task}" has been added!')

# Function to remove a task
def remove_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.commit()
    print(f"Task with ID {task_id} removed successfully!")

# Function to show all tasks
def show_tasks():
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    if not rows:
        print("No tasks yet!")
    else:
        print("\nYour tasks:")
        for row in rows:
            print(f"{row[0]}. {row[1]}")

while True:
    print("\nTO-DO LIST!")
    print("1. Add task")
    print("2. Remove task")
    print("3. Show all tasks")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("New Task: ")
        add_task(task)
        print("")

    elif choice == "2":
        show_tasks()
        try:
            task_id = int(input("Enter task ID to remove: "))
            remove_task(task_id)
        except ValueError:
            print("Invalid input! Please enter a number.")
            print("")
    
    elif choice == "3":
        show_tasks()
        print("")
    
    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")
        print("")

cursor.close()
conn.close()

