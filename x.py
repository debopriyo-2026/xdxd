from abc import ABC, abstractmethod
import inspect


class Animal(ABC):
    def __init__(self, name, habitat):
         self.name = name
         self.habitat = habitat


    def display(self):
        print(f"name: {self.name}  Habitat: {self.habitat}")

    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def __init__(self, name, habitat, breed):
      Animal.__init__(self, name, habitat)
      self.breed = breed

    def speak(self):
        print(f"(self.name) ({self.breed}) says: woof  woof")

class Parrot(Animal):
    def __init__(self, name, habitat, phrase):

        super().__init__(name, habitat)
        if phrase =="":
            phrase = "hello"
        self.phrase = phrase

    def speak(self):
        print(f"{self.name} says: {self.phrase}! {self.phrase}!")


class lion(Animal):
    def __init__(self, name, habitat, pride):

        super().__init__(name, habitat)
        self.pride = pride
    def speak(self):

        print(f"{self.name} (pride: {self.pride}) says: ROARRR!")


def run_show(animals):
    if len(animals) == 0:
        print("No animals in the show yer.")
    for animal in animals:
        animal.display()
        animal.speak()


dog_name =input("Name of the Dog")
show = [Dog(dog_name, "Home", "Labrador"), Parrot("polly", "jungle", "pretty bird"), lion("Simba", "Savannah", "pride Rock")]
print("--- Animal Sound Show ---")
run_show(show)
run_show([])
print("is animal abstract?", inspect.isabstract(Animal))
print("Bruno is an Animal:", isinstance(show[0], Animal), "i a Parrot:",isinstance(show[0], Parrot))
print("Lookup order for Lion:", [c.__name__ for c in lion.__mro__])

