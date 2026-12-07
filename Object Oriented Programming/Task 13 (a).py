class Student :
    def __init__(self, student_name, student_id, department, CGPA) :
        self.student_name = student_name
        self.student_id = student_id
        self.department = department
        self.CGPA = CGPA

    def display_student_info(self) :
        print("Student Name :", self.student_name)
        print("Student ID :", self.student_id)
        print("Department :", self.department)
        print("CGPA :", self.CGPA)
        print("-" * 30)

student1 = Student("MD. Samsul Alam Taki", "2022-1-60-001", "Software Engineering", 3.75)
student2 = Student("MD. Maher Al Haque", "2022-1-60-002", "Software Engineering", 3.85)
student3 = Student("Sreeporna Bhattacharjoe", "2022-1-60-003", "Software Engineering", 3.90)

print("--- Student Information ---")
student1.display_student_info()
student2.display_student_info()
student3.display_student_info()