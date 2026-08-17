



# Encapsulation: A capsule hides whats inside it and only exposes what people need to use
# Real life examples:


# - 1. Car
# - It has properties like self, brand, model, fuel 
# - But you cannot directly access the fuel   (you have to make function for checking fuel)
# - The fuel property is encapsulated



class  Car:

    # Initialize the properties
    def __init__(self, brand, model, fuel):
        self.brand = brand          # public property
        self.model = model          # public property
        self.__fuel = fuel          # private property 


    def drive(self, distance):
        fuel_used = distance * 0.1
        self.__fuel -= fuel_used
        print(f"The car drove {distance} km.")

    def refuel(self, amount):
        self.__fuel += amount
        print(f"Added {amount} liters of fuel.")

    def check_fuel(self):
        print(f"Fuel remaining: {self.__fuel:.1f} liters")


car1 = Car("BMW", "m4 competition", 40)
car2 = Car("Ferrari", "SF90", 50)
car3 = Car("McLaren", "720S", 67)

# Access public properties
print(car1.brand)
print(car1.model)

# Cannot directly access private property
# print(car1.__fuel)  # Error

car1.check_fuel()

car1.drive(95)
car1.check_fuel()

car1.refuel(15)
car1.check_fuel()




# 👀 sneaky pic



# M4 competition
"https://www.autopronashville.com/wp-content/uploads/2024-BMW-M4-black-stk-P38615-scaled.webp"


# Ferrari SF90

"https://hips.hearstapps.com/hmg-prod/images/2024-ferrari-sf90-xx-stradale-109-654a668fc71a3.jpg?crop=0.582xw:0.490xh;0.204xw,0.373xh&resize=1200:*"



# McLaren 720S


"https://hips.hearstapps.com/hmg-prod/images/mc2019-mclaren-720s-gt3-race-car-720-1535116653.png?crop=0.8871089752147022xw:1xh;center,top&resize=1200:*"
