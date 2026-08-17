

# Class: Class is a blueprint/structure/template for creating real things.
# Object: Real things. It is an instance/example/copy of the class
# Real life Example:
# Class: Animal
# Object: Dog, Cat, Cow etc
# Class: Car
# Object: Audi, BMW, Mercedes etc
# Class: Cat
# Object: Persian, Siamese, Maine Coon etc

class Car:
    # initialize the properties 
    def __init__(self, model, color, mileage):
        self.model = model 
        self.color = color
        self.mileage = mileage
    
    
    # actions
    def start_engine(self):
        print("Engine started!")
    
    
    # another action
    def drive(self, speed):
        print("Driving at speed", speed, "km/h")


#   now make real cars/objects

bmw = Car("X5", "Black", 12)

audi = Car("A4", "Cherry" , 13 )

# now do what you want

# show any properties of any car
print(bmw.model)
print(bmw.color,)

# call any action

bmw.start_engine()
bmw.drive(120)
