class Person :
  def __init__(self, name, age, address) :
    self.name = name
    self.age = age
    self.address = address

  def display_info(self) :
    print("Name :", self.name)
    print("Age :", self.age)
    print("Address :", self.address)

class Student(Person) :
  def __init__(self, name, age, address, student_id, department) :
    super().__init__(name, age, address)
    self.student_id = student_id
    self.department = department

  def display_info(self) :
    super().display_info()
    print("Student ID :", self.student_id)
    print("Department :", self.department)

class Teacher(Person) :
  def __init__(self, name, age, address, employee_id, subject, salary) :
    super().__init__(name, age, address)
    self.employee_id = employee_id
    self.subject = subject
    self.salary = salary

  def display_info(self) :
    super().display_info()
    print("Employee ID :", self.employee_id)
    print("Subject :", self.subject)
    print("Salary :", self.salary)

person1 = Person("John Doe", 30, "123 Main St")
person1.display_info()

student1 = Student("Jane Doe", 20, "456 College Rd", "12345", "Computer Science")
student1.display_info()
person1.display_info()

teacher1 = Teacher("Mr. Smith", 45, "789 School Ln", "ABC123", "Mathematics", 50000)
teacher1.display_info()
person1.display_info()