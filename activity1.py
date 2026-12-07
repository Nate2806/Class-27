class vehicle:
    def __init__(self,name,maxspeed,mileage):
        self.name=name
        self.maxspeed=maxspeed
        self.mileage=mileage

class Bus(vehicle):
    pass

School_bus= Bus("Volvo","75 KM/H","18KM/L")
print("Vehicle Name: {0}, Vehicle Max Speed {1}, Vehicle Mileage: {2}".format(School_bus.name,School_bus.maxspeed,School_bus.mileage))