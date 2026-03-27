#creating a class
class parrot:
    #class attribute
    species = "bird"
    # instance attributes
    def __init__(self , name , age):
        self.name = name
        self.age = age
# instantiate the parrot class
blu = parrot("Blu" , 10)
woo = parrot("Woo" , 15)
# acceses the class attribute
print("Blu is a{}".format(blu.species))
print("woo is a {}".format(woo.species))
#access the instance attribute
print("{} is {} years old".format(blu.name , blu.age))
print("{} is {} years old".format(woo.name , woo.age))