class Car :
    def __init__(self , brand , model , speed=0):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self , value):
        self.speed += value 
        print("Speed:" , self.speed)

    def brake(self , value):     
        if self.speed < 0:
            self.speed = 0 
        print("Speed :" ,self.speed)

car = Car("Toyota","Innova")
car.accelerate(20)
car.brake(5)             
    