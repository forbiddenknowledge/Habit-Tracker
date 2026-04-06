import json
import random

FILE_NAME = "users.json"

def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return {}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

#---QUOTES---
quotes = [
    "Small steps every day lead to big results.",
    "Discipline beats motivation.",
    "Consistency is key.",
    "Progress, not perfection.",
    "You don’t have to be extreme, just consistent.",
    "Success is built on daily habits.",
    "Motivation gets you started, discipline keeps you going.",
    "Your future is created by what you do today.",
    "Habits shape your identity.",
    "Don’t break the chain.",
    "Do something today your future self will thank you for.",
    "It’s not about being perfect, it’s about showing up.",
    "One day or day one — you decide.",
    "Focus on systems, not goals.",
    "Every action is a vote for the person you want to become.",
    "The secret of your future is hidden in your daily routine.",
    "Success is the sum of small efforts repeated daily.",
    "Start small, stay consistent, build momentum.",
    "You don’t rise to the level of your goals, you fall to your habits.",
    "Make it easy, make it obvious, make it repeatable.",
    "Tiny improvements add up over time.",
    "Action beats intention.",
    "Stay patient and trust your progress.",
    "Consistency compounds.",
    "Win the day."
    ]


#---QUOTES RANDOMISER---
def random_quote():
    print("==================== Motivational Quote ======================\n")
    quote = random.choice(quotes)
    print("💡 Quote of the day:")
    print(f"\"{quote}\"")
    print("--------------------------------------------------------------\n")  


#---MENU---
def show_menu():
    print("====================== Habit Tracker =========================\n")
    print("1. Add habit") 
    print("2. Log habit for today")
    print("3. Display habits - Simplified")
    print("4. Display habits - Detailed")
    print("5. Delete habit")
    print("6. Reset week")
    print("7. Show motivational quote")
    print("8. Exit")
    print("--------------------------------------------------------------\n")
    return input("Enter choice: ").strip()


# ---HABITS COUNT---
def habits_dictionary():
    print("How many habits do you want to add?")
    while True:
        habit_count = input("Number of habits: ").strip()
        if habit_count.isdigit():
            return int(habit_count)
        else:
            print("Number must be a number like 1, 2, 3...")


#---HABITS ADDER---
def habits_adder(habit_count):
    habits = []   

    for i in range(habit_count):

        # --- Habit Name ---
        while True:
            name = input("Enter habit name: ").title().strip()
            if name.replace(" ", "").isalpha() and len(name) <= 9:
                break
            else:
                print("Habit name must only contain letters (e.g. Swim, Study) and be a maximum of 9 characters long.")

        # --- Habit Target ---
        while True:
            target = input("Enter habit target (1-7 days/week): ").strip()
            if target.isdigit():
                target = int(target)
                if 1 <= target <= 7:
                    break
                else:
                    print("Target must be between 1 and 7.")
            else:
                print("Target must be a number.")

        # --- Create Habit In Dictionary Format ---
        habit = {
            "name": name,
            "target": target,
            "completed": 0,
            "log": [],
            "rate": 0,
            "history":[]
        }

        # --- Adds Habit To List ---
        habits.append(habit)

        print(f"{name} successfully added!\n")

    return habits

#---HABITS LOGGER---
def habits_logger(habits):
    if len(habits) == 0:
        print("No habits yet. Add one first.\n")
        return
    
    print("======================= Habit Logger =========================\n")
    
    for i in range (len(habits)):
        print(f"{i+1}: {habits[i]['name']}")
        print("--------------------------------------------------------------\n")
        

    
    while True:
        choice = input("Choose a habit (number): ").strip()
        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(habits):
                break  
            else:
                print("Invalid habit number. Try again.\n")
        else:
            print("Please enter a valid number.\n")

    # --- Ask About Completion ---
    while True:
        completed_today = input("Have you completed this habit today? (Yes/No): ").strip().lower()
        if completed_today == "yes" or completed_today == "y":
            habits[index]['completed'] += 1
            if habits[index]['completed'] > habits[index]['target']:
                habits[index]['completed'] = habits[index]['target']

            habits[index]['log'].append(1)
            if len(habits[index]['log']) > habits[index]['target']:
                habits[index]['log'].pop(0)  

            print("Logged.\n")
            break
        elif completed_today == "no" or completed_today == "n":
            habits[index]['log'].append(0)
            print("Not logged.\n")
            break
        else:
            print("Invalid answer. Please type 'Yes' or 'No'.\n")

#---HABITS DISPLAY: SIMPLIFIED---
def simple_display(habits):
    if len(habits) == 0:
        print("No habit to display. Add one first.\n")
        return
    
    print("====================== Simple Summary ========================\n")
    print("   Habit".ljust(13), "Target".ljust(7), "Completed".ljust(13), "Log".ljust(13))
    print("--------------------------------------------------\n")
    for i in range(len(habits)):
        print(f"{i+1}. {habits[i]['name'].ljust(12)} {habits[i]['target']}         {habits[i]['completed']}         {habits[i]['log']}")
        print("--------------------------------------------------------------\n")
        
    

#---HABITS DISPLAY: DETAILED---
def advanced_display(habits):
    if len(habits) == 0:
        print("No habit to summarise. Add one first.\n")
        return

    # --- Calculate current week rates ---
    for habit in habits:
        habit['rate'] = (habit['completed'] / habit['target'] * 100) if habit['target'] > 0 else 0

    # --- Determine best and worst performer indexes ---
    rates = [habit['rate'] for habit in habits]
    best_rate = max(rates)
    worst_rate = min(rates)
    best_indexes = [i for i, r in enumerate(rates) if r == best_rate]
    worst_indexes = [i for i, r in enumerate(rates) if r == worst_rate]

    print("===================== Advanced Summary =======================\n")

    for i, habit in enumerate(habits):
        completion_rate = habit['rate']
        streak = calculate_streak(habit['log'])

        # --- Current Week Display ---
        print(f"Habit: {habit['name']}")
        print(f"Current Week: {habit['completed']}/{habit['target']} completions ({completion_rate:.1f}%) | Streak: {streak} days")

        # --- Visual Progress Bar ---
        filled_blocks = int(completion_rate // 5)
        empty_blocks = 20 - filled_blocks
        bar = "█" * filled_blocks + "░" * empty_blocks
        print(f"Progress: {bar}")

        # --- Weekly History ---
        if len(habit['history']) == 0:
            print("No weekly history yet. Complete a week and reset to log it.\n")
        else:
            print("Weekly progress:")
            for j, week in enumerate(habit['history']):
                print(f"  Week {j+1}: {week['rate']}% ({week['completed']}/{week['target']} completions)")

        # --- Best/Worst Performer ---
        if i in best_indexes and i in worst_indexes:
            print("Everything is balanced this week — keep pushing!")  # Only happens if all rates are equal
        elif i in best_indexes:
            print("✅ Best Performer!")
        elif i in worst_indexes:
            print("❎ Worst Performer!")

        print("--------------------------------------------------------------\n")

#---CALCULATE STREAK---
def calculate_streak(log):
    streak = 0

    for day in reversed(log):
        if day == 1:
            streak += 1
        else:
            break

    return streak
    

#---REMOVE HABIT---
def habit_remover(habits):
    if len(habits) == 0:
        print("No habits to remove. Add one first\n")
        return

    print("====================== Habit Deleter =========================\n")
    print("What habit would you like to remove?")
    for i in range(len(habits)):
        print(f"{i+1}: {habits[i]['name']}")

    while True:
        del_choice = input("Enter habit number: ")

        if del_choice.isdigit():
            index = int(del_choice) - 1

            if 0 <= index < len(habits):
                removed = habits.pop(index)
                print(f"{removed['name']} successfully deleted.\n")
                print("--------------------------------------------------------------\n")
                break
            else:
                print("Invalid habit number. Try again.\n")
        else:
            print("Please enter a number.\n")

#---RESET WEEK---
def progress_reseter(habits):
    print("======================= Week Reseter =========================\n")
    if len(habits) == 0:
        print("No habits to reset. Add one first.\n")
        return

    for habit in habits:
        rate = (habit['completed'] / habit['target'] * 100) if habit['target'] > 0 else 0

        # store current week in history
        habit['history'].append({
            "completed": habit['completed'],
            "target": habit['target'],
            "rate": round(rate, 1)
        })

        # reset current week
        habit['completed'] = 0
        habit['log'].clear()
        print("Weekly reset successful.\n")
        print("--------------------------------------------------------------\n")


#---LOGIN SYSTEM---
data = load_data()
print("===================== Login / Register =======================\n")
print("What is your name?")
while True:
    username = input("Name: ").strip().title()
    if username.replace(" ", "").isalpha():
        if username in data:
            while True:
                password = input("Enter your password: ").strip()
                if password == data[username]["password"]:
                    habits = data[username]["habits"]
                    print(f"Welcome back, {username}! Your habits have been loaded.")
                    print("--------------------------------------------------------------\n")
                    break
                else:
                    print("Incorrect password. Try again.\n")
        else:
            while True:
                password = input("Create a password: ").strip()
                confirm = input("Confirm password: ").strip()
                if password == confirm:
                    habits = []
                    data[username] = {"password": password, "habits": habits}
                    save_data(data)
                    print("New user created!\n")
                    print("Thank you for choosing us!")
                    print("To begin your self-improvement journey, simply start by adding some habits.")
                    print("--------------------------------------------------------------\n")
                    break
                else:
                    print("Passwords do not match. Try again.\n")
        break
    else:
        print("Name cannot contain numbers or special characters.")
        
#----MAIN MENU LOOP----
while True:
    choice = show_menu()
    if choice.isdigit():
        if choice == "1":  # Add habit
            count = habits_dictionary()
            habits.extend(habits_adder(count))
            data[username]["habits"] = habits
            save_data(data)

        elif choice == "2":  # Log habit
            habits_logger(habits)
            data[username]["habits"] = habits
            save_data(data)

        elif choice == "3":  # Simple display
            simple_display(habits)

        elif choice == "4":  # Detailed display
            advanced_display(habits)

        elif choice == "5":  # Remove habit
            habit_remover(habits)
            data[username]["habits"] = habits
            save_data(data)

        elif choice == "6":  # Reset week
            progress_reseter(habits)
            data[username]["habits"] = habits
            save_data(data)

        elif choice == "7":  # Show quote
            random_quote()

        elif choice == "8":  # Exit
            print("Goodbye! Your progress has been saved.")
            data[username]["habits"] = habits
            save_data(data)
            exit()

        else:
            print("Menu choice should be between 1 and 8. Try again.\n")

    else:
        print("Menu choice should be numerical. Try again.\n")

