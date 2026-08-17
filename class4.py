



# ==========================================
# POLYMORPHISM IN PYTHON
# ==========================================


# Polymorphism means:
# "One function (same method name), but many forms (different behaviors)."
# Every animal can "make_sound()",
# but each animal makes a different sound.



class Animal:
    def __init__(self, name, age, eating_habit):
        self.name = name
        self.age = age
        self.eating_habit = eating_habit

    # actions
    def eat(self, food):
        print(f"{self.name} is eating a {food}")


    # another action

    def make_sound(self):
        pass  # this will be overriiden in the child classes, so we dont need to write anything here.




     


# Child class

class  Horse(Animal):
    # intialize the props
    def __init__(self, name, age, eating_habit):
        super().__init__(name, age, eating_habit)


    # action 
    def run(self):
        print("The horse is running ...")


    # making make_sound() function though it already exists in the parent class, 
    # but we are overriding it here.


    def make_sound(self):
        print("The horse is neighing...")






# Another action
class Dog(Animal):
    def __init__(self, name, age, eating_habit):
        super().__init__(name, age, eating_habit)



    # action
    def make_sound(self):
        print("The dog is barking")






# Making  real objects
horse = Horse("Hitler", 67, "herbivore")
dog = Dog("Micheal Jackson", 2, "omnivore")


# calling actions
horse.make_sound()
dog.make_sound()






# Explanation: this `make_sound()` method is present in the parent class,
# but we have overridden it in the child classes. 
# So, when we call `make_sound()` on the horse object,
# it will call the function defined in the Horse class, 
# and when we call it on the dog object, 
# it will call the function defined in the Dog class. 
# <--- This is polymorphism in action.
