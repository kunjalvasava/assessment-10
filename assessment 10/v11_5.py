class Employee:
    def __init__(self , name , salery):
        self.name = name
        self.salery =salery

    def display(self):
        print("Name :", self.name) 
        print("Salery :",self.salery)
e = Employee("Kittu ",25000)
e.display()           