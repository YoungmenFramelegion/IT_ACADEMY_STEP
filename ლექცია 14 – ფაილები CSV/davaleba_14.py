import csv

filename = "students.csv"

students = [
  {'id': 8, 'name': 'Nika', 'age': 19, 'grade': 'B', 'subject_name': 'Physic', 'mark': 87},
  {'id': 19, 'name': 'Nuca', 'age': 18, 'grade': 'B', 'subject_name': 'Mathematic', 'mark': 84},
  {'id': 11, 'name': 'Archil', 'age': 21, 'grade': 'C', 'subject_name': 'Mathematic', 'mark': 74},
  {'id': 25, 'name': 'Nino', 'age': 20, 'grade': 'A', 'subject_name': 'Informatic', 'mark': 95},
  {'id': 22, 'name': 'Giga', 'age': 20, 'grade': 'A', 'subject_name': 'Biology', 'mark': 81},
  {'id': 31, 'name': 'Lana', 'age': 22, 'grade': 'B', 'subject_name': 'Geography', 'mark': 88},
  {'id': 3, 'name': 'Nino', 'age': 23, 'grade': 'B', 'subject_name': 'Informatic', 'mark': 85},
]

def get_id(student):
    return int(student['id'])

def write_to_csv(file_name, data):
    data.sort(key=get_id)
    fieldnames = ['id', 'name', 'age', 'grade', 'subject_name', 'mark']
    
    with open(file_name, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in data:
            writer.writerow(row)

write_to_csv(filename, students)


# 1.
def add_student(file_name, student_data):
    rows = []
    try:
        with open(file_name, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
    except FileNotFoundError:
        pass
    
    rows.append(student_data)
    write_to_csv(file_name, rows)


# 2.
def read_students(file_name, student_id=None):
    results = []
    try:
        with open(file_name, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if student_id == None or str(row['id']) == str(student_id):
                    results.append(row)
    except FileNotFoundError:
        print("ფაილი ვერ მოიძებნა.")
        
    return results


# 3.
def average_mark_by_subject(file_name):
    subject_marks = {}
    
    with open(file_name, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            subject = row['subject_name']
            mark = float(row['mark'])
            
            if subject not in subject_marks:
                subject_marks[subject] = []
                
            subject_marks[subject].append(mark)
            
    averages = {}
    for sub in subject_marks:
        marks_list = subject_marks[sub]
        avg = sum(marks_list) / len(marks_list)
        averages[sub] = round(avg, 2)
        
    return averages


# 4.
def update_student_mark(file_name, student_id, subject_name, new_mark):
    rows = []
    try:
        with open(file_name, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if str(row['id']) == str(student_id) and row['subject_name'] == subject_name:
                    row['mark'] = str(new_mark)
                rows.append(row)
                
        write_to_csv(file_name, rows)
    except FileNotFoundError:
        print("ფაილი ვერ მოიძებნა.")


# 5.
new_student = {
  'id': 5,
  'name': 'Demetre',
  'age': 18,
  'grade': 'A',
  'subject_name': 'Informatic',
  'mark': 94
}

add_student(filename, new_student)