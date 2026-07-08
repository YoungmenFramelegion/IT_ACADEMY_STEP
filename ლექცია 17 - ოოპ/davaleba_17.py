import datetime

class Car:
    number_of_cars = 0

    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        Car.number_of_cars += 1

    def age_of_car(self):
        current_year = datetime.datetime.now().year
        return current_year - self.year

    def car_info(self):
        age = self.age_of_car()
        print(f"ბრენდი: {self.brand}, მოდელი: {self.model}, გამოშვების წელი: {self.year}, ასაკი: {age} წელი.")

    @classmethod
    def total_cars(cls):
        print(f"მანქანების საერთო რაოდენობა: {cls.number_of_cars}")


class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_life):
        super().__init__(brand, model, year)
        self.battery_life = battery_life

    def battery_info(self):
        print(f"ელემენტის ხანგრძლივობა შეადგენს {self.battery_life} საათს")


car1 = Car("Toyota", "Prius", 2018)
car1.car_info()

ecar1 = ElectricCar("Tesla", "Model 3", 2024, 72)
ecar1.car_info()
ecar1.battery_info()

Car.total_cars()