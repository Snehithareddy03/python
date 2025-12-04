class Car:
    def __init__(self,model,brand,year):
        self.model = model
        self.brand = brand
        self.year = year
    def display(self):
        print(f"car model is {self.model}.brand of the car is {self.brand}.manufactured year is {self.year}.")
s1=Car("swift","maruti",2018)
s1.display()
s2=Car("volvo","neo",2010)
print(s1.model)
print(s2.year)