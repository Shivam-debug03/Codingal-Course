class Parrot : 
    species = "bird"

    def __init__(self , name , age) :
     """Runs by itself every time a Parrot is made: Parrot("Blu",10)."""

     self.name = name
     if age<0:
        age = 0
     self.age = age

parrot_name = input("Name of the 1st parrot ?")