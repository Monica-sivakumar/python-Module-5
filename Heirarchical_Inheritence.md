# Hierarchical Inheritance in Python

This Python project demonstrates **Hierarchical Inheritance** using a base class `Details` and two derived classes `Employee` and `Patient`. The program collects and displays details for both employees and patients.

## 🎯 Aim

To write a Python program that uses **Hierarchical Inheritance** to input and display **Employee** and **Patient** details.

## 📘 Description

- **Base Class:** `Details`
  - Stores common attributes: `name`, `age`
  - Provides methods: `getName()`, `getAge()`

- **Derived Class 1:** `Employee`
  - Inherits from `Details`
  - Adds: `employee_id`, `department`
  - Method: `getEmployeeDetails()`

- **Derived Class 2:** `Patient`
  - Inherits from `Details`
  - Adds: `patient_id`, `disease`
  - Method: `getPatientDetails()`

## 🧠 Algorithm

1. Create base class `Details` with common attributes.
2. Create `Employee` class extending `Details`, adding employee-specific data.
3. Create `Patient` class extending `Details`, adding patient-specific data.
4. Get user input for employee and patient data.
5. Display collected information using class methods.

## Program
```
class Details:
  def getName(self):
    self.name = input()

  def getAge(self):
    self.age = int(input())


class Employee(Details):
  def getEmployeeDetails(self):
    self.employee_id = input()
    self.department = input()

  def displayEmployee(self):
    print("Name:", self.name)
    print("Age:", self.age)
    print("Employee ID:", self.employee_id)
    print("Department:", self.department)


class Patient(Details):
  def getPatientDetails(self):
    self.patient_id = input()
    self.disease = input()

  def displayPatient(self):
    print("Name:", self.name)
    print("Age:", self.age)
    print("Patient ID:", self.patient_id)
    print("Disease:", self.disease)


emp = Employee()
emp.getName()
emp.getAge()
emp.getEmployeeDetails()
emp.displayEmployee()

pat = Patient()
pat.getName()
pat.getAge()
pat.getPatientDetails()
pat.displayPatient()
```

## Sample Output
```
Arjun
28
E101
Engineering
Name: Arjun
Age: 28
Employee ID: E101
Department: Engineering
Meera
34
P202
Fever
Name: Meera
Age: 34
Patient ID: P202
Disease: Fever
```
## Result 
Thus, the Python program demonstrating hierarchical inheritance with base class Details and derived classes Employee and Patient was written and executed successfully.
