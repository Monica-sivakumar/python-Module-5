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
