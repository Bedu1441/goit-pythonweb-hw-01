from abc import ABC, abstractmethod
import logging

logging.basicConfig(level=logging.INFO)


# --- Base Class ---
class Vehicle(ABC):
    def __init__(self, make: str, model: str):
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self) -> None:
        pass


# --- Concrete Vehicles ---
class Car(Vehicle):
    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Engine started")


class Motorcycle(Vehicle):
    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Motorcycle engine started")


# --- Factory Interface ---
class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Vehicle:
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        pass


# --- US Factory ---
class USVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(f"{make} (US Spec)", model)

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(f"{make} (US Spec)", model)


# --- EU Factory ---
class EUVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(f"{make} (EU Spec)", model)

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(f"{make} (EU Spec)", model)


# --- Usage ---
if __name__ == "__main__":
    factory: VehicleFactory = USVehicleFactory()

    car = factory.create_car("Ford Mustang", "GT")
    bike = factory.create_motorcycle("Harley-Davidson", "Sportster")

    car.start_engine()
    bike.start_engine()
