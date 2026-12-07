class Employee :
  def __init__(self, employee_name, employee_id, salary, designation) :
    self.employee_name = employee_name
    self.employee_id = employee_id
    self.salary = salary
    self.designation = designation

  def calculate_annual_salary(self) :
    self.annual_salary = self.salary * 12
    return self.annual_salary
  def calculate_salary_increment(self) :
    self.salary_increment = self.salary * 0.1
    return self.salary_increment
  def display_employee_info(self) :
    print("Employee Name :", self.employee_name)
    print("Employee ID :", self.employee_id)
    print("Salary :", self.salary)
    print("Designation :", self.designation)
    print("Annual Salary :", self.calculate_annual_salary())
    print("Salary Increment :", self.calculate_salary_increment())
    print("-" * 30)

employee1 = Employee("MD. Samsul Alam Taki", "E101", 50000, "Software Engineer")
employee2 = Employee("MD. Maher Al Haque", "E102", 60000, "Software Engineer")
employee3 = Employee("Sreeporna Bhattacharjee", "E103", 55000, "Software Engineer")

employee1.display_employee_info()
employee2.display_employee_info()
employee3.display_employee_info()