# Project 1: Student Record Management System (OOP & JSON)

## Algorithm

1. Start the program.
2. Import the `json` and `os` modules.
3. Define a `Student` class with `student_id`, `name`, `course`, and `score` attributes.
4. Define a `StudentManagement` class.
5. Check whether the student records file (`students.json`) exists.
6. Load existing student records from the JSON file.
7. Display the application menu.
8. Accept the user's choice:
   - If **Add Student**, collect student information, create a `Student` object, and save to the JSON file.
   - If **View Students**, display all saved records.
   - If **Search Student**, search using `student_id`.
9. Repeat until the user selects **Exit**.
10. Stop the program.

## Pseudocode

```text
BEGIN

CLASS Student
    ATTRIBUTES student_id, name, course, score

    METHOD Constructor
        INITIALISE student attributes
    END METHOD
END CLASS

CLASS StudentManagement
    METHOD LoadRecords
        IF JSON file exists THEN
            OPEN file
            READ student records
            CLOSE file
        ELSE
            INITIALISE empty list
        END IF
    END METHOD

    METHOD SaveRecords
        OPEN JSON file in write mode
        WRITE student records
        CLOSE file
    END METHOD

    METHOD AddStudent
        INPUT student_id, name, course, score
        CREATE Student object
        ADD object to student records
        CALL SaveRecords
    END METHOD

    METHOD ViewStudents
        FOR each student in records
            DISPLAY student information
        END FOR
    END METHOD

    METHOD SearchStudent
        INPUT student_id
        SEARCH student records
        DISPLAY matching student
    END METHOD
END CLASS
```
