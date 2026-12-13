
# DAY 13 - EMPLOYEE MANAGEMENT SYSTEM

import json
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "employees.json")


# ==========================================
# BASE CLASS - PERSON
# ==========================================

class Person:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


# ==========================================
# EMPLOYEE CLASS - INHERITANCE
# ==========================================

class Employee(Person):

    def __init__(
        self, employee_id, name, phone,
        department, designation, basic_salary,
        allowances, deductions
    ):
        super().__init__(name, phone)

        self.__employee_id = employee_id
        self.department = department
        self.designation = designation
        self.basic_salary = basic_salary
        self.allowances = allowances
        self.deductions = deductions

    @property
    def employee_id(self):
        return self.__employee_id

    def calculate_gross_salary(self):
        return self.basic_salary + self.allowances

    def calculate_net_salary(self):
        return self.calculate_gross_salary() - self.deductions

    def display_details(self):

        print("\nEmployee ID:", self.employee_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Department:", self.department)
        print("Designation:", self.designation)
        print("Basic Salary: Rs.", self.basic_salary)
        print("Allowances: Rs.", self.allowances)
        print("Deductions: Rs.", self.deductions)
        print("Gross Salary: Rs.", self.calculate_gross_salary())
        print("Net Salary: Rs.", self.calculate_net_salary())

    def to_dict(self):

        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "phone": self.phone,
            "department": self.department,
            "designation": self.designation,
            "basic_salary": self.basic_salary,
            "allowances": self.allowances,
            "deductions": self.deductions
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            data["employee_id"],
            data["name"],
            data["phone"],
            data["department"],
            data["designation"],
            data["basic_salary"],
            data["allowances"],
            data["deductions"]
        )


# ==========================================
# EMPLOYEE MANAGEMENT CLASS
# ==========================================

class EmployeeManagement:

    def __init__(self):

        self.employees = []
        self.load_data()

    # LOAD DATA

    def load_data(self):

        if os.path.exists(DATA_FILE):

            try:
                with open(DATA_FILE, "r") as file:
                    data = json.load(file)

                self.employees = [
                    Employee.from_dict(item) for item in data
                ]

            except (json.JSONDecodeError, OSError, KeyError, TypeError):
                print("Warning: Could not load employee data.")

    # SAVE DATA

    def save_data(self):

        with open(DATA_FILE, "w") as file:

            json.dump(
                [employee.to_dict() for employee in self.employees],
                file,
                indent=4
            )

    # INPUT HELPERS

    def get_non_empty_input(self, message):

        while True:

            value = input(message).strip()

            if value:
                return value

            print("This field cannot be empty!")

    def get_salary(self, message):

        while True:

            try:
                amount = float(input(message))

                if amount < 0:
                    print("Salary cannot be negative!")
                    continue

                return round(amount, 2)

            except ValueError:
                print("Please enter a valid number!")

    # ADD EMPLOYEE

    def add_employee(self):

        print("\n--- ADD EMPLOYEE ---")

        employee_id = self.get_non_empty_input("Enter Employee ID: ")

        if any(
            emp.employee_id == employee_id
            for emp in self.employees
        ):
            print("Employee ID already exists!")
            return

        name = self.get_non_empty_input("Enter Name: ")
        phone = self.get_non_empty_input("Enter Phone: ")
        department = self.get_non_empty_input("Enter Department: ")
        designation = self.get_non_empty_input("Enter Designation: ")

        basic_salary = self.get_salary("Enter Basic Salary: Rs. ")
        allowances = self.get_salary("Enter Allowances: Rs. ")
        deductions = self.get_salary("Enter Deductions: Rs. ")

        if deductions > basic_salary + allowances:
            print("Deductions cannot exceed gross salary!")
            return

        employee = Employee(
            employee_id,
            name,
            phone,
            department,
            designation,
            basic_salary,
            allowances,
            deductions
        )

        self.employees.append(employee)
        self.save_data()

        print("\nEmployee added successfully!")

    # VIEW EMPLOYEES

    def view_employees(self):

        print("\n--- ALL EMPLOYEES ---")

        if not self.employees:
            print("No employees found!")
            return

        for employee in self.employees:
            print("\n" + "-" * 40)
            employee.display_details()

    # SEARCH EMPLOYEE

    def search_employee(self):

        print("\n--- SEARCH EMPLOYEE ---")

        employee_id = input("Enter Employee ID: ").strip()

        employee = next(
            (
                emp for emp in self.employees
                if emp.employee_id == employee_id
            ),
            None
        )

        if employee:
            print("\nEmployee Found!")
            employee.display_details()
        else:
            print("Employee not found!")

    # UPDATE EMPLOYEE

    def update_employee(self):

        print("\n--- UPDATE EMPLOYEE ---")

        employee_id = input("Enter Employee ID: ").strip()

        employee = next(
            (
                emp for emp in self.employees
                if emp.employee_id == employee_id
            ),
            None
        )

        if employee is None:
            print("Employee not found!")
            return

        print("\nLeave a field empty to keep its current value.")

        name = input(f"Enter Name [{employee.name}]: ").strip()
        phone = input(f"Enter Phone [{employee.phone}]: ").strip()
        department = input(
            f"Enter Department [{employee.department}]: "
        ).strip()
        designation = input(
            f"Enter Designation [{employee.designation}]: "
        ).strip()

        if name:
            employee.name = name

        if phone:
            employee.phone = phone

        if department:
            employee.department = department

        if designation:
            employee.designation = designation

        print("\nEmployee details updated successfully!")
        self.save_data()

    # DELETE EMPLOYEE

    def delete_employee(self):

        print("\n--- DELETE EMPLOYEE ---")

        employee_id = input("Enter Employee ID: ").strip()

        employee = next(
            (
                emp for emp in self.employees
                if emp.employee_id == employee_id
            ),
            None
        )

        if employee is None:
            print("Employee not found!")
            return

        confirm = input(
            f"Delete employee {employee.name}? (yes/no): "
        ).strip().lower()

        if confirm == "yes":

            self.employees.remove(employee)
            self.save_data()

            print("Employee deleted successfully!")

        else:
            print("Delete cancelled.")

    # SALARY DETAILS

    def salary_details(self):

        print("\n--- EMPLOYEE SALARY DETAILS ---")

        employee_id = input("Enter Employee ID: ").strip()

        employee = next(
            (
                emp for emp in self.employees
                if emp.employee_id == employee_id
            ),
            None
        )

        if employee is None:
            print("Employee not found!")
            return

        print("\nEmployee:", employee.name)
        print("Basic Salary: Rs.", employee.basic_salary)
        print("Allowances: Rs.", employee.allowances)
        print("Gross Salary: Rs.", employee.calculate_gross_salary())
        print("Deductions: Rs.", employee.deductions)
        print("Net Salary: Rs.", employee.calculate_net_salary())

    # MAIN MENU

    def menu(self):

        while True:

            print("\n" + "=" * 45)
            print("       EMPLOYEE MANAGEMENT SYSTEM")
            print("=" * 45)

            print("1. Add Employee")
            print("2. View All Employees")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Employee Salary Details")
            print("7. Exit")

            print("=" * 45)

            choice = input("Enter your choice (1-7): ").strip()

            if choice == "1":
                self.add_employee()

            elif choice == "2":
                self.view_employees()

            elif choice == "3":
                self.search_employee()

            elif choice == "4":
                self.update_employee()

            elif choice == "5":
                self.delete_employee()

            elif choice == "6":
                self.salary_details()

            elif choice == "7":
                print("Thank you for using Employee Management System!")
                break

            else:
                print("Invalid choice! Please try again.")


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app = EmployeeManagement()
    app.menu()
