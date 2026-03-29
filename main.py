import os
import json
from datetime import datetime

DATA_FILE = "students.json"

def load_students():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_students(students):
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=4)

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+ (Outstanding)"
    elif percentage >= 75:
        return "A  (Excellent)"
    elif percentage >= 60:
        return "B  (Good)"
    elif percentage >= 50:
        return "C  (Average)"
    elif percentage >= 40:
        return "D  (Pass)"
    else:
        return "F  (Fail)"

def get_marks_input(subject):
    while True:
        try:
            marks = float(input(f"  Enter marks for {subject} (out of 100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("  Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("  Invalid input. Please enter a number.")

def add_student():
    print("\n--- Add New Student ---")
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll number cannot be empty.")
        return

    subjects = [
        "Mathematics",
        "Physics",
        "Chemistry",
        "Computer Science",
        "English"
    ]

    print(f"\nEnter marks for {name}:")
    marks_list = []
    for subject in subjects:
        marks = get_marks_input(subject)
        marks_list.append({"subject": subject, "marks": marks})

    total = sum(m["marks"] for m in marks_list)
    percentage = total / len(subjects)
    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks_list,
        "total": total,
        "percentage": round(percentage, 2),
        "grade": grade,
        "date_added": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    students = load_students()
    students.append(student)
    save_students(students)

    print(f"\n✓ Student '{name}' added successfully!")
    print_student_result(student)

def print_student_result(student):
    print("\n" + "=" * 50)
    print(f"  RESULT CARD")
    print("=" * 50)
    print(f"  Name        : {student['name']}")
    print(f"  Roll No     : {student['roll']}")
    print(f"  Date        : {student['date_added']}")
    print("-" * 50)
    print(f"  {'Subject':<20} {'Marks':>10}/100")
    print("-" * 50)
    for m in student["marks"]:
        print(f"  {m['subject']:<20} {m['marks']:>10}")
    print("-" * 50)
    print(f"  {'Total':<20} {student['total']:>10}/{len(student['marks']) * 100}")
    print(f"  {'Percentage':<20} {student['percentage']:>9}%")
    print(f"  {'Grade':<20} {student['grade']:>10}")
    print("=" * 50)

def view_all_students():
    students = load_students()
    if not students:
        print("\nNo student records found.")
        return

    print(f"\n--- All Students ({len(students)} records) ---")
    print(f"{'No.':<5} {'Name':<20} {'Roll':<12} {'Percentage':>12} {'Grade':<20}")
    print("-" * 70)
    for i, s in enumerate(students, 1):
        print(f"{i:<5} {s['name']:<20} {s['roll']:<12} {s['percentage']:>11}% {s['grade']:<20}")

def search_student():
    students = load_students()
    if not students:
        print("\nNo student records found.")
        return

    query = input("\nEnter student name or roll number to search: ").strip().lower()
    results = [s for s in students if query in s["name"].lower() or query in s["roll"].lower()]

    if not results:
        print("No matching student found.")
    else:
        for student in results:
            print_student_result(student)

def delete_student():
    students = load_students()
    if not students:
        print("\nNo student records found.")
        return

    roll = input("\nEnter roll number of student to delete: ").strip()
    updated = [s for s in students if s["roll"] != roll]

    if len(updated) == len(students):
        print("No student found with that roll number.")
    else:
        save_students(updated)
        print(f"Student with roll number '{roll}' deleted successfully.")

def show_statistics():
    students = load_students()
    if not students:
        print("\nNo student records found.")
        return

    percentages = [s["percentage"] for s in students]
    highest = max(students, key=lambda s: s["percentage"])
    lowest = min(students, key=lambda s: s["percentage"])
    average = sum(percentages) / len(percentages)

    print("\n--- Class Statistics ---")
    print(f"  Total Students  : {len(students)}")
    print(f"  Class Average   : {round(average, 2)}%")
    print(f"  Highest Score   : {highest['name']} ({highest['percentage']}%)")
    print(f"  Lowest Score    : {lowest['name']} ({lowest['percentage']}%)")

    passed = sum(1 for s in students if s["percentage"] >= 40)
    failed = len(students) - passed
    print(f"  Passed          : {passed}")
    print(f"  Failed          : {failed}")

def main():
    print("\n========================================")
    print("   STUDENT RESULT MANAGEMENT SYSTEM")
    print("========================================")

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Class Statistics")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            show_statistics()
        elif choice == "6":
            print("\nThank you for using Student Result Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
