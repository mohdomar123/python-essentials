class Animal:

    def __init__(self, name, color):
        self.color = color
        self.name = name

    def change_attributes(self):
        print("change name")
        option = input("--> ")
        self.name= option
        print("\nchange color")
        option = input("-->")
        self.color = option

    def print_attributes(self):
        print("Name: {}".format(self.name))
        print("Colour: {}".format(self.color))

        return Animal



obj1 = Animal("bear", "red")
obj1.change_attributes()
obj1.print_attributes()

