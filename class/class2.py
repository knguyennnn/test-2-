class Employee:
    'common base class for all employees'
    empCount = 0

    def __init__(self, name , salary):
        self.name = name
        self.salary = salary
        Employee.empCount += 1
    
    def displayCount(self):
        print("Total Employee %d" % Employee.empCount)
    def displayEmployee(self):
        print("Name : ", self.name, ",","Salary: ", self.salary)

#Create Object 1
emp1 = Employee('Zara',2000)
emp1.displayEmployee()
#Create Object 2
emp2 = Employee('Mami',5000)
emp2.displayEmployee()

#print('Total Employee:',Employee.empCount)
emp2.displayCount()


def __str__(self):
        return "Name : "+  self.name+  ", Salary: " +  str(self.salary)

emp1 = Employee('Zara',2000)
j = str(emp1)
print(j)