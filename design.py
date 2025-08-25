# Assignment by 
# Robert Yin 
# Olarewaju Felix Olayinka

from abc import ABC, abstractmethod

# ===============================
# Observer Pattern
# ===============================
class Observer(ABC):
    @abstractmethod
    def update(self, car):
        pass


class Marketing(Observer):
    def update(self, car):
        print(f"[Marketing] New {car.type} ready! Preparing campaigns.")


class Shipping(Observer):
    def update(self, car):
        print(f"[Shipping] {car.type} scheduled for delivery.")


# ===============================
# Factory Method
# ===============================
class Car(ABC):
    def _init_(self, car_type):
        self.type = car_type


class Sedan(Car):
    def _init_(self):
        super()._init_("Sedan")


class SUV(Car):
    def _init_(self):
        super()._init_("SUV")


class SportsCar(Car):
    def _init_(self):
        super()._init_("Sports Car")


class CarFactory(ABC):
    @abstractmethod
    def create_car(self):
        pass


class SedanFactory(CarFactory):
    def create_car(self):
        return Sedan()


class SUVFactory(CarFactory):
    def create_car(self):
        return SUV()


class SportsCarFactory(CarFactory):
    def create_car(self):
        return SportsCar()


# ===============================
# Production System (Subject)
# ===============================
class CarProduction:
    def _init_(self):
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def notify_observers(self, car):
        for observer in self.observers:
            observer.update(car)

    def produce_car(self, factory: CarFactory):
        car = factory.create_car()
        print(f"[Factory] Produced a {car.type}.")
        self.notify_observers(car)
        return car


# ===============================
# Example Usage
# ===============================
if __name__ == "_main_":
    # Create production system
    production = CarProduction()

    # Add observers
    production.add_observer(Marketing())
    production.add_observer(Shipping())

    # Produce different cars using Factory Method
    sedan_factory = SedanFactory()
    suv_factory = SUVFactory()
    sports_factory = SportsCarFactory()

    production.produce_car(sedan_factory)
    print("---")
    production.produce_car(suv_factory)
    print("---")
    production.produce_car(sports_factory)