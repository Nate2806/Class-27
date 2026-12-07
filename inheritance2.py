class vehicle:
    def __init__(self,height,colour,engine):
        self.height=height
        self.engine=engine
        self.colour=colour

class bmw(vehicle):
    def __init__(self,engine,colour,height,country,city):
        super().__init__(engine,colour,height)
        self.country=country
        self.city=city
        



car1=vehicle("2.1m","Petrol","Red")
print(car1.engine)
print(car1.colour)
print(car1.height)

car2=bmw("Electric","Midnight Blue","1.98m","France","Paris")
print(car2.engine)
print(car2.colour)
print(car2.height)
print(car2.country)
print(car2.city)



