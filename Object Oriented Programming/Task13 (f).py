class Vehicle :
  def __init__(self, brand, model, year) :
    self.brand = brand
    self.model = model
    self.year = year

  def display_info(self) :
    print("Brand :", self.brand)
    print("Model :", self.model)
    print("Year :", self.year)

  def start_engine(self) :
    print("Engine started.")

  def stop_engine(self) :
    print("Engine stopped.")

class Car(Vehicle) :
  def __init__(self, brand, model, year) :
    super().__init__(brand, model, year)
    self.num_doors = 4

  def open_doors(self) :
    print("Doors opened.")

  def close_doors(self) :
    print("Doors closed.")

  def start_engine(self) :
    print("Car engine started.")

  def stop_engine(self) :
    print("Car engine stopped.")

class Motorcycle(Vehicle) :
  def __init__(self, brand, model, year) :
    super().__init__(brand, model, year)
    self.num_wheels = 2

  def start_engine(self) :
    print("Motorcycle engine started.")

  def stop_engine(self) :
    print("Motorcycle engine stopped.")

class Truck(Vehicle) :
  def __init__(self, brand, model, year) :
    super().__init__(brand, model, year)
    self.num_wheels = 4

  def start_engine(self) :
    print("Truck engine started.")

  def stop_engine(self) :
    print("Truck engine stopped.")

  def load_cargo(self) :
    print("Cargo loaded.")

  def unload_cargo(self) :
    print("Cargo unloaded.")

  def open_door(self) :
    print("Door opened.")

  def close_door(self) :
    print("Door closed")
  
  def start_engine(self) :
    print("Truck engine started.")

  def stop_engine(self) :
    print("Truck engine stopped.")

vehicle1 = Car("Toyota", "Camry", 2022)
vehicle1.display_info()
vehicle1.start_engine()
vehicle1.stop_engine()
vehicle1.open_doors()
vehicle1.close_doors()

vehicle2 = Motorcycle("Harley-Davidson", "Sportster", 2021)
vehicle2.display_info()
vehicle2.start_engine()
vehicle2.stop_engine()

vehicle3 = Truck("Ford", "F-150", 2020)
vehicle3.display_info()
vehicle3.start_engine()
vehicle3.stop_engine()
vehicle3.load_cargo()
vehicle3.unload_cargo()
vehicle3.open_door()
vehicle3.close_door()