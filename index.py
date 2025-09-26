class Dog:
    def __init__(self):
        self.breed = ""

    def set_breed(self, breed):
        self.breed = breed

    def get_breed(self):
        return self.breed

dog1 = Dog()
breed_input = input("Enter dog breed: ")
dog1.set_breed(breed_input)
print("Breed:", dog1.get_breed())