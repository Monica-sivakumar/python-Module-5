class Parent:
  def __init__(self, name):
    self.name = name

  def getName(self):
    return self.name


class Child(Parent):
  def __init__(self, name, age):
    super().__init__(name)
    self.age = age

  def getAge(self):
    return self.age


class Grandchild(Child):
  def __init__(self, name, age, location):
    super().__init__(name, age)
    self.location = location

  def getLocation(self):
    return self.location


name = input()
age = int(input())
location = input()

gc = Grandchild(name, age, location)

print("Name:", gc.getName())
print("Age:", gc.getAge())
print("Location:", gc.getLocation())
