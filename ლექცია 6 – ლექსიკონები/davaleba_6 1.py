my_dict = {
  "students": [
    {"id": 20, "name": "Giorgi", "age": 25},
    {"id": 25, "name": "Giorgi", "age": 23},
    {"id": 56, "name": "Nika", "age": 25},
    {"id": 100, "name": "Nika", "age": 22},
    {"id": 1232, "name": "Dato", "age": 22},
    {"id": 846723, "name": "Archili", "age": 32}
  ],
  "subjects": [
    {"id": 1, "name": "Math", "grades": {"20": "B", "25": "A", "56": "B", "100": "A", "1232": "C", "846723": "A"}},
    {"id": 2, "name": "Physics", "grades": {"20": "A", "25": "B", "56": "B", "100": "A", "1232": "C", "846723": "B"}},
    {"id": 3, "name": "English", "grades": {"20": "A", "25": "A", "56": "A", "100": "A", "1232": "B", "846723": "A"}},
    {"id": 4, "name": "Chemistry", "grades": {"20": "B", "25": "B", "56": "B", "100": "A", "1232": "A", "846723": "A"}},
    {"id": 5, "name": "History", "grades": {"20": "C", "25": "B", "56": "B", "100": "A", "1232": "A", "846723": "A"}},
  ]
}

# 1. Extract all student IDs and print them
student_ids = [str(student["id"]) for student in my_dict["students"]]
print(f"Students' IDs: {', '.join(student_ids)}")

# 2. The user inputs the desired ID
selected_id = input("Select a student ID: ")

# 3. Search for the selected student in the list
selected_student = None
for student in my_dict["students"]:
    if str(student["id"]) == selected_id:
        selected_student = student
        break

# 4. If the student is found, print their data and grades
if selected_student:
    print("\nStudent information:")
    print(f"ID: {selected_student['id']}, Name: {selected_student['name']}, Age: {selected_student['age']}")
    
    # Iterate through the subjects and extract the corresponding student's grade
    for subject in my_dict["subjects"]:
        subject_name = subject["name"]
        # The .get() method prevents an error if a student doesn't have a grade recorded
        grade = subject["grades"].get(selected_id, "N/A")
        print(f"Subject: {subject_name}, Grade: {grade}")
else:
    print("\nStudent with this ID was not found.")