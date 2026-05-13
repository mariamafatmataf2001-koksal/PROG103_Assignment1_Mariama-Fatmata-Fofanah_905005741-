# Student Record Management System
# Course: PROG103 | Student:

import json
import os

# CONSTANTS
DATA_FILE = "students.json"

# GLOBAL DATA - List of dictionaries
students = []


# FUNCTION 1: Load data from file - FILE HANDLING
def load_data():
    """Load student records from JSON file. Returns list of dicts."""
    global students
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            students = json.load(f)
    else:
        students = []


# FUNCTION 2: Save data to file
def save_data():
    """Save student records to JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(students, f, indent=2)


# FUNCTION 3: Add student - INPUT, DECISION, DATA TYPES
def add_student():
    print("\n--- ADD NEW STUDENT ---")
    try:
        student_id = input("Enter Student ID: ").strip()

        # DECISION: Check if ID exists
        if any(s['id'] == student_id for s in students):
            print("Error: Student ID already exists!")
            return

        name = input("Enter Name: ").strip().title()
        age = int(input("Enter Age: "))
        course = input("Enter Course: ").strip().title()
        gpa = float(input("Enter GPA 0.0-4.0: "))

        # DECISION: Validate input
        if age <= 0 or age > 100:
            print("Error: Invalid age!")
            return
        if gpa < 0.0 or gpa > 4.0:
            print("Error: GPA must be between 0.0 and 4.0!")
            return

        # Create student record - DICTIONARY data type
        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "course": course,
            "gpa": gpa
        }
        students.append(student)
        save_data()
        print(f"\nSuccess: Student {name} added!")

    except ValueError:
        print("Error: Invalid input. Use numbers for age and GPA.")


# FUNCTION 4: View all students - ITERATION, FORMATTED OUTPUT
def view_students():
    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "=" * 80)
    print("ALL STUDENT RECORDS".center(80))
    print("=" * 80)
    print(f"{'ID':<12} {'Name':<20} {'Age':<6} {'Course':<20} {'GPA':<6}")
    print("-" * 80)

    # ITERATION: Loop through list
    for s in students:
        print(f"{s['id']:<12} {s['name']:<20} {s['age']:<6} {s['course']:<20} {s['gpa']:<6.2f}")

    print("=" * 80)
    print(f"Total Students: {len(students)}")


# FUNCTION 5: Search student - DECISION, ITERATION
def search_student():
    search_id = input("\nEnter Student ID to search: ").strip()

    # ITERATION + DECISION
    for s in students:
        if s['id'] == search_id:
            print("\n--- STUDENT FOUND ---")
            print(f"ID:     {s['id']}")
            print(f"Name:   {s['name']}")
            print(f"Age:    {s['age']}")
            print(f"Course: {s['course']}")
            print(f"GPA:    {s['gpa']:.2f}")

            # DECISION: GPA grade
            if s['gpa'] >= 3.5:
                grade = "First Class"
            elif s['gpa'] >= 3.0:
                grade = "Second Class Upper"
            elif s['gpa'] >= 2.5:
                grade = "Second Class Lower"
            elif s['gpa'] >= 2.0:
                grade = "Pass"
            else:
                grade = "Fail"
            print(f"Grade:  {grade}")
            return

    print("Error: Student ID not found.")


# FUNCTION 6: Update student - DECISION, INPUT VALIDATION
def update_student():
    update_id = input("\nEnter Student ID to update: ").strip()

    for s in students:
        if s['id'] == update_id:
            print(f"\nUpdating {s['name']}. Leave blank to keep current value.")

            new_name = input(f"New Name [{s['name']}]: ").strip()
            if new_name:
                s['name'] = new_name.title()

            new_course = input(f"New Course [{s['course']}]: ").strip()
            if new_course:
                s['course'] = new_course.title()

            new_gpa = input(f"New GPA [{s['gpa']}]: ").strip()
            if new_gpa:
                try:
                    gpa_val = float(new_gpa)
                    if 0.0 <= gpa_val <= 4.0:
                        s['gpa'] = gpa_val
                    else:
                        print("Invalid GPA. Keeping old value.")
                except ValueError:
                    print("Invalid input. Keeping old value.")

            save_data()
            print("Student record updated successfully!")
            return

    print("Error: Student ID not found.")


# FUNCTION 7: Delete student - DECISION, LIST OPERATION
def delete_student():
    delete_id = input("\nEnter Student ID to delete: ").strip()

    for i, s in enumerate(students):
        if s['id'] == delete_id:
            confirm = input(f"Delete {s['name']}? y/n: ").strip().lower()
            if confirm == 'y':
                students.pop(i)
                save_data()
                print("Student deleted successfully!")
            return

    print("Error: Student ID not found.")


# FUNCTION 8: Main menu - SEQUENCE, ITERATION, DECISION
def main():
    load_data()
    print("\n" + "=" * 50)
    print("STUDENT RECORD MANAGEMENT SYSTEM".center(50))
    print("=" * 50)

    # ITERATION: Main loop
    while True:
        print("\n1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter choice 1-6: ").strip()

        # DECISION STRUCTURE
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            save_data()
            print("\nData saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1-6.")


# Run program
if __name__ == "__main__":
    main()