# Submitted by: YASH KAUSHIK
# Date: 2025-10-23
# Project: Daily Calorie Tracker CLI

# Welcome message and short description
print("Welcome to the Daily Calorie Tracker!")
print("This tool helps you log your meals and track total calorie intake.\n")



# Input & Data Collection

n= int(input("How many meals? "))
meals=[]
calories=[]
for i in range(1,n+1):
    meal_name=input(f"Enter the name of meal-{i}: ")
    meal_cal=int(input(f"Enter calories for {meal_name}: "))
    meals.append(meal_name)
    calories.append(meal_cal)


# Calorie Calculations

total=sum(calories)
avg=total/len(calories)
daily_lim=int(input("\nEnter your daily calorie limit: "))


# Exceed Limit Warning System

print("")
if total>daily_lim:
    print("WARNING !!: You have exceeded your daily calorie limit!")
else:
    print("Good job! You are within your daily calorie limit.")


# Formatted Output

print("\nMeal Name\tCalories")
print("---------------------------")
for i in range(n):
    print(f"{meals[i]}:\t{calories[i]}")
print("---------------------------")
print(f"Total:\t\t{total}")
print(f"Average:\t{avg}")


# Save Session Log to File

s=input("\nDo you want to save this session log to a file? (y/n): ")
if s.lower()=="y":
    from datetime import datetime
    timestamp=datetime.now()
    with open("calorie_log.txt", "w") as file:
        file.write(f"Calorie Tracker Session - {timestamp}\n")
        file.write("---------------------------\n")
        for i in range(n):
            file.write(f"{meals[i]}:\t{calories[i]}\n")
        file.write(f"Total calories: {total}\n")
        file.write(f"Average calories: {avg}\n")
        if total>daily_lim:
            file.write("Status: Exceeded daily limit\n")
        else:
            file.write("Status: Within daily limit\n")
    print("Session log saved to calorie_log.txt")