class Employee :
    'common base class for all employees'
    empCount = 0
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        Employee.empCount += 1

        def displaycount(self):
            print "Total Employee %d" % Employee.empCount

        def displayEmployee(self):
            print "Name : ", self.name ", Salary" , self.salary
"this would creat first object of Employee class"
emp1 = Employee('Zara',2000)
emp1.displayEmployee()
"this would creat first object of Employee class"
emp2 = Employee('Mami',5000)
emp2.displayEmployee()

emp2.displayCount()