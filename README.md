# 👨‍💼 Day 13 – Employee Management System

A Python-based Employee Management System developed using **Object-Oriented Programming (OOP)** and **JSON file handling**. This application helps manage employee records, update employee information, calculate salaries, and maintain employee data.

## 🚀 Features

- ➕ Add new employees
- 📋 View all employees
- 🔍 Search employees by ID
- ✏️ Update employee details
- 🗑️ Delete employee records
- 💰 Calculate gross and net salary
- 💾 Automatically save and load employee records using JSON
- ⚠️ Input validation and error handling
- 🔒 Prevent duplicate employee IDs

## 🛠️ Technologies Used

- Python 3
- JSON
- Object-Oriented Programming (OOP)
- File Handling

## 🧠 Python Concepts Practiced

| Concept | Implementation |
|---|---|
| Classes & Objects | Person, Employee, EmployeeManagement |
| Inheritance | Employee inherits from Person |
| Encapsulation | Private employee ID |
| Constructors | `__init__()` |
| Properties | Access employee ID |
| Class Methods | `from_dict()` |
| File Handling | JSON read/write operations |
| Exception Handling | Invalid input and JSON errors |
| List Comprehension | Loading employee records |
| Methods | Employee CRUD operations |

## 📂 Project Structure

```text
Day_13_Employee_Management_System/
│
├── main.py
├── employees.json
└── README.md
```

**Note:** `employees.json` is automatically created when the application saves its first employee record.

## ⚙️ Installation & Execution

### 1. Clone the Repository

```bash
git clone https://github.com/simplelife277/Employee_Management_System
```

### 2. Navigate to the Project Folder

```bash
cd Day_13_Employee_Management_System
```

### 3. Run the Application

```bash
python main.py
```

No external Python packages are required.

## 🖥️ Application Menu

```text
=============================================
       EMPLOYEE MANAGEMENT SYSTEM
=============================================
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Employee Salary Details
7. Exit
=============================================
Enter your choice (1-7):
```

## 💰 Salary Calculation

The application calculates employee salary using:

**Gross Salary = Basic Salary + Allowances**

**Net Salary = Gross Salary - Deductions**

Example:

| Salary Component | Amount |
|---|---:|
| Basic Salary | ₹25,000 |
| Allowances | ₹5,000 |
| Gross Salary | ₹30,000 |
| Deductions | ₹2,000 |
| **Net Salary** | **₹28,000** |

## 💾 Data Storage

Employee information is stored in `employees.json`.

The application loads saved records when it starts and updates the JSON file whenever employee records are added, updated, or deleted.

## 🎯 Learning Outcomes

- Practised Object-Oriented Programming.
- Understood inheritance and encapsulation.
- Implemented CRUD operations (Create, Read, Update, Delete).
- Learned JSON data persistence.
- Practised salary calculations and input validation.
- Built a practical employee management application using Python.

## 👨‍💻 Developer

**Saravanan T.**

Python Backend Developer | Django Developer | Software Engineer

---

⭐ If you find this project useful, don't forget to star the repository!

**#Python #PythonProjects #EmployeeManagementSystem #OOP #JSON #CRUD #PythonDeveloper #FileHandling #LearningPython #GitHub**