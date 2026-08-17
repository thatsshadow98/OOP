


# parent class

class Cat:
    # initialize the properties
    def __init__(self, name, age, color, eating_habit):
        self.name = name
        self.age = age
        self.color = color
        self.eating_habit = eating_habit

    # actions
    def eat(self):
        print(f"{self.name} is eating. It is eating {self.eating_habit}")

    def sleep(self):
        print(f"I am {self.name} and I eat {self.eating_habit}")


class Lion(Cat):
    # initialize the properties
    def __init__(self, name, age, color, eating_habit, roar_sound, size, weight):
        super().__init__(name, age, color, eating_habit)
        self.roar_sound = roar_sound
        self.size = size
        self.weight = weight

    def make_sound(self):
        print(f"The lion is roaring... {self.roar_sound}")

    def run(self):
        print("The lion is running...")


# Create an object
lion1 = Lion("Simba", 5, "Golden", "fish", "", "Large", 190)

lion1.eat()
lion1.sleep()
lion1.make_sound()
lion1.run()
        
    




# Another Child class/ Sub class

class Tiger(Cat):
    # intialize the properties
    def __init__(self, name, age, color, eating_habit, speed, weight):
        super().__init__(name, age, color, eating_habit)
        self.weight = weight
        self.speed = speed


    def run(self):
        print("The tiger is running {self.speed} km/h")




# Creating real animal objects


cat1 = Cat("Simba", 3 , "Gray",  "Canivore")


cat1.introduce()
cat1.eat("fish")
cat1.sleep()


lion1 = Lion("Mufasa", 10, "Golden", "Carnivore", "Roarrrr", "Large", 180)
lion1.make_sound()
lion1.run()
lion1.eat("Deer")
lion1.sleep()
lion1.introduce()


tiger1 = Tiger("Sher Khan", 8, "Orange and black", "Carnivore", 200, 60)
tiger1.run()
tiger1.hunt()

tiger1.eat("Deer")
tiger1.sleep()
tiger1.introduce()