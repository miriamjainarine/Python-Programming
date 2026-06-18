"""
Personal Fitness Tracker
Author: Miriam
Date: 2026-06-17
Tier: Advanced (Base + Intermediate + Advanced)

===========================================================
TESTING & QUALITY — REQUIRED TEST CASES (FROM ASSIGNMENT)
===========================================================

BASE LEVEL TEST CASES
---------------------
Calories / Duration      Expected Rate     Expected Intensity
180 cal, 45 min          4.0 cal/min       Low
300 cal, 40 min          7.5 cal/min       Moderate
320 cal, 30 min          10.7 cal/min      High
250 cal, 50 min          5.0 cal/min       Moderate   (boundary)
200 cal, 20 min          10.0 cal/min      High       (boundary)

INTERMEDIATE TEST CASES
-----------------------
• Type "done" immediately → Program should exit with no-workouts message.
• Log exactly one workout → Summary should still display correctly.
• Log three workouts where highest calories is NOT first → best workout correct.
• Log two workouts with identical calories → first one returned as best.
• calculate_average() must match hand calculations.

ADVANCED TEST CASES
-------------------
• Increasing calories (200, 250, 300) → Trend: "Improving"
• Decreasing calories (400, 300, 200) → Trend: "Declining"
• Mixed pattern (300, 200, 350) → Trend: "Mixed"
• Only one workout → Trend: "Not enough data"
• Goal below total calories → Goal reached message
• Goal above total calories → Shortfall message
• format_workout_row() must align columns consistently
===========================================================

"""

# ----------------------------------------------------------
# Function 1: Calculate calories burned per minute
# ----------------------------------------------------------
def calories_per_minute(calories, duration):
    rate = calories / duration
    return round(rate, 1)

# ----------------------------------------------------------
# Function 2: Determine workout intensity
# ----------------------------------------------------------
def get_intensity(rate):

    if rate < 5.0:
        return "Low"

    elif rate < 10.0:
        return "Moderate"

    else:
        return "High"


# ----------------------------------------------------------
# Function 3: Calculate total of a list
# ----------------------------------------------------------
def calculate_total(values):

    total = 0

    for value in values:
        total += value

    return total


# ----------------------------------------------------------
# Function 4: Calculate average of a list
# ----------------------------------------------------------
def calculate_average(values):

    if len(values) == 0:
        return 0

    total = calculate_total(values)

    return round(total / len(values), 1)


# ----------------------------------------------------------
# Function 5: Find workout with highest calories burned
# ----------------------------------------------------------
def find_best_workout(names, calories_list):

    best_index = 0

    for index in range(1, len(calories_list)):

        if calories_list[index] > calories_list[best_index]:
            best_index = index

    return names[best_index]


# ----------------------------------------------------------
# Advanced Function: Goal checker
# ----------------------------------------------------------
def check_goal(total_calories, goal):

    if total_calories >= goal:
        return f"Goal reached! You burned {total_calories} calories."

    else:
        difference = goal - total_calories
        return (
            f"{difference} calories short of your "
            f"{goal}-calorie goal."
        )


# ----------------------------------------------------------
# Advanced Function: Format workout row
# ----------------------------------------------------------
def format_workout_row(name, duration, calories, width=20):

    rate = calories_per_minute(calories, duration)
    intensity = get_intensity(rate)

    return (
        f"{name:<{width}}"
        f"{duration:<10}"
        f"{calories:<10}"
        f"{str(rate) + ' c/m':<12}"
        f"{intensity}"
    )


# ----------------------------------------------------------
# Advanced Function: Print workout table
# ----------------------------------------------------------
def print_workout_table(names, durations, calories_list):

    print("\n===== Workout Table =====")

    print(
        f"{'Workout':<20}"
        f"{'Duration':<10}"
        f"{'Calories':<10}"
        f"{'Rate':<12}"
        f"Intensity"
    )

    print("-" * 70)

    for index in range(len(names)):

        print(
            format_workout_row(
                names[index],
                durations[index],
                calories_list[index]
            )
        )


# ----------------------------------------------------------
# Advanced Function: Analyze workout trend
# ----------------------------------------------------------
def analyze_trend(calories_list):

    if len(calories_list) < 2:
        return "Not enough data"

    increases = 0
    decreases = 0

    for index in range(1, len(calories_list)):

        if calories_list[index] > calories_list[index - 1]:
            increases += 1

        elif calories_list[index] < calories_list[index - 1]:
            decreases += 1

    if decreases == 0:
        return "Improving"

    elif increases == 0:
        return "Declining"

    else:
        return "Mixed"


# ==========================================================
# Main Program
# ==========================================================

print("=" * 60)
print("        Welcome to the Personal Fitness Tracker")
print("=" * 60)

# User enters calorie goal
goal = int(input("Enter your daily calorie burn goal: "))

# Parallel lists
workout_names = []
workout_durations = []
workout_calories = []

print("\nEnter your workout information.")
print("Type 'done' as the workout name when finished.\n")

# ----------------------------------------------------------
# Workout Collection Loop
# ----------------------------------------------------------
while True:

    workout_name = input("Workout name: ")

    if workout_name.lower() == "done":
        break

    duration = int(input("Duration (minutes): "))
    calories = int(input("Calories burned: "))

    # Store values in parallel lists
    workout_names.append(workout_name)
    workout_durations.append(duration)
    workout_calories.append(calories)

    # Calculate workout statistics
    rate = calories_per_minute(calories, duration)
    intensity = get_intensity(rate)

    # Display workout result
    print(
        f"Result: {workout_name} | "
        f"{duration} min | "
        f"{calories} cal | "
        f"{rate} cal/min | "
        f"Intensity: {intensity}"
    )

    print()


# ----------------------------------------------------------
# Handle No Workouts Entered
# ----------------------------------------------------------
if len(workout_names) == 0:

    print("\nNo workouts were logged.")
    print("Program ended.")

else:

    # Display workout table
    print_workout_table(
        workout_names,
        workout_durations,
        workout_calories
    )

    # Calculate session statistics
    total_workouts = len(workout_names)

    total_calories = calculate_total(workout_calories)

    average_calories = calculate_average(
        workout_calories
    )

    average_duration = calculate_average(
        workout_durations
    )

    best_workout = find_best_workout(
        workout_names,
        workout_calories
    )

    trend = analyze_trend(workout_calories)

    goal_status = check_goal(
        total_calories,
        goal
    )

    # ------------------------------------------------------
    # Session Summary
    # ------------------------------------------------------
    print("\n===== Session Summary =====")

    print(f"Workouts logged : {total_workouts}")
    print(f"Total calories  : {total_calories}")
    print(f"Avg calories    : {average_calories}")
    print(f"Avg duration    : {average_duration} min")
    print(f"Best workout    : {best_workout}")
    print(f"Effort trend    : {trend}")
    print(f"Goal check      : {goal_status}")

    print("=" * 35)

    print("\nAll workouts logged. Great job staying active!")
