

# Class: Class is a blueprint/structure/template for creating real things.
# Object: Real things. It is an instance/example/copy of the class
# Real life Example:
# Class: Animal
# Object: Dog, Cat, Cow etc
# Class: Car
# Object: Audi, BMW, Mercedes, Formula 1 etc
# Class: Cat
# Object: Persian, Siamese, Maine Coon etc

class Car:
    # initialize the properties 
    def __init__(self, model, speed, engine, mileage ):

        self.model = model
        self.speed = speed
        self.engine = engine 
    
    
    
    # actions
    def start_engine(self):
        print("Engine Twin Turbo V8 started!")
    
    
    # another action
    def drive(self, speed):
        print("Driving at speed", speed, "km/h")


#   now make real cars/objects

bmw = Car("M8 competition", "305", "V8", "17")


# now do what you want

# show any properties of any car

print(bmw.model)
print(bmw.engine,)

# call any action

bmw.start_engine()
bmw.drive(293)



#👀 # BMW M8 Competition pic

# "https://www.google.com/imgres?q=bmw%20m8%20i%20model%20what%27s%20the%20mileage&imgurl=https%3A%2F%2Fimgd.aeplcdn.com%2F1920x1080%2Fn%2Fcw%2Fec%2F47278%2Fm8-exterior-left-front-three-quarter.jpeg%3Fisig%3D0%26q%3D80%26q%3D80&imgrefurl=https%3A%2F%2Fwww.carwale.com%2Fbmw-cars%2Fm8%2F&docid=OLEjBBvGRA9FfM&tbnid=qzPV1sFOR9H5eM&vet=12ahUKEwjHvfvplYKVAxXRRmwGHVXLFigQnPAOegQIQhAA..i&w=1344&h=756&hcb=2&ved=2ahUKEwjHvfvplYKVAxXRRmwGHVXLFigQnPAOegQIQhAA"