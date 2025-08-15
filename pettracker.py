# Define a class called Pet to model pet characteristics and behavior


class Pet():
    def __init__(self,name,age,species,favouriteactivity):
        self.name=name
        self.age=age
        self.species=species
        self.favouriteactivity=favouriteactivity
    def describe(self):
        print(f"{self.name},{self.age},{self.species},{self.favouriteactivity}")
p=Pet("Buddy",3,"dog","playing fetch")
p.describe()
p1=Pet("Haripoter",5,"cat","playing with ball")
p1.describe()