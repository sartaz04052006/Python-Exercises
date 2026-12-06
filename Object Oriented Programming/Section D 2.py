class Employee :
    def __init__(self, employee_id, employee_name, basic_salary, allowance, deducation) :
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deducation = deducation

    def calculate_gross_salary(self) :
        return self.basic_salary + self.allowance

    def calculate_net_salary(self) :
        gross_salary = self.calculate_gross_salary()
        return gross_salary - self.deducation

    def display_salary_details(self) :
        gross_salary = self.calculate_gross_salary()
        net_salary = self.calculate_net_salary()

        print("\n--- Salary Details ---")
        print("Employee ID:", self.employee_id)
        print("Employee Name:", self.employee_name)
        print("Basic Salary: Tk.", self.basic_salary)
        print("Allowance: Tk.", self.allowance)
        print("Deducation: Tk.", self.deducation)
        print("Gross Salary: Tk.", gross_salary)
        print("Net Salary: Tk.", net_salary)

# --- Demonstration ---
# Create an employee object
employee1 = Employee("E001", "John Doe", 50000, 10000, 5000)
# Display salary details
employee1.display_salary_details()
employee2 = Employee("E002", "Jane Smith", 60000, 15000, 7000)
# Display salary details
employee2.display_salary_details()
employee3 = Employee("E003", "Alice Johnson", 55000, 12000, 6000)
# Display salary details
employee3.display_salary_details()

higest_net_salary = max(employee1.calculate_net_salary(), employee2.calculate_net_salary(), employee3.calculate_net_salary())
if higest_net_salary == employee1.calculate_net_salary() :
    print("\nEmployee with the highest net salary is:", employee1.employee_name, "with Tk.", higest_net_salary)
elif higest_net_salary == employee2.calculate_net_salary() :
    print("\nEmployee with the highest net salary is:", employee2.employee_name, "with Tk.", higest_net_salary)
else :
    print("\nEmployee with the highest net salary is:", employee3.employee_name, "with Tk.", higest_net_salary)

employee_list = [employee1, employee2, employee3]
# Sort employees by net salary in descending order
sorted_employees = sorted(employee_list, key=lambda emp: emp.calculate_net_salary(), reverse=True)
print("\n--- Employees Sorted by Net Salary (Descending Order) ---")
for emp in sorted_employees :
    print("Employee Name:", emp.employee_name, "| Net Salary: Tk.", emp.calculate_net_salary())

employee_name = input("\nEnter employee name to search: ")
found = False
for emp in employee_list :
    if emp.employee_name.lower() == employee_name.lower() :
        print("\nEmployee Found!")
        emp.display_salary_details()
        found = True
        break
if not found :
    print("\nEmployee not found.")
