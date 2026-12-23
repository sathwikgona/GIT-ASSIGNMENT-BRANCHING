class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

    def display(self):
        print("Student ID:", self.student_id)
        print("Student Name:", self.name)
print("new student added")