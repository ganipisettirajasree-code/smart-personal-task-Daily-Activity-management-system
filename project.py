
class SmartTaskManager:

    # Constructor
    def __init__(self):
        self.tasks = []
        self.completed = []
        self.activities = []

    # 1. Add Task
    def add_task(self):
        task = input("Enter your task: ")

        self.tasks.append(task)
        self.completed.append(False)

        print("Task added successfully!")

    # 2. View Tasks
    def view_tasks(self):

        if len(self.tasks) == 0:
            print("No tasks available.")

        else:
            print("\n--- YOUR TASKS ---")

            for i in range(len(self.tasks)):

                if self.completed[i]:
                    status = "Completed"
                else:
                    status = "Pending"

                print(i + 1, self.tasks[i], "-", status)

    # 3. Complete Task
    def complete_task(self):

        if len(self.tasks) == 0:
            print("No tasks available.")

        else:
            number = int(input("Enter task number: "))

            if number >= 1 and number <= len(self.tasks):

                self.completed[number - 1] = True

                print("Task completed successfully!")

            else:
                print("Invalid task number.")

    # 4. Add Daily Activity
    def add_activity(self):

        activity = input("Enter your daily activity: ")

        self.activities.append(activity)

        print("Activity added successfully!")

    # 5. View Daily Activities
    def view_activities(self):

        if len(self.activities) == 0:
            print("No activities available.")

        else:
            print("\n--- DAILY ACTIVITIES ---")

            for i in range(len(self.activities)):
                print(i + 1, self.activities[i])

    # 6. Mood-Based Smart Suggestion
    def mood_suggestion(self):

        print("\n--- MOOD BASED SMART SUGGESTION ---")
        print("1. Happy")
        print("2. Tired")
        print("3. Stressed")
        print("4. Motivated")

        mood = input("Select your mood: ")

        if mood == "1":
            print("Suggestion: Learn a new skill!")

        elif mood == "2":
            print("Suggestion: Complete one easy task!")

        elif mood == "3":
            print("Suggestion: Take a short break and relax!")

        elif mood == "4":
            print("Suggestion: Try a challenging task!")

        else:
            print("Invalid mood selection.")

    # Main Menu
    def menu(self):

        while True:

            print("\n===== SMART PERSONAL TASK MANAGER =====")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Complete Task")
            print("4. Add Daily Activity")
            print("5. View Daily Activities")
            print("6. Mood-Based Smart Suggestion")
            print("0. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_task()

            elif choice == "2":
                self.view_tasks()

            elif choice == "3":
                self.complete_task()

            elif choice == "4":
                self.add_activity()

            elif choice == "5":
                self.view_activities()

            elif choice == "6":
                self.mood_suggestion()

            elif choice == "0":
                print("Thank you for using Smart Task Manager!")
                break

            else:
                print("Invalid choice. Try again!")


# Create Object
obj = SmartTaskManager()

# Call Main Menu
obj.menu()
