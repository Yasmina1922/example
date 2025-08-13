class Car:
    def _init_(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car make: {self.make}, Model: {self.model}, Year: {self.year}")

    def start_engine(self):
        print(f"The engine of the {self.year} {self.make} {self.model} is now running")

car1 = Car("Toyota", "Corolla", 2020)
car1.display_info()
car1.start_engine()

car2 = Car("Honda", "Civic", 2021)
car2.display_info()
car2.start_engine()