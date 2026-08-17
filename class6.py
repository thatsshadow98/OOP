

# method (actions/functions)overriding 

class Bird:
    # intialize properties
    def __init__(self ,color , size):
        self.color = color
        self.size = size


    # some actions 
    def eat(self):
            print("The bird is eating")


    def fly(self):
         print("The bird is flying")


class Peguin(Bird):
    # intialize the properties
    def __init__(self, color, size):
         super().__init__(color, size)


    # some action

    def fly(self):
         print("The penguin cannot fly..")

magpie = Bird("black and white", "small")
magpie.eat()
magpie.fly()

    
Peguin = Peguin("black and white", "medium")
Peguin.eat()
Peguin.fly()



# Construction and desstruction function

class student:
     # intialize 
     # construction function - it makes the actual  object
     def __init__(self):
          