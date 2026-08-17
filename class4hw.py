





# ==========================================
# POLYMORPHISM IN PYTHON (CAR EXAMPLE)
# ==========================================



# Polymorphism means:
# "One function (same method name), but many forms (different behaviors)."
# Every car can "make_sound()",
# but each car makes a different sound.




class Car:
    def __init__(self, brand, model, top_speed):
        self.brand = brand
        self.model = model
        self.top_speed = top_speed

    # action
    def drive(self):
        print(f"The {self.brand} {self.model} is driving.")

    # This method will be overridden by child classes
    def make_sound(self):
        pass


# Child class
class BMW(Car):
    def __init__(self, brand, model, top_speed):
        super().__init__(brand, model, top_speed)

    def make_sound(self):
        print("The BMW is drifting")


# Another child class
class Lamborghini(Car):
    def __init__(self, brand, model, top_speed):
        super().__init__(brand, model, top_speed)

    def make_sound(self):
        print("The Lamborghini is racing")


# Making real objects
bmw = BMW("BMW", "M8 Competition", 305)
lambo = Lamborghini("Lamborghini", "Huracan", 325)

# Calling actions
bmw.make_sound()
lambo.make_sound()


# Explanation:
# The make_sound() method is present in the parent class (Car),
# but it is overridden in the child classes.
# When we call make_sound() on the BMW object,
# it executes the BMW version of the method.
# When we call make_sound() on the Lamborghini object,
# it will call the function defined in the Car class..
# <--- This is polymorphism in action.




