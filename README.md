# Student Result Management System

A command-line based Student Result Management System built using Python. This project allows users to manage student academic records — add students, view results, search records, and generate class statistics.

## Features

- Add new student with marks for 5 subjects
- Automatic grade and percentage calculation
- View all student records in a tabular format
- Search student by name or roll number
- Delete student record
- Class statistics — average, highest scorer, pass/fail count
- Data stored persistently in a local JSON file

## Grade System

| Percentage | Grade |
|------------|-------|
| 90% and above | A+ Outstanding |
| 75% - 89% | A Excellent |
| 60% - 74% | B Good |
| 50% - 59% | C Average |
| 40% - 49% | D Pass |
| Below 40% | F Fail |

## Technologies Used

- Python 3
- JSON (for data storage)
- OS and DateTime modules (standard library)

## How to Run

1. Make sure Python 3 is installed on your system
2. Clone this repository
   ```
   git clone https://github.com/your-username/student-result-management-system.git
   ```
3. Navigate to the project folder
   ```
   cd student-result-management-system
   ```
4. Run the program
   ```
   python main.py
   ```

## Project Structure

```
student-result-management-system/
│
├── main.py          # Main application file
├── students.json    # Auto-generated data file (created on first run)
└── README.md        # Project documentation
```

## Sample Output

```
========================================
   STUDENT RESULT MANAGEMENT SYSTEM
========================================

--- MAIN MENU ---
1. Add New Student
2. View All Students
3. Search Student
4. Delete Student
5. Class Statistics
6. Exit

==================================================
  RESULT CARD
==================================================
  Name        : Rahul Sharma
  Roll No     : 2200001
  Date        : 28-03-2026 14:30
--------------------------------------------------
  Subject              Marks/100
--------------------------------------------------
  Mathematics             85
  Physics                 72
  Chemistry               68
  Computer Science        91
  English                 76
--------------------------------------------------
  Total                392/500
  Percentage           78.4%
  Grade                   A  (Excellent)
==================================================
```

## What I Learned

- File handling in Python using JSON
- Functions and modular programming
- Input validation and error handling
- Working with lists and dictionaries
- Building a menu-driven console application

## Author

- **Svara Srivastava**
- B.Tech Computer Science Engineering
- AKTU Affiliated College
